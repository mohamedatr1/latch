"""Rate limiting with an explicit failure policy.

PostgreSQL is authoritative (shared across replicas). Failure policy:

- **Authentication-sensitive paths** (login, token issuance, MFA verify,
  password reset/change, bootstrap): **fail closed** — when the limiter
  store is unavailable the request is rejected with
  ``rate_limit_unavailable`` so an outage cannot become an unlimited
  credential-guessing window.
- **All other paths**: fail open (availability wins; the primary handlers
  will fail on their own if the database is down).

Failures are classified (connection / pool / timeout / deadlock / other),
counted in process counters exported via ``/metrics``, and logged
structured — never with credentials or raw connection strings.

The ``memory`` backend is a single-process fallback for local development
only; production startup refuses it (see `api.create_app`).
"""

from __future__ import annotations

import hashlib
import time
from collections import defaultdict, deque
from datetime import UTC, datetime, timedelta
from typing import Literal

from sqlalchemy import text

from latch.observability import get_logger, log_event

logger = get_logger("ratelimit")

AUTH_SENSITIVE_PREFIXES = (
    "/api/v1/auth/login",
    "/api/v1/auth/token",
    "/api/v1/auth/bootstrap",
    "/api/v1/auth/mfa/verify",
    "/api/v1/auth/mfa/setup",
    "/api/v1/auth/mfa/confirm",
    "/api/v1/auth/mfa/disable",
    "/api/v1/auth/change-password",
    "/api/v1/auth/password-reset",
)

CheckResult = Literal["allow", "limited", "unavailable"]

_counters: dict[str, int] = defaultdict(int)
_memory_buckets: dict[str, deque[float]] = defaultdict(deque)


def failure_counters() -> dict[str, int]:
    return dict(_counters)


def _classify(exc: BaseException) -> str:
    name = type(exc).__name__
    text = f"{name} {exc}".lower()
    if "deadlock" in text:
        return "deadlock"
    if "timeout" in text or "timed out" in text or "canceling statement" in text:
        return "timeout"
    if "pool" in text or "too many connections" in text or "remaining connection slots" in text:
        return "pool_exhausted"
    if any(
        k in text
        for k in ("connect", "connection refused", "operational", "could not connect", "server closed")
    ):
        return "connection"
    return "unexpected"


def is_auth_sensitive(path: str) -> bool:
    return any(path == p or path.startswith(p + "/") for p in AUTH_SENSITIVE_PREFIXES)


def _resolve_session(session_factory):
    """Accept either a sessionmaker or a factory returning one (or a Session)."""
    from sqlalchemy.orm import Session

    produced = session_factory()
    if isinstance(produced, Session):
        return produced
    return produced()


def _db_increment(session_factory, bucket_key: str, limit: int) -> bool:
    """Atomically increment the fixed-window counter. Returns True if limited."""
    session = _resolve_session(session_factory)
    try:
        window = datetime.now(UTC).replace(second=0, microsecond=0)
        key = hashlib.sha256(bucket_key.encode()).hexdigest()[:32]
        count = session.execute(
            text(
                "INSERT INTO rate_limit_buckets (bucket_key, window_start, count) "
                "VALUES (:k, :w, 1) "
                "ON CONFLICT (bucket_key, window_start) "
                "DO UPDATE SET count = rate_limit_buckets.count + 1 "
                "RETURNING count"
            ),
            {"k": key, "w": window},
        ).scalar_one()
        session.execute(
            text("DELETE FROM rate_limit_buckets WHERE window_start < :old"),
            {"old": window - timedelta(hours=1)},
        )
        session.commit()
        return int(count) > limit
    finally:
        session.close()


def check(
    *,
    backend: str,
    bucket_key: str,
    path: str,
    limit: int,
    session_factory,
) -> CheckResult:
    """Return allow / limited / unavailable for one request."""
    if path == "/health/live":
        return "allow"  # liveness probes must never depend on the limiter store
    if backend == "database":
        try:
            limited = _db_increment(session_factory, bucket_key, limit)
        except Exception as exc:
            kind = _classify(exc)
            _counters["failures_total"] += 1
            _counters[f"failures_{kind}_total"] += 1
            sensitive = is_auth_sensitive(path)
            if sensitive:
                _counters["failures_closed_total"] += 1
            log_event(
                logger,
                30,
                "rate_limit_store_unavailable",
                error_class=kind,
                path=path,
                auth_sensitive=sensitive,
                policy="closed" if sensitive else "open",
            )
            return "unavailable" if sensitive else "allow"
        if limited:
            _counters["limited_total"] += 1
            return "limited"
        return "allow"

    # memory backend (local development only; production refuses it)
    bucket = _memory_buckets[bucket_key]
    now = time.monotonic()
    while bucket and now - bucket[0] > 60:
        bucket.popleft()
    if len(bucket) >= limit:
        _counters["limited_total"] += 1
        return "limited"
    bucket.append(now)
    return "allow"

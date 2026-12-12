"""Runtime configuration, read from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass, field


def _int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    return int(raw) if raw else default


def _float(name: str, default: float) -> float:
    raw = os.environ.get(name)
    return float(raw) if raw else default


@dataclass(frozen=True)
class Settings:
    database_url: str = field(
        default_factory=lambda: os.environ.get(
            "DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"
        )
    )
    environment: str = field(default_factory=lambda: os.environ.get("LATCH_ENVIRONMENT", "development"))
    host: str = field(default_factory=lambda: os.environ.get("LATCH_HOST", "0.0.0.0"))
    port: int = field(default_factory=lambda: _int("LATCH_PORT", 8000))
    log_level: str = field(default_factory=lambda: os.environ.get("LATCH_LOG_LEVEL", "INFO"))
    cors_origins: tuple[str, ...] = field(
        default_factory=lambda: tuple(
            o.strip()
            for o in os.environ.get("LATCH_CORS_ORIGINS", "http://localhost:5173").split(",")
            if o.strip()
        )
    )
    # Worker / queue
    worker_concurrency: int = field(default_factory=lambda: _int("LATCH_WORKER_CONCURRENCY", 4))
    worker_tenant_id: str | None = field(default_factory=lambda: os.environ.get("LATCH_TENANT_ID") or None)
    lease_seconds: int = field(default_factory=lambda: _int("LATCH_LEASE_SECONDS", 30))
    heartbeat_seconds: float = field(default_factory=lambda: _float("LATCH_HEARTBEAT_SECONDS", 10.0))
    claim_poll_seconds: float = field(default_factory=lambda: _float("LATCH_CLAIM_POLL_SECONDS", 0.5))
    reconcile_seconds: float = field(default_factory=lambda: _float("LATCH_RECONCILE_SECONDS", 5.0))
    per_tenant_concurrency: int = field(default_factory=lambda: _int("LATCH_PER_TENANT_CONCURRENCY", 0))
    # Security / limits
    session_ttl_days: int = field(default_factory=lambda: _int("LATCH_SESSION_TTL_DAYS", 7))
    rate_limit_per_minute: int = field(default_factory=lambda: _int("LATCH_RATE_LIMIT_PER_MINUTE", 1000))
    rate_limit_backend: str = field(
        default_factory=lambda: os.environ.get("LATCH_RATE_LIMIT_BACKEND", "database")
    )
    max_payload_bytes: int = field(default_factory=lambda: _int("LATCH_MAX_PAYLOAD_BYTES", 1_000_000))
    worker_stale_seconds: int = field(default_factory=lambda: _int("LATCH_WORKER_STALE_SECONDS", 60))
    # Outbox webhook delivery (empty URL = DB-record-only publishing)
    webhook_url: str | None = field(default_factory=lambda: os.environ.get("LATCH_WEBHOOK_URL") or None)
    webhook_secret: str | None = field(default_factory=lambda: os.environ.get("LATCH_WEBHOOK_SECRET") or None)
    webhook_max_attempts: int = field(default_factory=lambda: _int("LATCH_WEBHOOK_MAX_ATTEMPTS", 5))
    webhook_timeout_seconds: float = field(
        default_factory=lambda: _float("LATCH_WEBHOOK_TIMEOUT_SECONDS", 5.0)
    )
    # Retention: terminal runs older than this are purged by the reconciler (0 = disabled)
    retention_days: int = field(default_factory=lambda: _int("LATCH_RETENTION_DAYS", 0))

    def as_public_dict(self) -> dict:
        return {
            "environment": self.environment,
            "lease_seconds": self.lease_seconds,
            "heartbeat_seconds": self.heartbeat_seconds,
            "claim_poll_seconds": self.claim_poll_seconds,
            "worker_concurrency": self.worker_concurrency,
            "per_tenant_concurrency": self.per_tenant_concurrency,
            "max_payload_bytes": self.max_payload_bytes,
            "rate_limit_backend": self.rate_limit_backend,
            "retention_days": self.retention_days,
            "webhook_configured": bool(self.webhook_url),
        }


def get_settings() -> Settings:
    return Settings()

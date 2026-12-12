"""Domain rules: state machines, retry policy, definition validation.

This module is pure (no DB access) so the rules can be unit/property tested.
"""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from typing import Any

# --------------------------------------------------------------------------
# States and valid transitions
# --------------------------------------------------------------------------

RUN_TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}
RUN_TRANSITIONS: dict[str, set[str]] = {
    "PENDING": {"RUNNING", "WAITING", "CANCELLED", "TIMED_OUT"},
    "RUNNING": {"WAITING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"},
    "WAITING": {"RUNNING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"},
    # Manual retry is the only exit from FAILED / TIMED_OUT, via an explicit
    # reopen in the engine (recorded as an event), never silently.
    "FAILED": {"RUNNING"},
    "TIMED_OUT": {"RUNNING"},
    "COMPLETED": set(),
    "CANCELLED": set(),
}

ACTIVITY_TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT", "DEAD_LETTER"}
ACTIVITY_TRANSITIONS: dict[str, set[str]] = {
    "PENDING": {"READY", "CANCELLED"},
    "READY": {"RUNNING", "CANCELLED"},
    "RUNNING": {"COMPLETED", "RETRYING", "FAILED", "CANCELLED", "TIMED_OUT", "DEAD_LETTER", "WAITING_SIGNAL"},
    "WAITING_SIGNAL": {"READY", "CANCELLED"},
    "RETRYING": {"READY", "RUNNING", "CANCELLED"},
    # DEAD_LETTER / FAILED / TIMED_OUT -> READY only via explicit manual retry.
    "FAILED": {"READY"},
    "TIMED_OUT": {"READY"},
    "DEAD_LETTER": {"READY"},
    "COMPLETED": set(),
    "CANCELLED": {"READY"},
}


def can_transition(table: dict[str, set[str]], current: str, new: str) -> bool:
    return new in table.get(current, set())


def assert_transition(table: dict[str, set[str]], current: str, new: str) -> None:
    if not can_transition(table, current, new):
        raise InvalidTransition(f"illegal transition {current} -> {new}")


class InvalidTransition(ValueError):
    pass


class ValidationFailed(ValueError):
    def __init__(self, message: str, details: Any = None):
        super().__init__(message)
        self.details = details


class TransientError(Exception):
    """Retryable activity failure (subject to max_attempts/backoff)."""


class PermanentError(Exception):
    """Non-retryable activity failure; activity fails immediately."""


# --------------------------------------------------------------------------
# Retry policy
# --------------------------------------------------------------------------

DEFAULT_RETRY = {
    "initial_delay_seconds": 1.0,
    "max_delay_seconds": 60.0,
    "multiplier": 2.0,
    "jitter": 0.2,
}


def normalize_retry(raw: Any) -> dict[str, float]:
    policy = dict(DEFAULT_RETRY)
    if raw is None:
        return policy
    if not isinstance(raw, dict):
        raise ValidationFailed("retry policy must be an object")
    for key in DEFAULT_RETRY:
        if key in raw:
            try:
                policy[key] = float(raw[key])
            except (TypeError, ValueError):
                raise ValidationFailed(f"retry.{key} must be a number") from None
    if policy["initial_delay_seconds"] < 0 or policy["initial_delay_seconds"] > 3600:
        raise ValidationFailed("retry.initial_delay_seconds must be within 0..3600")
    if policy["max_delay_seconds"] < policy["initial_delay_seconds"] or policy["max_delay_seconds"] > 86400:
        raise ValidationFailed("retry.max_delay_seconds must be >= initial and <= 86400")
    if policy["multiplier"] < 1.0 or policy["multiplier"] > 10.0:
        raise ValidationFailed("retry.multiplier must be within 1..10")
    if policy["jitter"] < 0 or policy["jitter"] > 1.0:
        raise ValidationFailed("retry.jitter must be within 0..1")
    return policy


def backoff_delay(policy: dict[str, Any], attempt: int, rand01: float) -> float:
    """Exponential backoff with symmetric jitter. ``rand01`` in [0,1)."""
    if attempt < 1:
        attempt = 1
    base = float(policy.get("initial_delay_seconds", 1.0)) * (
        float(policy.get("multiplier", 2.0)) ** (attempt - 1)
    )
    capped = min(base, float(policy.get("max_delay_seconds", 60.0)))
    jitter = float(policy.get("jitter", 0.2))
    factor = 1.0 + jitter * (2.0 * rand01 - 1.0)
    return max(0.0, capped * factor)


def next_attempt_at(policy: dict[str, Any], attempt: int, now: datetime, rand01: float) -> datetime:
    if now.tzinfo is None:
        now = now.replace(tzinfo=UTC)
    return now + timedelta(seconds=backoff_delay(policy, attempt, rand01))


# --------------------------------------------------------------------------
# Workflow definition validation
# --------------------------------------------------------------------------

_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")
_TYPE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")


@dataclass
class ActivitySpec:
    id: str
    type: str
    depends_on: list[str] = field(default_factory=list)
    input: dict[str, Any] = field(default_factory=dict)
    timeout_seconds: int = 60
    max_attempts: int = 3
    retry: dict[str, Any] = field(default_factory=lambda: dict(DEFAULT_RETRY))


def validate_definition(
    workflow_id: str,
    activities: Any,
    timeout_seconds: Any = None,
    max_payload_bytes: int = 1_000_000,
) -> tuple[list[ActivitySpec], int | None]:
    """Validate a workflow definition. Returns normalised specs + timeout."""
    if not isinstance(workflow_id, str) or not _ID_RE.match(workflow_id):
        raise ValidationFailed("workflow_id must match ^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")
    if timeout_seconds is not None:
        if not isinstance(timeout_seconds, int) or isinstance(timeout_seconds, bool):
            raise ValidationFailed("timeout_seconds must be an integer")
        if timeout_seconds < 1 or timeout_seconds > 604800:
            raise ValidationFailed("timeout_seconds must be within 1..604800")
    if not isinstance(activities, list) or not activities:
        raise ValidationFailed("activities must be a non-empty array")
    if len(activities) > 1000:
        raise ValidationFailed("activities exceeds maximum of 1000")

    specs: list[ActivitySpec] = []
    seen: set[str] = set()
    for idx, raw in enumerate(activities):
        if not isinstance(raw, dict):
            raise ValidationFailed(f"activities[{idx}] must be an object")
        aid = raw.get("id")
        atype = raw.get("type")
        if not isinstance(aid, str) or not _ID_RE.match(aid):
            raise ValidationFailed(f"activities[{idx}].id is invalid")
        if aid in seen:
            raise ValidationFailed(f"duplicate activity id: {aid}")
        seen.add(aid)
        if not isinstance(atype, str) or not _TYPE_RE.match(atype):
            raise ValidationFailed(f"activities[{idx}].type is invalid")
        depends = raw.get("depends_on", []) or []
        if not isinstance(depends, list) or not all(isinstance(d, str) for d in depends):
            raise ValidationFailed(f"activities[{idx}].depends_on must be an array of strings")
        if aid in depends:
            raise ValidationFailed(f"activity {aid} depends on itself")
        if len(set(depends)) != len(depends):
            raise ValidationFailed(f"activity {aid} has duplicate dependencies")
        inp = raw.get("input", {}) or {}
        if not isinstance(inp, dict):
            raise ValidationFailed(f"activities[{idx}].input must be an object")
        timeout = raw.get("timeout_seconds", 60)
        if not isinstance(timeout, int) or isinstance(timeout, bool) or timeout < 1 or timeout > 3600:
            raise ValidationFailed(f"activities[{idx}].timeout_seconds must be within 1..3600")
        max_attempts = raw.get("max_attempts", 3)
        if (
            not isinstance(max_attempts, int)
            or isinstance(max_attempts, bool)
            or max_attempts < 1
            or max_attempts > 20
        ):
            raise ValidationFailed(f"activities[{idx}].max_attempts must be within 1..20")
        specs.append(
            ActivitySpec(
                id=aid,
                type=atype,
                depends_on=list(depends),
                input=inp,
                timeout_seconds=timeout,
                max_attempts=max_attempts,
                retry=normalize_retry(raw.get("retry")),
            )
        )

    ids = {s.id for s in specs}
    for spec in specs:
        for dep in spec.depends_on:
            if dep not in ids:
                raise ValidationFailed(f"activity {spec.id} depends on unknown activity {dep}")

    # Cycle detection (Kahn).
    indegree = {s.id: 0 for s in specs}
    outgoing: dict[str, list[str]] = {s.id: [] for s in specs}
    for spec in specs:
        for dep in spec.depends_on:
            outgoing[dep].append(spec.id)
            indegree[spec.id] += 1
    queue = [aid for aid, deg in indegree.items() if deg == 0]
    visited = 0
    while queue:
        node = queue.pop()
        visited += 1
        for nxt in outgoing[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if visited != len(specs):
        raise ValidationFailed("activity dependency graph contains a cycle")

    import json as _json

    size = len(_json.dumps([s.input for s in specs], default=str).encode())
    if size > max_payload_bytes:
        raise ValidationFailed("activity inputs exceed maximum payload size")
    return specs, timeout_seconds


def new_id() -> uuid.UUID:
    return uuid.uuid4()

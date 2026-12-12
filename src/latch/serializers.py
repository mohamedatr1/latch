"""Response serializers (pure dict builders; no DB access)."""

from __future__ import annotations

from datetime import UTC, datetime

from latch.models import (
    ActivityRun,
    ApiKey,
    ExecutionEvent,
    OutboxEvent,
    Schedule,
    Tenant,
    User,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)

# ---------------------------------------------------------------------------


def _iso(dt: datetime | None) -> str | None:
    return dt.isoformat() if dt else None


def tenant_out(t: Tenant) -> dict:
    return {"id": str(t.id), "name": t.name, "slug": t.slug, "created_at": _iso(t.created_at)}


def user_out(u: User) -> dict:
    return {
        "id": str(u.id),
        "tenant_id": str(u.tenant_id),
        "email": u.email,
        "role": u.role,
        "is_active": u.is_active,
        "is_platform_admin": bool(getattr(u, "is_platform_admin", False)),
        "created_at": _iso(u.created_at),
    }


def definition_out(d: WorkflowDefinition) -> dict:
    acts = d.definition.get("activities", [])
    return {
        "id": str(d.id),
        "tenant_id": str(d.tenant_id),
        "workflow_id": d.workflow_id,
        "version": d.version,
        "name": d.name,
        "description": d.description,
        "timeout_seconds": d.timeout_seconds,
        "definition": d.definition,
        "hash": d.definition_hash,
        "activity_count": len(acts),
        "created_at": _iso(d.created_at),
    }


def activity_out(a: ActivityRun) -> dict:
    return {
        "id": str(a.id),
        "activity_id": a.activity_id,
        "type": a.activity_type,
        "status": a.status,
        "attempt": a.attempt,
        "max_attempts": a.max_attempts,
        "depends_on": a.depends_on,
        "input": a.input,
        "output": a.output,
        "error": a.error,
        "error_code": a.error_code,
        "worker_id": a.worker_id,
        "fencing_token": a.fencing_token,
        "timeout_seconds": a.timeout_seconds,
        "next_attempt_at": _iso(a.next_attempt_at),
        "lease_expires_at": _iso(a.lease_expires_at),
        "created_at": _iso(a.created_at),
        "updated_at": _iso(a.updated_at),
        "started_at": _iso(a.started_at),
        "finished_at": _iso(a.finished_at),
    }


def run_out(r: WorkflowRun, activities: list[ActivityRun] | None = None) -> dict:
    out = {
        "id": str(r.id),
        "tenant_id": str(r.tenant_id),
        "definition_id": str(r.definition_id),
        "workflow_id": r.workflow_id,
        "version": r.version,
        "status": r.status,
        "input": r.input,
        "output": r.output,
        "error": r.error,
        "idempotency_key": r.idempotency_key,
        "cancel_requested": r.cancel_requested,
        "deadline_at": _iso(r.deadline_at),
        "created_at": _iso(r.created_at),
        "started_at": _iso(r.started_at),
        "finished_at": _iso(r.finished_at),
        "updated_at": _iso(r.updated_at),
    }
    if activities is not None:
        out["activities"] = [activity_out(a) for a in activities]
        out["activity_count"] = len(activities)
    return out


def event_out(e: ExecutionEvent) -> dict:
    return {
        "id": e.id,
        "tenant_id": str(e.tenant_id),
        "run_id": str(e.run_id),
        "activity_id": e.activity_id,
        "type": e.event_type,
        "from_status": e.from_status,
        "to_status": e.to_status,
        "actor": e.actor,
        "worker_id": e.worker_id,
        "message": e.message,
        "payload": e.payload,
        "created_at": _iso(e.created_at),
    }


def worker_out(w: Worker, stale_seconds: int) -> dict:
    heartbeat_age = None
    effective = w.status
    if w.last_heartbeat_at is not None:
        now = datetime.now(UTC)
        hb = w.last_heartbeat_at
        if hb.tzinfo is None:
            hb = hb.replace(tzinfo=UTC)
        heartbeat_age = (now - hb).total_seconds()
        if heartbeat_age > stale_seconds:
            effective = "stale"
    return {
        "worker_id": w.worker_id,
        "tenant_id": str(w.tenant_id) if w.tenant_id else None,
        "host": w.host,
        "pid": w.pid,
        "concurrency": w.concurrency,
        "status": effective,
        "metadata": w.worker_metadata,
        "last_heartbeat_at": _iso(w.last_heartbeat_at),
        "started_at": _iso(w.started_at),
        "heartbeat_age_seconds": heartbeat_age,
    }


def key_out(k: ApiKey) -> dict:
    return {
        "id": str(k.id),
        "name": k.name,
        "prefix": k.prefix,
        "role": k.role,
        "created_at": _iso(k.created_at),
        "last_used_at": _iso(k.last_used_at),
        "expires_at": _iso(k.expires_at),
        "revoked_at": _iso(k.revoked_at),
        "revoked": k.revoked_at is not None,
    }


def outbox_out(o: OutboxEvent) -> dict:
    return {
        "id": str(o.id),
        "tenant_id": str(o.tenant_id),
        "aggregate_type": o.aggregate_type,
        "aggregate_id": o.aggregate_id,
        "event_type": o.event_type,
        "payload": o.payload,
        "status": o.status,
        "attempts": o.attempts,
        "next_attempt_at": _iso(o.next_attempt_at),
        "last_error": o.last_error,
        "created_at": _iso(o.created_at),
        "published_at": _iso(o.published_at),
    }


def schedule_out(s: Schedule) -> dict:
    return {
        "id": str(s.id),
        "tenant_id": str(s.tenant_id),
        "workflow_id": s.workflow_id,
        "version": s.version,
        "cron": s.cron_expression,
        "input": s.input,
        "enabled": s.enabled,
        "next_run_at": _iso(s.next_run_at),
        "last_run_at": _iso(s.last_run_at),
        "last_run_id": str(s.last_run_id) if s.last_run_id else None,
        "last_error": s.last_error,
        "created_at": _iso(s.created_at),
        "updated_at": _iso(s.updated_at),
    }


def paginate(items: list, total: int, limit: int, offset: int) -> dict:
    return {"items": items, "total": total, "limit": limit, "offset": offset}


# ---------------------------------------------------------------------------
# Request schemas

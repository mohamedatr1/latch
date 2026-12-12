"""Durable execution engine: definitions, runs, queue, leases, fencing.

All state transitions happen inside caller-owned transactions. PostgreSQL
(`func.now()`) is the authoritative clock for lease/deadline decisions.
Task delivery is at-least-once: handlers with external side effects must be
idempotent (keyed e.g. on tenant/run/activity/fencing-safe identifiers).
"""

from __future__ import annotations

import hashlib
import json
import random
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import and_, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from latch.domain import (
    ACTIVITY_TRANSITIONS,
    RUN_TRANSITIONS,
    ActivitySpec,
    InvalidTransition,
    assert_transition,
    backoff_delay,
)
from latch.models import (
    ActivityRun,
    ExecutionEvent,
    OutboxEvent,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)
from latch.observability import redact

TERMINAL_RUN = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}


class LeaseLost(Exception):
    pass


@dataclass
class ClaimedTask:
    activity_pk: uuid.UUID
    tenant_id: uuid.UUID
    run_id: uuid.UUID
    activity_id: str
    activity_type: str
    attempt: int
    fencing_token: int
    timeout_seconds: int
    max_attempts: int
    input: dict[str, Any]
    retry_policy: dict[str, Any]


def db_now(session: Session) -> datetime:
    return session.execute(select(func.now())).scalar_one()


def add_event(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    run_id: uuid.UUID,
    activity_id: str | None = None,
    event_type: str,
    from_status: str | None = None,
    to_status: str | None = None,
    actor: str = "system",
    worker_id: str | None = None,
    message: str | None = None,
    payload: dict[str, Any] | None = None,
) -> ExecutionEvent:
    event = ExecutionEvent(
        tenant_id=tenant_id,
        run_id=run_id,
        activity_id=activity_id,
        event_type=event_type,
        from_status=from_status,
        to_status=to_status,
        actor=actor,
        worker_id=worker_id,
        message=message,
        payload=redact(payload or {}),
    )
    session.add(event)
    return event


def add_outbox(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    aggregate_type: str,
    aggregate_id: str,
    event_type: str,
    payload: dict[str, Any],
) -> OutboxEvent:
    row = OutboxEvent(
        tenant_id=tenant_id,
        aggregate_type=aggregate_type,
        aggregate_id=aggregate_id,
        event_type=event_type,
        payload=redact(payload),
        status="PENDING",
    )
    session.add(row)
    return row


def _transition(table: dict[str, set[str]], current: str, new: str) -> None:
    if current != new:
        assert_transition(table, current, new)


# ---------------------------------------------------------------------------
# Definitions
# ---------------------------------------------------------------------------


def definition_hash(workflow_id: str, name: str, specs: list[ActivitySpec]) -> str:
    canonical = {
        "workflow_id": workflow_id,
        "name": name,
        "activities": [
            {
                "id": s.id,
                "type": s.type,
                "depends_on": s.depends_on,
                "input": s.input,
                "timeout_seconds": s.timeout_seconds,
                "max_attempts": s.max_attempts,
                "retry": s.retry,
            }
            for s in specs
        ],
    }
    return hashlib.sha256(json.dumps(canonical, sort_keys=True, default=str).encode()).hexdigest()


def spec_to_dict(spec: ActivitySpec) -> dict[str, Any]:
    return {
        "id": spec.id,
        "type": spec.type,
        "depends_on": spec.depends_on,
        "input": spec.input,
        "timeout_seconds": spec.timeout_seconds,
        "max_attempts": spec.max_attempts,
        "retry": spec.retry,
    }


def create_definition(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    workflow_id: str,
    name: str,
    description: str | None,
    timeout_seconds: int | None,
    specs: list[ActivitySpec],
    created_by: uuid.UUID | None,
) -> WorkflowDefinition:
    definition = {
        "workflow_id": workflow_id,
        "name": name,
        "description": description,
        "timeout_seconds": timeout_seconds,
        "activities": [spec_to_dict(s) for s in specs],
    }
    digest = definition_hash(workflow_id, name, specs)
    for _attempt in range(5):
        try:
            with session.begin_nested():
                version = (
                    session.execute(
                        select(func.coalesce(func.max(WorkflowDefinition.version), 0)).where(
                            WorkflowDefinition.tenant_id == tenant_id,
                            WorkflowDefinition.workflow_id == workflow_id,
                        )
                    ).scalar_one()
                    + 1
                )
                row = WorkflowDefinition(
                    tenant_id=tenant_id,
                    workflow_id=workflow_id,
                    version=version,
                    name=name,
                    description=description,
                    definition=definition,
                    definition_hash=digest,
                    timeout_seconds=timeout_seconds,
                    created_by=created_by,
                )
                session.add(row)
                session.flush()
            return row
        except IntegrityError:
            continue
    raise RuntimeError("could not allocate definition version after retries")


# ---------------------------------------------------------------------------
# Runs
# ---------------------------------------------------------------------------


def find_run_by_idempotency(session: Session, tenant_id: uuid.UUID, key: str) -> WorkflowRun | None:
    return session.execute(
        select(WorkflowRun).where(WorkflowRun.tenant_id == tenant_id, WorkflowRun.idempotency_key == key)
    ).scalar_one_or_none()


def start_run(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    definition: WorkflowDefinition,
    run_input: dict[str, Any],
    idempotency_key: str | None,
    actor: str,
) -> tuple[WorkflowRun, bool]:
    """Returns (run, created). Duplicate idempotency keys return existing."""
    if idempotency_key:
        existing = find_run_by_idempotency(session, tenant_id, idempotency_key)
        if existing is not None:
            return existing, False
    now = db_now(session)
    deadline = None
    if definition.timeout_seconds:
        deadline = now + timedelta(seconds=definition.timeout_seconds)
    run = WorkflowRun(
        tenant_id=tenant_id,
        definition_id=definition.id,
        workflow_id=definition.workflow_id,
        version=definition.version,
        status="PENDING",
        input=run_input or {},
        idempotency_key=idempotency_key,
        deadline_at=deadline,
    )
    session.add(run)
    session.flush()
    for spec in definition.definition.get("activities", []):
        session.add(
            ActivityRun(
                tenant_id=tenant_id,
                run_id=run.id,
                activity_id=spec["id"],
                activity_type=spec["type"],
                status="PENDING",
                max_attempts=spec.get("max_attempts", 3),
                timeout_seconds=spec.get("timeout_seconds", 60),
                retry_policy=spec.get("retry") or {},
                depends_on=spec.get("depends_on") or [],
                input=spec.get("input") or {},
            )
        )
    session.flush()
    add_event(
        session,
        tenant_id=tenant_id,
        run_id=run.id,
        event_type="run.created",
        from_status=None,
        to_status="PENDING",
        actor=actor,
        payload={"workflow_id": run.workflow_id, "version": run.version},
    )
    _promote_ready(session, run)
    recompute_run(session, run, actor=actor)
    try:
        session.flush()
    except IntegrityError:
        # Lost an idempotency race: return the winner.
        session.rollback()
        if idempotency_key:
            existing = find_run_by_idempotency(session, tenant_id, idempotency_key)
            if existing is not None:
                return existing, False
        raise
    return run, True


def _activities(session: Session, run_id: uuid.UUID) -> list[ActivityRun]:
    return list(
        session.execute(
            select(ActivityRun).where(ActivityRun.run_id == run_id).order_by(ActivityRun.created_at)
        ).scalars()
    )


def _promote_ready(session: Session, run: WorkflowRun, actor: str = "system") -> None:
    acts = _activities(session, run.id)
    by_id = {a.activity_id: a for a in acts}
    for act in acts:
        if act.status != "PENDING":
            continue
        if all((dep in by_id and by_id[dep].status == "COMPLETED") for dep in act.depends_on):
            _transition(ACTIVITY_TRANSITIONS, act.status, "READY")
            act.status = "READY"
            act.next_attempt_at = act.next_attempt_at or db_now(session)
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=run.id,
                activity_id=act.activity_id,
                event_type="activity.ready",
                from_status="PENDING",
                to_status="READY",
                actor=actor,
            )


def _set_run_terminal(
    session: Session, run: WorkflowRun, new_status: str, actor: str, error: str | None = None
) -> None:
    old = run.status
    _transition(RUN_TRANSITIONS, old, new_status)
    run.status = new_status
    run.finished_at = db_now(session)
    if error:
        run.error = error
    add_event(
        session,
        tenant_id=run.tenant_id,
        run_id=run.id,
        event_type=f"run.{new_status.lower()}",
        from_status=old,
        to_status=new_status,
        actor=actor,
        message=error,
    )
    add_outbox(
        session,
        tenant_id=run.tenant_id,
        aggregate_type="workflow_run",
        aggregate_id=str(run.id),
        event_type=f"run.{new_status.lower()}",
        payload={"run_id": str(run.id), "workflow_id": run.workflow_id, "status": new_status},
    )


def _cancel_siblings(session: Session, run: WorkflowRun, actor: str) -> None:
    for act in _activities(session, run.id):
        if act.status in ("PENDING", "READY", "RETRYING"):
            old = act.status
            act.status = "CANCELLED"
            act.finished_at = db_now(session)
            act.lease_expires_at = None
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=run.id,
                activity_id=act.activity_id,
                event_type="activity.cancelled",
                from_status=old,
                to_status="CANCELLED",
                actor=actor,
            )


def recompute_run(session: Session, run: WorkflowRun, actor: str = "system") -> None:
    """Derive run status from activity states. Call inside the txn."""
    if run.status in TERMINAL_RUN:
        return
    acts = _activities(session, run.id)
    if not acts:
        return
    _promote_ready(session, run, actor=actor)
    acts = _activities(session, run.id)

    if run.cancel_requested:
        _cancel_siblings(session, run, actor)
        if not any(a.status == "RUNNING" for a in acts):
            _set_run_terminal(session, run, "CANCELLED", actor)
        return

    failed = [a for a in acts if a.status in ("FAILED", "DEAD_LETTER", "TIMED_OUT")]
    if failed:
        _cancel_siblings(session, run, actor)
        first = failed[0]
        _set_run_terminal(
            session, run, "FAILED", actor, error=f"{first.activity_id}: {first.error or first.status}"
        )
        return

    if all(a.status == "COMPLETED" for a in acts):
        run.output = {a.activity_id: a.output for a in acts}
        _set_run_terminal(session, run, "COMPLETED", actor)
        return

    new_status = "RUNNING" if any(a.status in ("RUNNING", "READY") for a in acts) else "WAITING"
    if run.status != new_status:
        old = run.status
        _transition(RUN_TRANSITIONS, old, new_status)
        run.status = new_status
        if new_status == "RUNNING" and run.started_at is None:
            run.started_at = db_now(session)
        add_event(
            session,
            tenant_id=run.tenant_id,
            run_id=run.id,
            event_type="run.status_changed",
            from_status=old,
            to_status=new_status,
            actor=actor,
        )


def cancel_run(session: Session, run: WorkflowRun, actor: str) -> WorkflowRun:
    if run.status in TERMINAL_RUN:
        return run
    run.cancel_requested = True
    add_event(
        session,
        tenant_id=run.tenant_id,
        run_id=run.id,
        event_type="run.cancel_requested",
        from_status=run.status,
        to_status=run.status,
        actor=actor,
    )
    recompute_run(session, run, actor=actor)
    session.flush()
    return run


def retry_run(session: Session, run: WorkflowRun, actor: str) -> WorkflowRun:
    if run.status not in ("FAILED", "TIMED_OUT"):
        raise InvalidTransition(f"run in status {run.status} cannot be retried")
    old = run.status
    run.status = "RUNNING"
    run.cancel_requested = False
    run.error = None
    run.output = None
    run.finished_at = None
    add_event(
        session,
        tenant_id=run.tenant_id,
        run_id=run.id,
        event_type="run.retried",
        from_status=old,
        to_status="RUNNING",
        actor=actor,
    )
    for act in _activities(session, run.id):
        if act.status in ("FAILED", "DEAD_LETTER", "TIMED_OUT", "CANCELLED"):
            act.attempt = 0
            act.error = None
            act.error_code = None
            act.output = None
            act.finished_at = None
            act.worker_id = None
            act.lease_expires_at = None
            act.fencing_token = int(act.fencing_token or 0) + 1  # invalidate stale workers
            act.status = "PENDING"
            act.next_attempt_at = db_now(session)
    _promote_ready(session, run, actor=actor)
    # recompute may flip RUNNING->WAITING if nothing is runnable yet; that is fine.
    run.status = "RUNNING" if run.status == "RUNNING" else run.status
    session.flush()
    recompute_run(session, run, actor=actor)
    return run


# ---------------------------------------------------------------------------
# Queue: claim / heartbeat / complete / fail
# ---------------------------------------------------------------------------


def _claimable_run(run: WorkflowRun, now: datetime) -> bool:
    if run.cancel_requested or run.status in TERMINAL_RUN:
        return False
    return run.deadline_at is None or run.deadline_at > now


def claim_activity(
    session: Session,
    *,
    worker_id: str,
    tenant_id: uuid.UUID | None,
    lease_seconds: int,
    per_tenant_concurrency: int = 0,
) -> ClaimedTask | None:
    now = db_now(session)
    stmt = (
        select(ActivityRun)
        .join(WorkflowRun, WorkflowRun.id == ActivityRun.run_id)
        .where(
            or_(
                ActivityRun.status == "READY",
                and_(
                    ActivityRun.status == "RETRYING",
                    ActivityRun.next_attempt_at <= now,
                ),
            ),
            WorkflowRun.cancel_requested.is_(False),
            WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
            or_(WorkflowRun.deadline_at.is_(None), WorkflowRun.deadline_at > now),
        )
        .order_by(
            func.coalesce(ActivityRun.next_attempt_at, ActivityRun.created_at),
            ActivityRun.created_at,
        )
        .limit(50)
        .with_for_update(skip_locked=True, of=ActivityRun)
    )
    if tenant_id is not None:
        stmt = stmt.where(ActivityRun.tenant_id == tenant_id)
    candidates = list(session.execute(stmt).scalars())
    chosen: ActivityRun | None = None
    for cand in candidates:
        if per_tenant_concurrency and per_tenant_concurrency > 0:
            running = session.execute(
                select(func.count()).where(
                    ActivityRun.tenant_id == cand.tenant_id, ActivityRun.status == "RUNNING"
                )
            ).scalar_one()
            if running >= per_tenant_concurrency:
                continue
        chosen = cand
        break
    if chosen is None:
        return None

    run = session.get(WorkflowRun, chosen.run_id)
    assert run is not None
    old_status = chosen.status
    chosen.status = "RUNNING"
    chosen.attempt = int(chosen.attempt or 0) + 1
    chosen.fencing_token = int(chosen.fencing_token or 0) + 1
    chosen.worker_id = worker_id
    chosen.lease_expires_at = now + timedelta(seconds=lease_seconds)
    chosen.started_at = chosen.started_at or now
    chosen.finished_at = None
    chosen.error = None
    chosen.error_code = None
    add_event(
        session,
        tenant_id=chosen.tenant_id,
        run_id=run.id,
        activity_id=chosen.activity_id,
        event_type="activity.claimed",
        from_status=old_status,
        to_status="RUNNING",
        actor=f"worker:{worker_id}",
        worker_id=worker_id,
        payload={"attempt": chosen.attempt, "fencing_token": chosen.fencing_token},
    )
    if run.status == "PENDING":
        recompute_run(session, run, actor=f"worker:{worker_id}")
    elif run.status == "WAITING":
        _transition(RUN_TRANSITIONS, run.status, "RUNNING")
        run.status = "RUNNING"
        if run.started_at is None:
            run.started_at = now
    session.flush()

    # Handler input: static spec input merged with dependency outputs.
    dep_outputs: dict[str, Any] = {}
    if chosen.depends_on:
        acts = {a.activity_id: a for a in _activities(session, run.id)}
        for dep in chosen.depends_on:
            if dep in acts:
                dep_outputs[dep] = acts[dep].output
    merged: dict[str, Any] = dict(chosen.input or {})
    if dep_outputs:
        merged["_dependencies"] = dep_outputs
    if run.input:
        merged.setdefault("_run_input", run.input)
    return ClaimedTask(
        activity_pk=chosen.id,
        tenant_id=chosen.tenant_id,
        run_id=run.id,
        activity_id=chosen.activity_id,
        activity_type=chosen.activity_type,
        attempt=chosen.attempt,
        fencing_token=chosen.fencing_token,
        timeout_seconds=chosen.timeout_seconds,
        max_attempts=chosen.max_attempts,
        input=merged,
        retry_policy=chosen.retry_policy or {},
    )


def _guarded_activity(
    session: Session, pk: uuid.UUID, worker_id: str, fencing_token: int
) -> tuple[ActivityRun, WorkflowRun, datetime] | None:
    act = session.get(ActivityRun, pk)
    if act is None or act.status != "RUNNING":
        return None
    if act.worker_id != worker_id or int(act.fencing_token or 0) != fencing_token:
        return None
    now = db_now(session)
    if act.lease_expires_at is not None and act.lease_expires_at <= now:
        return None
    run = session.get(WorkflowRun, act.run_id)
    if run is None:
        return None
    return act, run, now


def heartbeat_activity(
    session: Session, pk: uuid.UUID, worker_id: str, fencing_token: int, lease_seconds: int
) -> str:
    """Returns ok | lease_lost | cancel_requested | not_found."""
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    if run.status in TERMINAL_RUN:
        return "lease_lost"
    if run.cancel_requested:
        return "cancel_requested"
    act.lease_expires_at = now + timedelta(seconds=lease_seconds)
    session.flush()
    return "ok"


def complete_activity(
    session: Session,
    pk: uuid.UUID,
    worker_id: str,
    fencing_token: int,
    output: dict[str, Any],
) -> str:
    """Returns completed | cancelled | lease_lost."""
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    if run.cancel_requested and run.status not in TERMINAL_RUN:
        act.status = "CANCELLED"
        act.finished_at = now
        act.lease_expires_at = None
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.cancelled",
            from_status="RUNNING",
            to_status="CANCELLED",
            actor=f"worker:{worker_id}",
            worker_id=worker_id,
        )
        recompute_run(session, run, actor=f"worker:{worker_id}")
        session.flush()
        return "cancelled"
    act.status = "COMPLETED"
    act.output = output if isinstance(output, dict) else {"result": output}
    act.finished_at = now
    act.lease_expires_at = None
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.completed",
        from_status="RUNNING",
        to_status="COMPLETED",
        actor=f"worker:{worker_id}",
        worker_id=worker_id,
        payload={"attempt": act.attempt},
    )
    add_outbox(
        session,
        tenant_id=act.tenant_id,
        aggregate_type="activity_run",
        aggregate_id=str(act.id),
        event_type="activity.completed",
        payload={
            "run_id": str(run.id),
            "activity_id": act.activity_id,
            "output": act.output,
        },
    )
    if run.status not in TERMINAL_RUN:
        recompute_run(session, run, actor=f"worker:{worker_id}")
    session.flush()
    return "completed"


def fail_activity(
    session: Session,
    pk: uuid.UUID,
    worker_id: str,
    fencing_token: int,
    *,
    error: str,
    error_code: str,
    classification: str,  # transient | permanent | timeout | cancelled
) -> str:
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    actor = f"worker:{worker_id}"
    run_terminal = run.status in TERMINAL_RUN

    if classification == "cancelled" or (run.cancel_requested and not run_terminal):
        act.status = "CANCELLED"
        act.finished_at = now
        act.lease_expires_at = None
        act.error = error
        act.error_code = error_code
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.cancelled",
            from_status="RUNNING",
            to_status="CANCELLED",
            actor=actor,
            worker_id=worker_id,
            message=error,
        )
        if not run_terminal:
            recompute_run(session, run, actor=actor)
        session.flush()
        return "cancelled"

    if classification == "permanent" or run_terminal:
        act.status = "FAILED"
        act.finished_at = now
        act.lease_expires_at = None
        act.error = error
        act.error_code = error_code
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.failed",
            from_status="RUNNING",
            to_status="FAILED",
            actor=actor,
            worker_id=worker_id,
            message=error,
            payload={"error_code": error_code, "attempt": act.attempt},
        )
        if not run_terminal:
            recompute_run(session, run, actor=actor)
        session.flush()
        return "failed"

    # Transient (including timeouts)
    if act.attempt < act.max_attempts:
        delay = backoff_delay(act.retry_policy or {}, act.attempt, random.random())
        act.status = "RETRYING"
        act.next_attempt_at = now + timedelta(seconds=delay)
        act.lease_expires_at = None
        act.error = error
        act.error_code = error_code
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.retry_scheduled",
            from_status="RUNNING",
            to_status="RETRYING",
            actor=actor,
            worker_id=worker_id,
            message=error,
            payload={"error_code": error_code, "attempt": act.attempt, "delay_seconds": delay},
        )
        if not run_terminal:
            recompute_run(session, run, actor=actor)
        session.flush()
        return "retrying"

    new_status = "TIMED_OUT" if classification == "timeout" else "DEAD_LETTER"
    act.status = new_status
    act.finished_at = now
    act.lease_expires_at = None
    act.error = error
    act.error_code = error_code
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type=f"activity.{new_status.lower()}",
        from_status="RUNNING",
        to_status=new_status,
        actor=actor,
        worker_id=worker_id,
        message=error,
        payload={"error_code": error_code, "attempt": act.attempt},
    )
    if not run_terminal:
        recompute_run(session, run, actor=actor)
    session.flush()
    return new_status.lower()


# ---------------------------------------------------------------------------
# Workers / reconciliation / outbox
# ---------------------------------------------------------------------------


def register_worker(
    session: Session,
    *,
    worker_id: str,
    tenant_id: uuid.UUID | None,
    host: str,
    pid: int,
    concurrency: int,
    metadata: dict[str, Any] | None = None,
) -> Worker:
    now = db_now(session)
    row = session.get(Worker, worker_id)
    if row is None:
        row = Worker(
            worker_id=worker_id,
            tenant_id=tenant_id,
            host=host,
            pid=pid,
            concurrency=concurrency,
            status="online",
            worker_metadata=metadata or {},
            last_heartbeat_at=now,
        )
        session.add(row)
    else:
        row.tenant_id = tenant_id
        row.host = host
        row.pid = pid
        row.concurrency = concurrency
        row.status = "online"
        row.worker_metadata = metadata or row.worker_metadata
        row.last_heartbeat_at = now
    session.flush()
    return row


def worker_heartbeat(session: Session, worker_id: str) -> bool:
    row = session.get(Worker, worker_id)
    if row is None:
        return False
    row.last_heartbeat_at = db_now(session)
    row.status = "online"
    session.flush()
    return True


def worker_offline(session: Session, worker_id: str) -> None:
    row = session.get(Worker, worker_id)
    if row is not None:
        row.status = "offline"
        session.flush()


def reconcile(session: Session) -> dict[str, int]:
    """Expire leases, enforce run deadlines, recompute affected runs."""
    now = db_now(session)
    counts = {"leases_expired": 0, "runs_timed_out": 0, "runs_recomputed": 0}

    expired = list(
        session.execute(
            select(ActivityRun).where(
                ActivityRun.status == "RUNNING",
                ActivityRun.lease_expires_at.is_not(None),
                ActivityRun.lease_expires_at <= now,
            )
        ).scalars()
    )
    affected_runs: set[uuid.UUID] = set()
    for act in expired:
        run = session.get(WorkflowRun, act.run_id)
        affected_runs.add(act.run_id)
        if run is not None and run.cancel_requested and run.status not in TERMINAL_RUN:
            act.status = "CANCELLED"
            act.finished_at = now
            act.error = "lease expired after cancellation"
            act.error_code = "LEASE_EXPIRED"
        elif act.attempt < act.max_attempts:
            delay = backoff_delay(act.retry_policy or {}, act.attempt, random.random())
            act.status = "RETRYING"
            act.next_attempt_at = now + timedelta(seconds=delay)
            act.error = "worker lease expired"
            act.error_code = "LEASE_EXPIRED"
        else:
            act.status = "DEAD_LETTER"
            act.finished_at = now
            act.error = "worker lease expired; attempts exhausted"
            act.error_code = "LEASE_EXPIRED"
        act.lease_expires_at = None
        act.worker_id = None
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=act.run_id,
            activity_id=act.activity_id,
            event_type="activity.lease_expired",
            from_status="RUNNING",
            to_status=act.status,
            actor="reconciler",
            message=act.error,
        )
        counts["leases_expired"] += 1

    timed_out_runs = list(
        session.execute(
            select(WorkflowRun).where(
                WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
                WorkflowRun.deadline_at.is_not(None),
                WorkflowRun.deadline_at <= now,
            )
        ).scalars()
    )
    for run in timed_out_runs:
        affected_runs.add(run.id)
        _cancel_siblings(session, run, "reconciler")
        _set_run_terminal(session, run, "TIMED_OUT", "reconciler", error="workflow deadline exceeded")
        counts["runs_timed_out"] += 1

    for run_id in affected_runs:
        run = session.get(WorkflowRun, run_id)
        if run is not None and run.status not in TERMINAL_RUN:
            recompute_run(session, run, actor="reconciler")
            counts["runs_recomputed"] += 1
    session.flush()
    return counts


def publish_outbox(session: Session, *, limit: int = 100) -> int:
    """Mark due outbox rows published. The delivery sink is the database
    itself (rows remain as the durable record); external subscribers poll
    ``GET /outbox``. This keeps the transactional guarantee honest: the
    event and the state change commit together."""
    now = db_now(session)
    rows = list(
        session.execute(
            select(OutboxEvent)
            .where(
                OutboxEvent.status == "PENDING",
                or_(OutboxEvent.next_attempt_at.is_(None), OutboxEvent.next_attempt_at <= now),
            )
            .order_by(OutboxEvent.created_at)
            .limit(limit)
            .with_for_update(skip_locked=True)
        ).scalars()
    )
    for row in rows:
        row.status = "PUBLISHED"
        row.published_at = now
        row.attempts = int(row.attempts or 0) + 1
    session.flush()
    return len(rows)


def queue_counts(session: Session, tenant_id: uuid.UUID | None = None) -> dict[str, Any]:
    stmt = select(ActivityRun.status, func.count()).group_by(ActivityRun.status)
    if tenant_id is not None:
        stmt = stmt.where(ActivityRun.tenant_id == tenant_id)
    counts = {str(k): int(v) for k, v in session.execute(stmt).all()}
    oldest_ready = session.execute(
        select(func.min(ActivityRun.created_at))
        .where(ActivityRun.status == "READY")
        .where(ActivityRun.tenant_id == tenant_id)
        if tenant_id
        else select(func.min(ActivityRun.created_at)).where(ActivityRun.status == "READY")
    ).scalar_one_or_none()
    tenants_stmt = select(
        ActivityRun.tenant_id,
        ActivityRun.status,
        func.count(),
    ).group_by(ActivityRun.tenant_id, ActivityRun.status)
    if tenant_id is not None:
        tenants_stmt = tenants_stmt.where(ActivityRun.tenant_id == tenant_id)
    per_tenant: dict[str, dict[str, Any]] = {}
    for tid, status, n in session.execute(tenants_stmt).all():
        entry = per_tenant.setdefault(
            str(tid), {"tenant_id": str(tid), "ready": 0, "running": 0, "dead_letter": 0}
        )
        if status == "READY":
            entry["ready"] = int(n)
        elif status == "RUNNING":
            entry["running"] = int(n)
        elif status == "DEAD_LETTER":
            entry["dead_letter"] = int(n)
    return {
        "counts": counts,
        "dead_letter": counts.get("DEAD_LETTER", 0),
        "retrying": counts.get("RETRYING", 0),
        "running": counts.get("RUNNING", 0),
        "ready": counts.get("READY", 0),
        "oldest_ready_at": oldest_ready.isoformat() if oldest_ready else None,
        "tenants": list(per_tenant.values()),
    }

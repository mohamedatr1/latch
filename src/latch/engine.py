"""Durable execution engine: definitions, runs, queue, leases, fencing.

All state transitions happen inside caller-owned transactions. PostgreSQL
(`func.now()`) is the authoritative clock for lease/deadline decisions.
Task delivery is at-least-once: handlers with external side effects must be
idempotent (keyed e.g. on tenant/run/activity/fencing-safe identifiers).
"""

from __future__ import annotations

import hashlib
import hmac
import json
import logging
import random
import smtplib
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

import httpx
from sqlalchemy import and_, delete, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from latch.cron import CronSchedule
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
    NotificationChannel,
    OutboxEvent,
    Schedule,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)
from latch.observability import redact

TERMINAL_RUN = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}

logger = logging.getLogger("latch.engine")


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
        if act.status in ("PENDING", "READY", "RETRYING", "WAITING_SIGNAL"):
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
        if act.status in ("FAILED", "DEAD_LETTER", "TIMED_OUT", "CANCELLED", "WAITING_SIGNAL"):
            act.attempt = 0
            act.error = None
            act.error_code = None
            act.output = None
            act.finished_at = None
            act.worker_id = None
            act.lease_expires_at = None
            act.signal_deadline_at = None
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
    act.signal_deadline_at = None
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
    act.signal_deadline_at = None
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
# Signals, schedules, retention
# ---------------------------------------------------------------------------


def park_activity(
    session: Session, pk: uuid.UUID, worker_id: str, fencing_token: int, signal_name: str | None
) -> str:
    """Park a claimed wait_signal activity until a signal arrives."""
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    act.status = "WAITING_SIGNAL"
    act.lease_expires_at = None
    timeout_s = (act.input or {}).get("signal_timeout_seconds")
    if isinstance(timeout_s, int | float) and timeout_s and float(timeout_s) > 0:
        act.signal_deadline_at = now + timedelta(seconds=float(timeout_s))
    if signal_name:
        merged = dict(act.input or {})
        merged.setdefault("signal", signal_name)
        act.input = merged
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.waiting_signal",
        from_status="RUNNING",
        to_status="WAITING_SIGNAL",
        actor=f"worker:{worker_id}",
        worker_id=worker_id,
        payload={"signal": signal_name},
    )
    if run.status not in TERMINAL_RUN:
        recompute_run(session, run, actor=f"worker:{worker_id}")
    session.flush()
    return "parked"


def signal_activity(
    session: Session,
    run: WorkflowRun,
    *,
    signal_name: str | None,
    payload: dict[str, Any],
    actor: str,
) -> ActivityRun | None:
    """Deliver a signal to the oldest WAITING_SIGNAL activity (optionally
    filtered by signal name). Returns the activity or None."""
    now = db_now(session)
    candidates = [
        a
        for a in _activities(session, run.id)
        if a.status == "WAITING_SIGNAL"
        and (signal_name is None or (a.input or {}).get("signal") == signal_name)
    ]
    if not candidates:
        return None
    act = candidates[0]
    merged = dict(act.input or {})
    merged["_signal"] = payload
    act.input = merged
    act.status = "READY"
    act.signal_deadline_at = None
    act.next_attempt_at = now
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.signal_received",
        from_status="WAITING_SIGNAL",
        to_status="READY",
        actor=actor,
        payload={"signal": signal_name, "payload": payload},
    )
    recompute_run(session, run, actor=actor)
    session.flush()
    return act


def signal_activity_by_pk(
    session: Session,
    activity_pk: uuid.UUID,
    *,
    tenant_id: uuid.UUID,
    payload: dict[str, Any],
    actor: str,
) -> ActivityRun | None:
    """Deliver a signal to one specific parked activity (approval inbox)."""
    act = session.get(ActivityRun, activity_pk)
    if act is None or act.tenant_id != tenant_id or act.status != "WAITING_SIGNAL":
        return None
    run = session.get(WorkflowRun, act.run_id)
    if run is None:
        return None
    now = db_now(session)
    merged = dict(act.input or {})
    merged["_signal"] = payload
    act.input = merged
    act.status = "READY"
    act.signal_deadline_at = None
    act.next_attempt_at = now
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.signal_received",
        from_status="WAITING_SIGNAL",
        to_status="READY",
        actor=actor,
        payload={"signal": merged.get("signal"), "payload": payload},
    )
    recompute_run(session, run, actor=actor)
    session.flush()
    return act


def process_schedules(session: Session) -> int:
    """Fire due schedules. Each firing is an idempotent run creation keyed
    by (schedule, scheduled slot), so reconciler races cannot duplicate."""
    now = db_now(session)
    due = list(
        session.execute(
            select(Schedule)
            .where(Schedule.enabled.is_(True), Schedule.next_run_at.is_not(None), Schedule.next_run_at <= now)
            .order_by(Schedule.next_run_at)
            .limit(100)
            .with_for_update(skip_locked=True)
        ).scalars()
    )
    fired = 0
    for schedule in due:
        slot = schedule.next_run_at
        assert slot is not None
        stmt = select(WorkflowDefinition).where(
            WorkflowDefinition.tenant_id == schedule.tenant_id,
            WorkflowDefinition.workflow_id == schedule.workflow_id,
        )
        if schedule.version is not None:
            stmt = stmt.where(WorkflowDefinition.version == schedule.version)
        definition = session.execute(
            stmt.order_by(WorkflowDefinition.version.desc()).limit(1)
        ).scalar_one_or_none()
        if definition is None:
            schedule.enabled = False
            schedule.next_run_at = None
            schedule.last_error = f"workflow {schedule.workflow_id} not found; schedule disabled"
            continue
        run, _created = start_run(
            session,
            tenant_id=schedule.tenant_id,
            definition=definition,
            run_input=schedule.input or {},
            idempotency_key=f"schedule:{schedule.id}:{slot.isoformat()}",
            actor=f"schedule:{schedule.id}",
        )
        schedule.last_run_at = now
        schedule.last_run_id = run.id
        schedule.last_error = None
        schedule.next_run_at = CronSchedule(schedule.cron_expression).next_after(now)
        fired += 1
    session.flush()
    return fired


def purge_retention(
    session: Session,
    *,
    retention_days: int,
    batch_limit: int = 1000,
    tenant_id: uuid.UUID | None = None,
) -> int:
    """Delete terminal runs finished before the retention cutoff (cascade
    removes activities, events and outbox rows). ``tenant_id=None`` purges
    deployment-wide (worker reconciler); the API always passes its tenant."""
    if retention_days <= 0:
        return 0
    now = db_now(session)
    cutoff = now - timedelta(days=retention_days)
    stmt = select(WorkflowRun.id).where(
        WorkflowRun.status.in_(list(TERMINAL_RUN)),
        WorkflowRun.finished_at.is_not(None),
        WorkflowRun.finished_at < cutoff,
    )
    if tenant_id is not None:
        stmt = stmt.where(WorkflowRun.tenant_id == tenant_id)
    ids = list(session.execute(stmt.limit(batch_limit)).scalars())
    if not ids:
        return 0
    session.execute(delete(WorkflowRun).where(WorkflowRun.id.in_(ids)))
    session.flush()
    return len(ids)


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


def reconcile(session: Session, *, retention_days: int = 0) -> dict[str, int]:
    """Expire leases, enforce run deadlines, fire schedules, purge retained
    runs past the retention window, and recompute affected runs."""
    now = db_now(session)
    counts = {
        "leases_expired": 0,
        "runs_timed_out": 0,
        "runs_recomputed": 0,
        "schedules_fired": 0,
        "runs_purged": 0,
        "signals_timed_out": 0,
    }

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

    # Signal deadlines: parked activities whose signal never arrived.
    signal_timed_out = list(
        session.execute(
            select(ActivityRun)
            .where(
                ActivityRun.status == "WAITING_SIGNAL",
                ActivityRun.signal_deadline_at.is_not(None),
                ActivityRun.signal_deadline_at <= now,
            )
            .limit(100)
        ).scalars()
    )
    for act in signal_timed_out:
        affected_runs.add(act.run_id)
        on_timeout = (act.input or {}).get("on_signal_timeout", "fail")
        act.signal_deadline_at = None
        if on_timeout == "continue":
            merged = dict(act.input or {})
            merged["_signal"] = {"timeout": True, "signal": merged.get("signal")}
            act.input = merged
            act.status = "READY"
            act.next_attempt_at = now
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=act.run_id,
                activity_id=act.activity_id,
                event_type="activity.signal_timeout_continue",
                from_status="WAITING_SIGNAL",
                to_status="READY",
                actor="reconciler",
            )
        else:
            act.status = "FAILED"
            act.finished_at = now
            act.error = "signal deadline exceeded"
            act.error_code = "SIGNAL_TIMEOUT"
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=act.run_id,
                activity_id=act.activity_id,
                event_type="activity.signal_timeout",
                from_status="WAITING_SIGNAL",
                to_status="FAILED",
                actor="reconciler",
                message=act.error,
            )
        counts["signals_timed_out"] += 1

    for run_id in affected_runs:
        run = session.get(WorkflowRun, run_id)
        if run is not None and run.status not in TERMINAL_RUN:
            recompute_run(session, run, actor="reconciler")
            counts["runs_recomputed"] += 1

    counts["schedules_fired"] = process_schedules(session)
    if retention_days and retention_days > 0:
        counts["runs_purged"] = purge_retention(session, retention_days=retention_days)
    session.flush()
    return counts


def url_block_reason(url: str, *, allow_private: bool = False) -> str | None:
    """SSRF guard for outbound webhook/Slack targets.

    Link-local/reserved/multicast destinations (cloud metadata endpoints)
    are always blocked. Private/loopback destinations are blocked unless
    ``allow_private`` is set (local development receivers).
    """
    import ipaddress
    import socket
    from urllib.parse import urlparse

    parsed = urlparse(url)
    host = parsed.hostname
    if not host:
        return "missing host"
    if host in {"metadata.google.internal", "metadata"}:
        return "cloud metadata host"
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror as exc:
        return f"cannot resolve host: {exc}"
    for info in infos:
        ip_str = info[4][0]
        try:
            ip = ipaddress.ip_address(ip_str)
        except ValueError:
            continue
        if ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return f"{ip} is a blocked range (metadata/link-local/reserved)"
        if not allow_private and (ip.is_private or ip.is_loopback):
            return f"{ip} is private/loopback (set LATCH_WEBHOOK_ALLOW_PRIVATE=true to allow)"
    return None


def _sign_webhook(secret: str | None, body: bytes) -> str | None:
    if not secret:
        return None
    return "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()


def _deliver_notifications(
    session: Session,
    row: OutboxEvent,
    envelope: dict[str, Any],
    body: bytes,
    *,
    smtp_host: str | None,
    smtp_port: int,
    smtp_username: str | None,
    smtp_password: str | None,
    smtp_from: str,
    smtp_use_tls: bool,
    timeout_seconds: float,
    webhook_allow_private: bool = False,
) -> int:
    """Deliver one outbox event to the tenant's notification channels.

    Returns the number of successful deliveries. Failures are logged and
    never affect the outbox row itself (channels are best-effort mirrors;
    the configured global webhook / DB record remains authoritative)."""
    channels = list(
        session.execute(
            select(NotificationChannel).where(
                NotificationChannel.tenant_id == row.tenant_id,
                NotificationChannel.enabled.is_(True),
            )
        ).scalars()
    )
    delivered = 0
    for channel in channels:
        events = channel.events or []
        if events and row.event_type not in events and "*" not in events:
            continue
        try:
            if channel.kind in ("webhook", "slack"):
                blocked = url_block_reason(channel.target, allow_private=webhook_allow_private)
                if blocked:
                    raise RuntimeError(f"target blocked by SSRF guard: {blocked}")
            if channel.kind == "webhook":
                headers = {"Content-Type": "application/json", "X-Latch-Event": row.event_type}
                sig = _sign_webhook(channel.secret, body)
                if sig:
                    headers["X-Latch-Signature"] = sig
                resp = httpx.post(channel.target, content=body, headers=headers, timeout=timeout_seconds)
                if not (200 <= resp.status_code < 300):
                    raise RuntimeError(f"webhook HTTP {resp.status_code}")
            elif channel.kind == "slack":
                text = (
                    f"Latch {row.event_type} — {row.aggregate_type} {row.aggregate_id} "
                    f"(tenant {row.tenant_id})"
                )
                resp = httpx.post(channel.target, json={"text": text}, timeout=timeout_seconds)
                if not (200 <= resp.status_code < 300):
                    raise RuntimeError(f"slack HTTP {resp.status_code}")
            elif channel.kind == "email":
                if not smtp_host:
                    logger.warning("notification channel %s: SMTP not configured, skipped", channel.id)
                    continue
                message = (
                    f"Subject: [Latch] {row.event_type} — {row.aggregate_id}\r\n"
                    f"From: {smtp_from}\r\nTo: {channel.target}\r\n\r\n"
                    + json.dumps(envelope, indent=2, sort_keys=True, default=str)
                )
                with smtplib.SMTP(smtp_host, smtp_port, timeout=timeout_seconds) as smtp:
                    if smtp_use_tls:
                        smtp.starttls()
                    if smtp_username:
                        smtp.login(smtp_username, smtp_password or "")
                    smtp.sendmail(smtp_from, [channel.target], message)
            else:
                logger.warning("notification channel %s: unknown kind %r", channel.id, channel.kind)
                continue
            delivered += 1
        except Exception as exc:
            logger.warning(
                "notification delivery failed channel=%s kind=%s error=%s",
                channel.id,
                channel.kind,
                exc,
            )
    return delivered


def publish_outbox(
    session: Session,
    *,
    limit: int = 100,
    webhook_url: str | None = None,
    webhook_secret: str | None = None,
    webhook_max_attempts: int = 5,
    timeout_seconds: float = 5.0,
    smtp_host: str | None = None,
    smtp_port: int = 587,
    smtp_username: str | None = None,
    smtp_password: str | None = None,
    smtp_from: str = "latch@localhost",
    smtp_use_tls: bool = True,
    webhook_allow_private: bool = False,
) -> int:
    """Deliver due outbox rows.

    Without a webhook URL the database itself is the delivery sink: rows are
    marked PUBLISHED as the durable record (subscribers poll ``GET /outbox``).
    With a webhook URL each event is POSTed as JSON with an optional
    ``X-Latch-Signature: sha256=...`` HMAC header; failures retry with
    backoff and end in FAILED after ``webhook_max_attempts``.

    Note: delivery happens while holding the row locks in this transaction
    (bounded by ``timeout_seconds`` per row), which keeps at-least-once
    semantics simple: a crash mid-delivery redelivers on the next pass.
    Receivers must therefore be idempotent.
    """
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
    delivered = 0

    def _notify(row_: OutboxEvent, envelope_: dict[str, Any], body_: bytes) -> None:
        _deliver_notifications(
            session,
            row_,
            envelope_,
            body_,
            smtp_host=smtp_host,
            smtp_port=smtp_port,
            smtp_username=smtp_username,
            smtp_password=smtp_password,
            smtp_from=smtp_from,
            smtp_use_tls=smtp_use_tls,
            timeout_seconds=timeout_seconds,
            webhook_allow_private=webhook_allow_private,
        )

    client = httpx.Client(timeout=timeout_seconds) if webhook_url else None
    try:
        for row in rows:
            row.attempts = int(row.attempts or 0) + 1
            envelope = {
                "event": row.event_type,
                "aggregate_type": row.aggregate_type,
                "aggregate_id": row.aggregate_id,
                "tenant_id": str(row.tenant_id),
                "payload": row.payload,
                "created_at": row.created_at.isoformat() if row.created_at else None,
            }
            body = json.dumps(envelope, sort_keys=True, default=str).encode()

            if client is None:
                row.status = "PUBLISHED"
                row.published_at = now
                row.last_error = None
                delivered += 1
                _notify(row, envelope, body)
                continue
            headers = {
                "Content-Type": "application/json",
                "X-Latch-Event": row.event_type,
                "X-Latch-Delivery-Attempt": str(row.attempts),
            }
            signature = _sign_webhook(webhook_secret, body)
            if signature:
                headers["X-Latch-Signature"] = signature
            assert webhook_url is not None
            blocked_reason = url_block_reason(webhook_url, allow_private=webhook_allow_private)
            if blocked_reason:
                row.last_error = f"webhook target blocked by SSRF guard: {blocked_reason}"
                if row.attempts >= webhook_max_attempts:
                    row.status = "FAILED"
                else:
                    row.next_attempt_at = now + timedelta(seconds=30)
                continue
            try:
                resp = client.post(webhook_url, content=body, headers=headers)
                if 200 <= resp.status_code < 300:
                    row.status = "PUBLISHED"
                    row.published_at = now
                    row.last_error = None
                    delivered += 1
                    _notify(row, envelope, body)
                    continue
                last_error = f"webhook returned HTTP {resp.status_code}"
            except Exception as exc:  # network error: retryable until attempts exhausted
                last_error = f"{type(exc).__name__}: {exc}"
            row.last_error = last_error
            if row.attempts >= webhook_max_attempts:
                row.status = "FAILED"
            else:
                delay = backoff_delay(
                    {
                        "initial_delay_seconds": 5.0,
                        "max_delay_seconds": 300.0,
                        "multiplier": 2.0,
                        "jitter": 0.2,
                    },
                    row.attempts,
                    random.random(),
                )
                row.next_attempt_at = now + timedelta(seconds=delay)
    finally:
        if client is not None:
            client.close()
    session.flush()
    return delivered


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

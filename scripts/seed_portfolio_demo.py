"""Seed an isolated, clearly-labeled synthetic demo tenant via the real engine.

Tenant: slug ``demo`` (name "Latch Demo (synthetic)") — safe to reset at any
time; production tenants are untouched. Re-running deletes and recreates the
demo tenant deterministically (same definitions, users, and run shapes).

Users (demo only):
  demo-admin@latch.demo  / demo-admin-password-1   (admin)
  visitor@latch.demo     / visitor-password-1      (viewer, read-only)

Populates through the actual engine + a real in-process worker drain:
  - order-fulfilment definition + a COMPLETED run (with one payment retry)
  - approval-flow definition + a run parked on wait_signal (Approvals inbox)
  - failing-job definition + a DEAD_LETTER run (Dead letter page)
  - a cancelled run, a schedule-fired completed run (Schedules page)
  - a demo worker registration, a webhook notification channel, pending
    outbox events from the completions, quotas (100/day, 10 active)

Usage: python scripts/seed_portfolio_demo.py [--database-url URL]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


async def _drain(worker, max_rounds: int = 100) -> int:
    executed = 0
    for _ in range(max_rounds):
        task = await worker.claim_one()
        if task is None:
            return executed
        await worker._execute(task)
        executed += 1
    return executed


async def amain(database_url: str) -> dict:
    os.environ["DATABASE_URL"] = database_url
    from sqlalchemy import delete, select, update

    from latch import engine
    from latch.config import Settings
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.handlers import builtin_handlers
    from latch.models import (
        ActivityRun,
        ApiKey,
        NotificationChannel,
        Schedule,
        Tenant,
        User,
    )
    from latch.security import hash_password, new_api_key
    from latch.worker import Worker

    factory = get_session_factory()

    # --- reset demo tenant (cascades to all its data) ---------------------
    db = factory()
    try:
        db.execute(delete(Tenant).where(Tenant.slug == "demo"))
        db.commit()
        tenant = Tenant(
            name="Latch Demo (synthetic)",
            slug="demo",
            max_runs_per_day=100,
            max_active_runs=10,
        )
        db.add(tenant)
        db.flush()
        admin = User(
            tenant_id=tenant.id,
            email="demo-admin@latch.demo",
            password_hash=hash_password("demo-admin-password-1"),
            role="admin",
        )
        visitor = User(
            tenant_id=tenant.id,
            email="visitor@latch.demo",
            password_hash=hash_password("visitor-password-1"),
            role="viewer",
        )
        db.add_all([admin, visitor])
        db.commit()
        tenant_id = tenant.id
    finally:
        db.close()

    # --- definitions -------------------------------------------------------
    def define(workflow_id, name, activities, timeout=None):
        specs, _ = validate_definition(workflow_id, activities, timeout)
        s = factory()
        try:
            row = engine.create_definition(
                s,
                tenant_id=tenant_id,
                workflow_id=workflow_id,
                name=name,
                description=f"Demo workflow: {name}",
                timeout_seconds=timeout,
                specs=specs,
                created_by=None,
            )
            s.commit()
            return row
        finally:
            s.close()

    fast_retry = {"initial_delay_seconds": 0, "max_delay_seconds": 0, "multiplier": 1, "jitter": 0}
    order_def = define(
        "order-fulfilment",
        "Order fulfilment",
        [
            {"id": "validate", "type": "echo", "input": {"order": "1001"}},
            {
                "id": "charge",
                "type": "flaky",
                "input": {"fail_times": 1},
                "depends_on": ["validate"],
                "max_attempts": 3,
                "retry": fast_retry,
            },
            {"id": "ship", "type": "sleep", "input": {"seconds": 0.2}, "depends_on": ["charge"]},
        ],
    )
    approval_def = define(
        "approval-flow",
        "Approval flow",
        [
            {
                "id": "approve",
                "type": "wait_signal",
                "input": {
                    "signal": "approval",
                    "signal_timeout_seconds": 86400,
                    "on_signal_timeout": "continue",
                },
            },
            {"id": "done", "type": "upper", "input": {"text": "approved"}, "depends_on": ["approve"]},
        ],
    )
    report_def = define(
        "nightly-report",
        "Nightly report",
        [
            {"id": "collect", "type": "echo", "input": {"report": "sales"}},
            {"id": "summarize", "type": "upper", "input": {"text": "done"}, "depends_on": ["collect"]},
        ],
    )
    failing_def = define(
        "failing-job",
        "Failing job (demo)",
        [
            {
                "id": "flaky",
                "type": "flaky",
                "input": {"fail_times": 99},
                "max_attempts": 2,
                "retry": fast_retry,
            },
        ],
    )

    # --- worker -------------------------------------------------------------
    settings = Settings(
        database_url=database_url,
        worker_tenant_id=str(tenant_id),
        lease_seconds=30,
        heartbeat_seconds=5,
        claim_poll_seconds=0.05,
    )
    worker = Worker(
        builtin_handlers(),
        settings=settings,
        worker_id="demo-worker-01",
    )
    await worker.register()

    def start(definition, key, run_input=None):
        s = factory()
        try:
            run, _created = engine.start_run(
                s,
                tenant_id=tenant_id,
                definition=definition,
                run_input=run_input or {},
                idempotency_key=key,
                actor="seed:demo",
            )
            s.commit()
            return run.id
        finally:
            s.close()

    def run_status(run_id):
        s = factory()
        try:
            from latch.models import WorkflowRun

            row = s.get(WorkflowRun, run_id)
            return row.status if row else None
        finally:
            s.close()

    # R1: order-fulfilment completes (payment retries once, then succeeds)
    start(order_def, "demo-order-1001", {"order_id": "1001"})
    await _drain(worker)

    # R2: approval-flow parks on the signal
    start(approval_def, "demo-approval-1")
    await _drain(worker)

    # R3: failing-job exhausts attempts -> DEAD_LETTER
    failing_run = start(failing_def, "demo-failing-1")
    for _ in range(4):
        await _drain(worker)
        s = factory()
        try:
            act = s.execute(select(ActivityRun).where(ActivityRun.run_id == failing_run)).scalar_one()
            if act.status == "RETRYING":
                s.execute(
                    update(ActivityRun)
                    .where(ActivityRun.id == act.id)
                    .values(next_attempt_at=engine.db_now(s))
                )
                s.commit()
            else:
                break
        finally:
            s.close()

    # R4: a cancelled run
    cancelled_run = start(order_def, "demo-order-cancelled")
    s = factory()
    try:
        from latch.models import WorkflowRun

        row = s.get(WorkflowRun, cancelled_run)
        engine.cancel_run(s, row, actor="seed:demo")
        s.commit()
    finally:
        s.close()

    # R5: schedule-fired nightly report (due now -> fires -> completes)
    s = factory()
    try:
        schedule = Schedule(
            tenant_id=tenant_id,
            workflow_id="nightly-report",
            version=None,
            cron_expression="0 2 * * *",
            input={},
            enabled=True,
            next_run_at=engine.db_now(s),
        )
        s.add(schedule)
        s.commit()
        schedule_id = schedule.id
        engine.process_schedules(s)
        s.commit()
    finally:
        s.close()
    await _drain(worker)

    # --- notification channel + demo API key --------------------------------
    db = factory()
    try:
        db.add(
            NotificationChannel(
                tenant_id=tenant_id,
                name="Demo webhook (example.com)",
                kind="webhook",
                target="https://example.com/latch-demo-hook",
                secret="demo-webhook-secret",
                events=["run.completed", "run.failed"],
            )
        )
        plaintext, prefix, key_hash = new_api_key()
        db.add(
            ApiKey(
                tenant_id=tenant_id,
                name="demo-scripting",
                key_hash=key_hash,
                prefix=prefix,
                role="operator",
            )
        )
        db.commit()
    finally:
        db.close()

    # --- summary via the same queries the UI uses ---------------------------
    db = factory()
    try:
        from latch.models import WorkflowRun

        runs = db.execute(
            select(WorkflowRun.id, WorkflowRun.workflow_id, WorkflowRun.status)
            .where(WorkflowRun.tenant_id == tenant_id)
            .order_by(WorkflowRun.created_at)
        ).all()
        sched = db.get(Schedule, schedule_id)
        summary = {
            "tenant_slug": "demo",
            "tenant_name": "Latch Demo (synthetic)",
            "admin": {"email": "demo-admin@latch.demo", "password": "demo-admin-password-1"},
            "visitor": {
                "email": "visitor@latch.demo",
                "password": "visitor-password-1",
                "role": "viewer (read-only)",
            },
            "demo_api_key_plaintext_shown_once": plaintext,
            "definitions": {
                "order-fulfilment": str(order_def.id),
                "approval-flow": str(approval_def.id),
                "nightly-report": str(report_def.id),
                "failing-job": str(failing_def.id),
            },
            "runs": [{"id": str(rid), "workflow_id": wf, "status": st} for rid, wf, st in runs],
            "schedule": {
                "id": str(schedule_id),
                "cron": sched.cron_expression if sched else None,
                "next_run_at": sched.next_run_at.isoformat() if sched and sched.next_run_at else None,
                "last_run_id": str(sched.last_run_id) if sched and sched.last_run_id else None,
            },
            "quotas": {"max_runs_per_day": 100, "max_active_runs": 10},
            "worker": "demo-worker-01 (registered at seed time; heartbeat ages in the UI)",
        }
        return summary
    finally:
        db.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database-url",
        default=os.environ.get("DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"),
    )
    args = parser.parse_args()
    summary = asyncio.run(amain(args.database_url))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

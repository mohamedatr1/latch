"""Load test against a real database.

Creates N single-activity echo runs (or multi-activity workflows), drains
them with K in-process workers, and reports measured throughput/latency
derived from database timestamps. Hardware conditions are printed in the
report; numbers are measured, never invented.

Usage: python scripts/load_test.py --runs 200 --activities 3 --workers 4
Requires DATABASE_URL (migrated). Uses its own tenant slug `loadtest`.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import platform
import statistics
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402


async def main_async(args) -> dict:
    from latch import engine
    from latch.config import Settings
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.handlers import builtin_handlers
    from latch.models import Tenant, User, WorkflowRun
    from latch.security import hash_password
    from latch.worker import Worker

    factory = get_session_factory()
    db = factory()
    try:
        tenant = db.execute(select(Tenant).where(Tenant.slug == "loadtest")).scalar_one_or_none()
        if tenant is None:
            tenant = Tenant(name="Load Test", slug="loadtest")
            db.add(tenant)
            db.flush()
            db.add(
                User(
                    tenant_id=tenant.id,
                    email="load@loadtest.test",
                    password_hash=hash_password("load-test-password-1"),
                    role="admin",
                )
            )
            db.commit()
        activities = [
            {"id": f"a{i}", "type": "echo", "input": {"i": i}, **({"depends_on": [f"a{i-1}"]} if i else {})}
            for i in range(args.activities)
        ]
        specs, _ = validate_definition("load-wf", activities)
        definition = engine.create_definition(
            db,
            tenant_id=tenant.id,
            workflow_id="load-wf",
            name="Load WF",
            description=None,
            timeout_seconds=None,
            specs=specs,
            created_by=None,
        )
        db.commit()
        run_ids = []
        started = time.perf_counter()
        for n in range(args.runs):
            run, _ = engine.start_run(
                db,
                tenant_id=tenant.id,
                definition=definition,
                run_input={},
                idempotency_key=f"load-{args.mark}-{n}",
                actor="load-test",
            )
            run_ids.append(run.id)
        db.commit()
        created_at = time.perf_counter() - started
    finally:
        db.close()

    settings = Settings(
        worker_tenant_id=str(tenant.id),
        worker_concurrency=args.workers,
        lease_seconds=60,
        heartbeat_seconds=10,
        claim_poll_seconds=0.02,
        reconcile_seconds=5,
    )
    workers = [
        Worker(
            builtin_handlers(),
            settings=settings,
            worker_id=f"load-{i}-{uuid.uuid4().hex[:8]}",
        )
        for i in range(args.workers)
    ]
    for w in workers:
        await w.register()

    def all_terminal() -> bool:
        db = factory()
        try:
            for rid in run_ids:
                row = db.get(WorkflowRun, rid)
                if not row or row.status not in ("COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"):
                    return False
            return True
        finally:
            db.close()

    async def worker_loop(w):
        while not all_terminal():
            task = await w.claim_one()
            if task is None:
                await asyncio.sleep(0.05)
                continue
            await w._execute(task)

    t0 = time.perf_counter()
    await asyncio.wait_for(asyncio.gather(*(worker_loop(w) for w in workers)), timeout=args.timeout)
    elapsed = time.perf_counter() - t0

    db = factory()
    latencies_ms = []
    completed = 0
    try:
        for rid in run_ids:
            row = db.get(WorkflowRun, rid)
            if row.status == "COMPLETED" and row.started_at and row.finished_at:
                completed += 1
                latencies_ms.append((row.finished_at - row.created_at).total_seconds() * 1000)
    finally:
        db.close()

    def pct(p):
        if not latencies_ms:
            return None
        s = sorted(latencies_ms)
        return round(s[min(len(s) - 1, int(p * len(s)))], 3)

    return {
        "runs_requested": args.runs,
        "activities_per_run": args.activities,
        "workers": args.workers,
        "completed": completed,
        "creation_seconds": round(created_at, 3),
        "drain_seconds": round(elapsed, 3),
        "throughput_runs_per_second": round(completed / elapsed, 2) if elapsed else None,
        "latency_ms": {
            "min": round(min(latencies_ms), 3) if latencies_ms else None,
            "mean": round(statistics.mean(latencies_ms), 3) if latencies_ms else None,
            "p50": pct(0.50),
            "p95": pct(0.95),
            "max": round(max(latencies_ms), 3) if latencies_ms else None,
        },
        "platform": platform.platform(),
        "python": platform.python_version(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=100)
    parser.add_argument("--activities", type=int, default=1)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--mark", default=str(int(time.time())))
    args = parser.parse_args()
    report = asyncio.run(main_async(args))
    print(json.dumps(report, indent=2))
    return 0 if report["completed"] == report["runs_requested"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

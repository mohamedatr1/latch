"""Failure-injection test: kill a worker mid-activity, verify recovery.

Spawns the sample worker as a real subprocess executing a `sleep` activity,
kills it forcibly (taskkill /F on Windows, SIGKILL on POSIX), waits for the
lease to expire, starts a replacement worker, and verifies from the database
that the run completes on a later attempt with a higher fencing token.

Requires: DATABASE_URL pointing at a migrated database (run
`alembic upgrade head` first). Exit 0 = recovered, 1 = not recovered.
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402


def kill_hard(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        proc.send_signal(signal.SIGKILL)
    proc.wait(timeout=30)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()

    from latch import engine
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.models import ActivityRun, Tenant, User, WorkflowRun
    from latch.security import hash_password

    factory = get_session_factory()
    db = factory()
    try:
        tenant = db.execute(select(Tenant).where(Tenant.slug == "failinject")).scalar_one_or_none()
        if tenant is None:
            tenant = Tenant(name="Failure Injection", slug="failinject")
            db.add(tenant)
            db.flush()
            db.add(
                User(
                    tenant_id=tenant.id,
                    email="fi@failinject.test",
                    password_hash=hash_password("failure-injection-1"),
                    role="admin",
                )
            )
            db.commit()
        specs, _ = validate_definition(
            "sleeper",
            [
                {
                    "id": "sleep",
                    "type": "sleep",
                    "input": {"seconds": 6},
                    "timeout_seconds": 120,
                    "max_attempts": 3,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                }
            ],
        )
        definition = engine.create_definition(
            db,
            tenant_id=tenant.id,
            workflow_id="sleeper",
            name="Sleeper",
            description=None,
            timeout_seconds=None,
            specs=specs,
            created_by=None,
        )
        db.commit()
        run, _ = engine.start_run(
            db,
            tenant_id=tenant.id,
            definition=definition,
            run_input={},
            idempotency_key=f"fi-{int(time.time())}",
            actor="failure-injection",
        )
        db.commit()
        run_id = run.id
        tenant_id = tenant.id
    finally:
        db.close()

    env = {
        **os.environ,
        "LATCH_LEASE_SECONDS": "3",
        "LATCH_HEARTBEAT_SECONDS": "1",
        "LATCH_RECONCILE_SECONDS": "1",
        "LATCH_CLAIM_POLL_SECONDS": "0.2",
        "LATCH_TENANT_ID": str(tenant_id),
    }
    python = sys.executable
    worker1 = subprocess.Popen(
        [python, str(ROOT / "examples" / "sample_worker.py")],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    evidence: dict = {"run_id": str(run_id)}
    worker2: subprocess.Popen | None = None
    try:
        # Wait until the activity is actually RUNNING under worker1.
        deadline = time.time() + 60
        first_fencing = None
        while time.time() < deadline:
            db = factory()
            try:
                act = db.execute(select(ActivityRun).where(ActivityRun.run_id == run_id)).scalar_one()
                if act.status == "RUNNING" and act.worker_id:
                    first_fencing = act.fencing_token
                    evidence["first_worker"] = act.worker_id
                    evidence["first_fencing_token"] = first_fencing
                    evidence["first_attempt"] = act.attempt
                    break
            finally:
                db.close()
            time.sleep(0.25)
        if first_fencing is None:
            raise RuntimeError("activity never entered RUNNING")

        time.sleep(1.0)  # let it be firmly mid-activity
        kill_hard(worker1)
        evidence["killed_worker_pid"] = worker1.pid

        # Replacement worker: reconciles the expired lease and re-executes.
        worker2 = subprocess.Popen(
            [python, str(ROOT / "examples" / "sample_worker.py")],
            cwd=str(ROOT),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

        deadline = time.time() + args.timeout
        final_status = None
        final_attempt = None
        final_fencing = None
        while time.time() < deadline:
            db = factory()
            try:
                run_row = db.get(WorkflowRun, run_id)
                act = db.execute(select(ActivityRun).where(ActivityRun.run_id == run_id)).scalar_one()
                final_status = run_row.status
                final_attempt = act.attempt
                final_fencing = act.fencing_token
                if final_status in ("COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"):
                    break
            finally:
                db.close()
            time.sleep(0.5)
        evidence.update(
            {
                "final_status": final_status,
                "final_attempt": final_attempt,
                "final_fencing_token": final_fencing,
                "recovered": final_status == "COMPLETED"
                and (final_attempt or 0) >= 2
                and (final_fencing or 0) > (first_fencing or 0),
            }
        )
    finally:
        kill_hard(worker1)
        if worker2 is not None:
            kill_hard(worker2)
    print(json.dumps(evidence, indent=2))
    return 0 if evidence.get("recovered") else 1


if __name__ == "__main__":
    raise SystemExit(main())

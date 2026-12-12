"""Integration tests against real PostgreSQL (conftest migrates latch_test)."""

from __future__ import annotations

from datetime import timedelta

from sqlalchemy import func, select, update

from latch import engine
from latch.domain import validate_definition
from latch.handlers import builtin_handlers
from latch.models import ActivityRun, OutboxEvent, WorkflowRun
from tests.conftest import drain_worker, make_worker


def define(db, tenant_id, workflow_id="wf", activities=None, timeout=None):
    specs, _ = validate_definition(
        workflow_id,
        activities or [{"id": "a", "type": "echo", "input": {"x": 1}}],
        timeout,
    )
    return engine.create_definition(
        db,
        tenant_id=tenant_id,
        workflow_id=workflow_id,
        name="WF",
        description=None,
        timeout_seconds=timeout,
        specs=specs,
        created_by=None,
    )


def start(db, tenant_id, definition, key=None):
    run, created = engine.start_run(
        db,
        tenant_id=tenant_id,
        definition=definition,
        run_input={},
        idempotency_key=key,
        actor="test",
    )
    db.commit()
    return run, created


def get_run(db, run_id):
    db.expire_all()
    return db.get(WorkflowRun, run_id)


def activities(db, run_id):
    db.expire_all()
    return list(
        db.execute(
            select(ActivityRun).where(ActivityRun.run_id == run_id).order_by(ActivityRun.created_at)
        ).scalars()
    )


async def test_run_completes_end_to_end_with_dependencies(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {"id": "say", "type": "upper", "input": {"text": "hello"}},
                {"id": "wrap", "type": "echo", "depends_on": ["say"]},
            ],
        )
        run, created = start(db, tenant_id, definition)
        assert created
        assert get_run(db, run.id).status == "RUNNING"
    finally:
        db.close()

    await drain_worker(make_worker(tenant_id=tenant_id))

    db = get_session_factory()()
    try:
        done = get_run(db, run.id)
        assert done.status == "COMPLETED"
        assert done.output["say"] == {"text": "HELLO"}
        acts = {a.activity_id: a for a in activities(db, run.id)}
        assert acts["wrap"].status == "COMPLETED"
        assert acts["wrap"].output["echo"]["_dependencies"]["say"] == {"text": "HELLO"}
        outbox_count = db.execute(
            select(func.count()).select_from(OutboxEvent).where(OutboxEvent.aggregate_id == str(run.id))
        ).scalar_one()
        assert outbox_count >= 1
    finally:
        db.close()


async def test_definition_versions_are_immutable_and_pinned(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        v1 = define(db, tenant_id, activities=[{"id": "a", "type": "echo", "input": {"v": 1}}])
        db.commit()
        v2 = define(db, tenant_id, activities=[{"id": "a", "type": "echo", "input": {"v": 2}}])
        db.commit()
        assert (v1.version, v2.version) == (1, 2)
        run_v1, _ = start(db, tenant_id, v1)
        run_v1_id = run_v1.id
        assert get_run(db, run_v1_id).version == 1
        assert activities(db, run_v1_id)[0].input == {"v": 1}
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run_v1_id).output["a"]["echo"] == {"v": 1}
    finally:
        db.close()


async def test_duplicate_idempotent_start_returns_same_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        db.commit()
        run1, created1 = start(db, tenant_id, definition, key="order-42")
        run2, created2 = start(db, tenant_id, definition, key="order-42")
        assert created1 and not created2
        assert run1.id == run2.id
        count = db.execute(select(func.count()).select_from(WorkflowRun)).scalar_one()
        assert count == 1
    finally:
        db.close()


async def test_transient_failure_retries_then_succeeds(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "flaky",
                    "type": "flaky",
                    "input": {"fail_times": 2},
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
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    worker = make_worker(tenant_id=tenant_id)
    await drain_worker(worker)
    db = get_session_factory()()
    try:
        # Retry is scheduled in the future row-time; claim requires due time.
        # With 0 delay it is immediately claimable, drain again to be safe.
        assert get_run(db, run.id).status in ("COMPLETED", "WAITING", "RUNNING")
        act = activities(db, run.id)[0]
        if act.status == "RETRYING":
            db.execute(
                update(ActivityRun).where(ActivityRun.id == act.id).values(next_attempt_at=engine.db_now(db))
            )
            db.commit()
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        act = activities(db, run.id)[0]
        assert act.attempt == 3 and act.status == "COMPLETED"
    finally:
        db.close()


async def test_permanent_failure_is_not_retried(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db, tenant_id, activities=[{"id": "bad", "type": "upper", "input": {"text": 123}}]
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "FAILED"
        act = activities(db, run.id)[0]
        assert act.status == "FAILED" and act.attempt == 1
    finally:
        db.close()


async def test_retry_exhaustion_goes_to_dead_letter(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "flaky",
                    "type": "flaky",
                    "input": {"fail_times": 99},
                    "max_attempts": 2,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                }
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    worker = make_worker(tenant_id=tenant_id)
    for _ in range(4):
        await drain_worker(worker)
        db = get_session_factory()()
        try:
            act = activities(db, run.id)[0]
            if act.status == "RETRYING":
                db.execute(
                    update(ActivityRun)
                    .where(ActivityRun.id == act.id)
                    .values(next_attempt_at=engine.db_now(db))
                )
                db.commit()
            else:
                break
        finally:
            db.close()
    db = get_session_factory()()
    try:
        act = activities(db, run.id)[0]
        assert act.status == "DEAD_LETTER" and act.attempt == 2
        assert get_run(db, run.id).status == "FAILED"
    finally:
        db.close()


async def test_activity_timeout_is_recorded(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "slow",
                    "type": "sleep",
                    "input": {"seconds": 30},
                    "timeout_seconds": 1,
                    "max_attempts": 1,
                }
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = activities(db, run.id)[0]
        assert act.status == "TIMED_OUT" and act.error_code == "TIMEOUT"
        assert get_run(db, run.id).status == "FAILED"
    finally:
        db.close()


async def test_lease_expiry_and_fencing_reject_stale_worker(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        claimed = engine.claim_activity(db, worker_id="worker-stale", tenant_id=tenant_id, lease_seconds=30)
        db.commit()
        assert claimed is not None
        stale_token = claimed.fencing_token
        # Simulate the stale worker's lease lapsing, then reconcile.
        db.execute(
            update(ActivityRun)
            .where(ActivityRun.id == claimed.activity_pk)
            .values(lease_expires_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["leases_expired"] == 1
        act = activities(db, run.id)[0]
        assert act.status == "RETRYING"
        db.execute(
            update(ActivityRun).where(ActivityRun.id == act.id).values(next_attempt_at=engine.db_now(db))
        )
        db.commit()
        reclaimed = engine.claim_activity(db, worker_id="worker-new", tenant_id=tenant_id, lease_seconds=30)
        db.commit()
        assert reclaimed is not None and reclaimed.fencing_token > stale_token
        # Stale worker cannot complete anymore.
        result = engine.complete_activity(db, claimed.activity_pk, "worker-stale", stale_token, {"x": 1})
        db.commit()
        assert result == "lease_lost"
        # New worker can.
        result = engine.complete_activity(
            db, reclaimed.activity_pk, "worker-new", reclaimed.fencing_token, {"x": 1}
        )
        db.commit()
        assert result == "completed"
        assert get_run(db, run.id).status == "COMPLETED"
    finally:
        db.close()


async def test_concurrent_claims_never_double_claim(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, activities=[{"id": f"a{i}", "type": "echo"} for i in range(20)])
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()

    import asyncio

    async def claimer(idx):
        worker = make_worker(tenant_id=tenant_id)
        worker.worker_id = f"claimer-{idx}"
        task = await worker.claim_one()
        return (worker, task) if task is not None else None

    results = await asyncio.gather(*(claimer(i) for i in range(10)))
    pairs = [p for p in results if p is not None]
    all_claimed = [task.activity_pk for _w, task in pairs]
    assert len(all_claimed) == len(set(all_claimed)), "duplicate claim detected"
    assert all_claimed, "expected at least one claim"
    # Execute the concurrently-claimed tasks with their claiming workers,
    # then drain whatever remains.
    for worker, task in pairs:
        await worker._execute(task)
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
    finally:
        db.close()


async def test_cancel_pending_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        run = engine.cancel_run(db, get_run(db, run.id), actor="test")
        db.commit()
        assert run.status == "CANCELLED"
        assert activities(db, run.id)[0].status == "CANCELLED"
    finally:
        db.close()


async def test_manual_retry_of_failed_run(tenant_a):
    tenant_id = tenant_a[0]
    registry = builtin_handlers()
    calls = {"n": 0}

    async def fail_first(input_, ctx):
        calls["n"] += 1
        if calls["n"] == 1:
            from latch.domain import PermanentError

            raise PermanentError("boom first time")
        return {"ok": True}

    registry.register("fail_once", fail_first)
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, activities=[{"id": "a", "type": "fail_once"}])
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(registry=registry, tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "FAILED"
        retried = engine.retry_run(db, get_run(db, run.id), actor="test")
        db.commit()
        assert retried.status in ("RUNNING", "WAITING")
    finally:
        db.close()
    await drain_worker(make_worker(registry=registry, tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
    finally:
        db.close()


async def test_run_deadline_times_out_via_reconciler(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, timeout=3600)
        run, _ = start(db, tenant_id, definition)
        db.execute(
            update(WorkflowRun)
            .where(WorkflowRun.id == run.id)
            .values(deadline_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["runs_timed_out"] == 1
        assert get_run(db, run.id).status == "TIMED_OUT"
    finally:
        db.close()


async def test_unknown_handler_is_permanent_failure(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, activities=[{"id": "a", "type": "no-such-handler"}])
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = activities(db, run.id)[0]
        assert act.status == "FAILED" and act.error_code == "UNKNOWN_HANDLER"
    finally:
        db.close()


async def test_outbox_publishes_pending_rows(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        published = engine.publish_outbox(db)
        db.commit()
        assert published >= 1
        pending = db.execute(
            select(func.count()).select_from(OutboxEvent).where(OutboxEvent.status == "PENDING")
        ).scalar_one()
        assert pending == 0
    finally:
        db.close()


async def test_signal_parks_then_resumes_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {"id": "approve", "type": "wait_signal", "input": {"signal": "approval"}},
                {"id": "after", "type": "echo", "depends_on": ["approve"]},
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "WAITING_SIGNAL"
        assert get_run(db, run.id).status == "WAITING"
        got = engine.signal_activity(
            db,
            get_run(db, run.id),
            signal_name="approval",
            payload={"by": "mohamed"},
            actor="test",
        )
        db.commit()
        assert got is not None and got.status == "READY"
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        acts = {a.activity_id: a for a in activities(db, run.id)}
        assert acts["approve"].output["signal"] == {"by": "mohamed"}
    finally:
        db.close()


async def test_due_schedule_fires_once(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory
    from latch.models import Schedule

    db = get_session_factory()()
    try:
        define(db, tenant_id)
        db.commit()
        schedule = Schedule(
            tenant_id=tenant_id,
            workflow_id="wf",
            version=None,
            cron_expression="* * * * *",
            input={},
            enabled=True,
            next_run_at=engine.db_now(db) - timedelta(seconds=30),
        )
        db.add(schedule)
        db.commit()
        fired = engine.process_schedules(db)
        db.commit()
        assert fired == 1
    finally:
        db.close()
    db = get_session_factory()()
    try:
        db.expire_all()
        schedule = db.execute(select(Schedule)).scalar_one()
        assert schedule.last_run_id is not None
        assert schedule.next_run_at is not None and schedule.next_run_at > engine.db_now(db)
        # Not due again immediately.
        assert engine.process_schedules(db) == 0
        db.commit()
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        db.expire_all()
        schedule = db.execute(select(Schedule)).scalar_one()
        assert get_run(db, schedule.last_run_id).status == "COMPLETED"
    finally:
        db.close()


async def test_retention_purge_deletes_old_terminal_runs(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        old_run, _ = start(db, tenant_id, definition)
        new_run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        db.execute(
            update(WorkflowRun)
            .where(WorkflowRun.id == old_run.id)
            .values(finished_at=engine.db_now(db) - timedelta(days=40))
        )
        db.commit()
        deleted = engine.purge_retention(db, retention_days=30, tenant_id=tenant_id)
        db.commit()
        assert deleted == 1
        assert get_run(db, old_run.id) is None
        assert get_run(db, new_run.id) is not None
    finally:
        db.close()


def _start_receiver(status_by_path):
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    received = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802 - http.server API
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length)
            received.append((self.path, dict(self.headers), body))
            code = status_by_path.get(self.path, 200)
            self.send_response(code)
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, *args):  # noqa: D102
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, received


def test_webhook_delivery_success_failure_and_exhaustion(tenant_a):
    import hashlib
    import hmac
    import json

    from latch.db import get_session_factory

    tenant_id = tenant_a[0]
    server, received = _start_receiver({"/ok": 200, "/fail": 500})
    port = server.server_address[1]
    secret = "test-secret"
    try:
        db = get_session_factory()()
        try:
            row_ok = engine.add_outbox(
                db,
                tenant_id=tenant_id,
                aggregate_type="workflow_run",
                aggregate_id="run-ok",
                event_type="run.completed",
                payload={"x": 1},
            )
            row_fail = engine.add_outbox(
                db,
                tenant_id=tenant_id,
                aggregate_type="workflow_run",
                aggregate_id="run-fail",
                event_type="run.completed",
                payload={"x": 2},
            )
            db.flush()
            ok_id = row_ok.id
            _ = row_fail.id
            engine.publish_outbox(
                db,
                webhook_url=f"http://127.0.0.1:{port}/ok",
                webhook_secret=secret,
                webhook_allow_private=True,
            )
            db.commit()
            # rows published by the /ok pass only affects rows delivered there;
            # both rows went to /ok in this pass, so deliver fail separately below.
            db.expire_all()
            got = db.get(OutboxEvent, ok_id)
            assert got.status == "PUBLISHED" and got.attempts == 1
            _path, headers, body = received[0]
            expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
            assert headers.get("X-Latch-Signature") == expected
            assert json.loads(body)["payload"] == {"x": 1}

            # Failing endpoint: retries with backoff, then FAILED at max attempts.
            row2 = engine.add_outbox(
                db,
                tenant_id=tenant_id,
                aggregate_type="workflow_run",
                aggregate_id="run-fail2",
                event_type="run.failed",
                payload={"y": 3},
            )
            db.commit()
            fail2_id = row2.id
            engine.publish_outbox(
                db,
                webhook_url=f"http://127.0.0.1:{port}/fail",
                webhook_max_attempts=2,
                webhook_allow_private=True,
            )
            db.commit()
            db.expire_all()
            got2 = db.get(OutboxEvent, fail2_id)
            assert got2.status == "PENDING" and got2.attempts == 1 and got2.next_attempt_at is not None
            db.execute(
                update(OutboxEvent)
                .where(OutboxEvent.id == fail2_id)
                .values(next_attempt_at=engine.db_now(db))
            )
            db.commit()
            engine.publish_outbox(
                db,
                webhook_url=f"http://127.0.0.1:{port}/fail",
                webhook_max_attempts=2,
                webhook_allow_private=True,
            )
            db.commit()
            db.expire_all()
            got2 = db.get(OutboxEvent, fail2_id)
            assert got2.status == "FAILED" and got2.attempts == 2 and got2.last_error
        finally:
            db.close()
    finally:
        server.shutdown()


async def _parked_run(db, tenant_id, on_timeout):
    definition = define(
        db,
        tenant_id,
        activities=[
            {
                "id": "approve",
                "type": "wait_signal",
                "input": {
                    "signal": "approval",
                    "signal_timeout_seconds": 3600,
                    "on_signal_timeout": on_timeout,
                },
            },
            {"id": "after", "type": "echo", "depends_on": ["approve"]},
        ],
    )
    run, _ = start(db, tenant_id, definition)
    return run


async def test_signal_timeout_continue_resumes(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        run = await _parked_run(db, tenant_id, "continue")
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "WAITING_SIGNAL" and act.signal_deadline_at is not None
        db.execute(
            update(ActivityRun)
            .where(ActivityRun.id == act.id)
            .values(signal_deadline_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["signals_timed_out"] == 1
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "READY"
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.output["signal"]["timeout"] is True
    finally:
        db.close()


async def test_signal_timeout_fail_fails_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        run = await _parked_run(db, tenant_id, "fail")
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        db.execute(
            update(ActivityRun)
            .where(ActivityRun.id == act.id)
            .values(signal_deadline_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["signals_timed_out"] == 1
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "FAILED" and act.error_code == "SIGNAL_TIMEOUT"
        assert get_run(db, run.id).status == "FAILED"
    finally:
        db.close()


async def test_worker_impersonation_rejected(tenant_a):
    """A different worker (or wrong fencing token) cannot complete/fail a
    task claimed by someone else — forged worker_id writes are lease_lost."""
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        claimed = engine.claim_activity(db, worker_id="worker-legit", tenant_id=tenant_id, lease_seconds=60)
        db.commit()
        assert claimed is not None

        forged = engine.complete_activity(
            db, claimed.activity_pk, "worker-attacker", claimed.fencing_token, {"x": 1}
        )
        db.commit()
        assert forged == "lease_lost"

        wrong_token = engine.complete_activity(
            db, claimed.activity_pk, "worker-legit", claimed.fencing_token + 99, {"x": 1}
        )
        db.commit()
        assert wrong_token == "lease_lost"

        forged_fail = engine.fail_activity(
            db,
            claimed.activity_pk,
            "worker-attacker",
            claimed.fencing_token,
            error="sabotage",
            error_code="X",
            classification="permanent",
        )
        db.commit()
        assert forged_fail == "lease_lost"

        act = activities(db, run.id)[0]
        assert act.status == "RUNNING" and act.worker_id == "worker-legit"

        legit = engine.complete_activity(
            db, claimed.activity_pk, "worker-legit", claimed.fencing_token, {"x": 1}
        )
        db.commit()
        assert legit == "completed"
    finally:
        db.close()


async def test_claim_rolls_back_cleanly(tenant_a):
    """An uncommitted claim transaction leaves the task READY and the
    fencing token unchanged (no phantom attempts after rollback)."""
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        run_id = run.id
        claimed = engine.claim_activity(db, worker_id="worker-x", tenant_id=tenant_id, lease_seconds=60)
        assert claimed is not None
        db.rollback()  # never committed
    finally:
        db.close()
    db = get_session_factory()()
    try:
        act = activities(db, run_id)[0]
        assert act.status == "READY"
        assert act.attempt == 0
        assert act.fencing_token == 0
        assert act.worker_id is None
    finally:
        db.close()


async def test_effect_once_after_crash_between_effect_and_completion(tenant_a):
    """Worker performs the external effect, then 'crashes' (transient error)
    before completion is recorded. On redelivery the handler's idempotency
    key returns the original effect — exactly one charge exists."""
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory
    from latch.domain import TransientError
    from latch.handlers import builtin_handlers

    ledger: dict[str, dict] = {}
    registry = builtin_handlers()

    async def charge(input_data, ctx):
        key = f"{ctx.run_id}:{ctx.activity_id}"
        if key not in ledger:
            ledger[key] = {"charge_id": f"ch_{len(ledger) + 1}", "amount": input_data.get("amount_cents")}
        if ctx.attempt == 1:
            raise TransientError("crash after effect, before recording completion")
        return ledger[key]

    registry.register("pay", charge)
    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "pay",
                    "type": "pay",
                    "input": {"amount_cents": 500},
                    "max_attempts": 3,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                },
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    worker = make_worker(registry=registry, tenant_id=tenant_id)
    for _ in range(3):
        await drain_worker(worker)
        db = get_session_factory()()
        try:
            act = activities(db, run.id)[0]
            if act.status == "RETRYING":
                db.execute(
                    update(ActivityRun)
                    .where(ActivityRun.id == act.id)
                    .values(next_attempt_at=engine.db_now(db))
                )
                db.commit()
        finally:
            db.close()
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        assert len(ledger) == 1  # exactly one external effect happened
        act = activities(db, run.id)[0]
        assert act.output["charge_id"] == next(iter(ledger.values()))["charge_id"]
        assert act.attempt == 2
    finally:
        db.close()

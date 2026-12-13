"""Asynchronous worker runtime.

Claims activities atomically from PostgreSQL, executes registered handlers
with bounded concurrency, heartbeats leases, and cooperatively aborts tasks
when the lease is lost or cancellation is requested. A reconciler loop
expires stale leases and publishes outbox events.
"""

from __future__ import annotations

import asyncio
import importlib
import os
import signal
import socket
import sys
import uuid
from contextlib import suppress
from typing import Any

from latch import engine
from latch.config import Settings, get_settings
from latch.db import get_session_factory
from latch.domain import PermanentError, TransientError
from latch.handlers import ActivityContext, HandlerRegistry, builtin_handlers
from latch.observability import configure_logging, configure_tracing, get_logger, get_tracer, log_event

logger = get_logger("worker")


class Worker:
    def __init__(
        self,
        registry: HandlerRegistry,
        settings: Settings | None = None,
        worker_id: str | None = None,
    ) -> None:
        self.registry = registry
        self.settings = settings or get_settings()
        self.worker_id = worker_id or f"worker-{uuid.uuid4().hex[:12]}"
        self.tenant_id = uuid.UUID(self.settings.worker_tenant_id) if self.settings.worker_tenant_id else None
        self._stopping = asyncio.Event()
        self._semaphore = asyncio.Semaphore(max(1, self.settings.worker_concurrency))
        self._tasks: set[asyncio.Task] = set()

    # -- DB helpers (sync SQLAlchemy executed in a thread) ------------------
    async def _run_db(self, fn, *args, **kwargs):
        def call():
            session = get_session_factory()()
            try:
                result = fn(session, *args, **kwargs)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise
            finally:
                session.close()

        return await asyncio.to_thread(call)

    async def register(self) -> None:
        tenant = self.tenant_id

        def _reg(session):
            return engine.register_worker(
                session,
                worker_id=self.worker_id,
                tenant_id=tenant,
                host=socket.gethostname(),
                pid=os.getpid(),
                concurrency=self.settings.worker_concurrency,
                metadata={"handlers": self.registry.types()},
            )

        await self._run_db(_reg)
        log_event(logger, 20, "worker.registered", worker_id=self.worker_id, handlers=self.registry.types())

    async def _heartbeat_worker(self) -> None:
        while not self._stopping.is_set():
            try:
                await self._run_db(engine.worker_heartbeat, self.worker_id)
            except Exception as exc:  # DB briefly unavailable: keep trying
                log_event(logger, 30, "worker.heartbeat_failed", error=str(exc))
            with suppress(TimeoutError):
                await asyncio.wait_for(self._stopping.wait(), timeout=self.settings.heartbeat_seconds)

    async def _reconcile_loop(self) -> None:
        while not self._stopping.is_set():
            try:

                def _rec(session):
                    result = engine.reconcile(session, retention_days=self.settings.retention_days)
                    published = engine.publish_outbox(
                        session,
                        webhook_url=self.settings.webhook_url,
                        webhook_secret=self.settings.webhook_secret,
                        webhook_max_attempts=self.settings.webhook_max_attempts,
                        timeout_seconds=self.settings.webhook_timeout_seconds,
                        smtp_host=self.settings.smtp_host,
                        smtp_port=self.settings.smtp_port,
                        smtp_username=self.settings.smtp_username,
                        smtp_password=self.settings.smtp_password,
                        smtp_from=self.settings.smtp_from,
                        smtp_use_tls=self.settings.smtp_use_tls,
                        webhook_allow_private=(
                            self.settings.webhook_allow_private and self.settings.environment != "production"
                        ),
                        webhook_allow_hosts=self.settings.webhook_allow_hosts,
                    )
                    return {**result, "outbox_published": published}

                counts = await self._run_db(_rec)
                if counts.get("leases_expired") or counts.get("runs_timed_out"):
                    log_event(logger, 20, "worker.reconciled", **counts)
            except Exception as exc:
                log_event(logger, 30, "worker.reconcile_failed", error=str(exc))
            with suppress(TimeoutError):
                await asyncio.wait_for(self._stopping.wait(), timeout=self.settings.reconcile_seconds)

    async def _execute(self, task: engine.ClaimedTask) -> None:
        handler = self.registry.get(task.activity_type)
        ctx = ActivityContext(
            tenant_id=task.tenant_id,
            run_id=task.run_id,
            activity_id=task.activity_id,
            activity_type=task.activity_type,
            attempt=task.attempt,
            fencing_token=task.fencing_token,
            worker_id=self.worker_id,
        )
        lease_lost = asyncio.Event()
        cancel_requested = asyncio.Event()

        async def heartbeat_loop() -> None:
            while True:
                await asyncio.sleep(max(1.0, self.settings.heartbeat_seconds))
                try:
                    status = await self._run_db(
                        engine.heartbeat_activity,
                        task.activity_pk,
                        self.worker_id,
                        task.fencing_token,
                        self.settings.lease_seconds,
                    )
                except Exception:
                    continue
                if status == "lease_lost":
                    lease_lost.set()
                    return
                if status == "cancel_requested":
                    cancel_requested.set()
                    return

        hb = asyncio.create_task(heartbeat_loop())
        try:
            if handler is None:
                await self._fail(
                    task,
                    f"no handler registered for activity type {task.activity_type}",
                    "UNKNOWN_HANDLER",
                    "permanent",
                )
                return
            if task.activity_type == "wait_signal" and "_signal" not in task.input:
                result = await self._run_db(
                    engine.park_activity,
                    task.activity_pk,
                    self.worker_id,
                    task.fencing_token,
                    task.input.get("signal"),
                )
                log_event(
                    logger,
                    20,
                    "activity.parked",
                    activity_id=task.activity_id,
                    run_id=str(task.run_id),
                    result=result,
                )
                return
            try:
                tracer = get_tracer()
                if tracer is not None:
                    with tracer.start_as_current_span("activity.execute") as span:
                        span.set_attribute("latch.activity_id", task.activity_id)
                        span.set_attribute("latch.activity_type", task.activity_type)
                        span.set_attribute("latch.run_id", str(task.run_id))
                        span.set_attribute("latch.attempt", task.attempt)
                        output = await asyncio.wait_for(
                            handler(task.input, ctx), timeout=task.timeout_seconds
                        )
                else:
                    output = await asyncio.wait_for(handler(task.input, ctx), timeout=task.timeout_seconds)
            except asyncio.CancelledError:
                if cancel_requested.is_set():
                    await self._fail(task, "cancelled by request", "CANCELLED", "cancelled")
                elif lease_lost.is_set():
                    pass  # fencing will reject any write; nothing to record
                else:
                    await self._fail(task, "worker shutting down", "CANCELLED", "cancelled")
                return
            except TimeoutError:
                await self._fail(
                    task, f"activity timed out after {task.timeout_seconds}s", "TIMEOUT", "timeout"
                )
                return
            except PermanentError as exc:
                await self._fail(task, str(exc), "PERMANENT_FAILURE", "permanent")
                return
            except TransientError as exc:
                await self._fail(task, str(exc), "TRANSIENT_FAILURE", "transient")
                return
            except Exception as exc:  # unknown handler bugs are treated as transient
                await self._fail(task, f"{type(exc).__name__}: {exc}", "HANDLER_ERROR", "transient")
                return
            if cancel_requested.is_set():
                await self._fail(task, "cancelled by request", "CANCELLED", "cancelled")
                return
            if lease_lost.is_set():
                return
            result = await self._run_db(
                engine.complete_activity,
                task.activity_pk,
                self.worker_id,
                task.fencing_token,
                output if isinstance(output, dict) else {"result": output},
            )
            log_event(
                logger,
                20,
                "activity.completed",
                activity_id=task.activity_id,
                run_id=str(task.run_id),
                attempt=task.attempt,
                result=result,
            )
        finally:
            hb.cancel()
            with suppress(asyncio.CancelledError):
                await hb

    async def _fail(self, task: engine.ClaimedTask, error: str, code: str, classification: str) -> None:
        try:
            result = await self._run_db(
                engine.fail_activity,
                task.activity_pk,
                self.worker_id,
                task.fencing_token,
                error=error,
                error_code=code,
                classification=classification,
            )
        except Exception as exc:
            log_event(logger, 40, "activity.fail_record_failed", error=str(exc))
            return
        log_event(
            logger,
            30,
            "activity.failed",
            activity_id=task.activity_id,
            run_id=str(task.run_id),
            attempt=task.attempt,
            error_code=code,
            result=result,
        )

    async def claim_one(self) -> engine.ClaimedTask | None:
        return await self._run_db(
            engine.claim_activity,
            worker_id=self.worker_id,
            tenant_id=self.tenant_id,
            lease_seconds=self.settings.lease_seconds,
            per_tenant_concurrency=self.settings.per_tenant_concurrency,
        )

    async def run_forever(self) -> None:
        await self.register()
        background = [
            asyncio.create_task(self._heartbeat_worker()),
            asyncio.create_task(self._reconcile_loop()),
        ]
        log_event(logger, 20, "worker.started", worker_id=self.worker_id)
        try:
            while not self._stopping.is_set():
                if self._semaphore.locked():
                    await asyncio.sleep(self.settings.claim_poll_seconds)
                    continue
                try:
                    claimed = await self.claim_one()
                except Exception as exc:
                    log_event(logger, 30, "worker.claim_failed", error=str(exc))
                    await asyncio.sleep(max(1.0, self.settings.claim_poll_seconds))
                    continue
                if claimed is None:
                    await asyncio.sleep(self.settings.claim_poll_seconds)
                    continue
                await self._semaphore.acquire()

                async def _run_and_release(t=claimed):
                    try:
                        await self._execute(t)
                    finally:
                        self._semaphore.release()

                task = asyncio.create_task(_run_and_release())
                self._tasks.add(task)
                task.add_done_callback(self._tasks.discard)
        finally:
            self._stopping.set()
            for bg in background:
                bg.cancel()
            # Graceful drain: give in-flight handlers a bounded grace period.
            if self._tasks:
                try:
                    await asyncio.wait_for(
                        asyncio.gather(*list(self._tasks), return_exceptions=True), timeout=10
                    )
                except TimeoutError:
                    for t in list(self._tasks):
                        t.cancel()
                    await asyncio.gather(*list(self._tasks), return_exceptions=True)
            with suppress(Exception):
                await self._run_db(engine.worker_offline, self.worker_id)
            log_event(logger, 20, "worker.stopped", worker_id=self.worker_id)

    def stop(self) -> None:
        self._stopping.set()


def load_extra_handlers(spec: str, registry: HandlerRegistry) -> None:
    """Load handlers from ``module:dict_name`` functions (env LATCH_HANDLERS
    as ``module:attr`` where attr maps activity type -> callable)."""
    module_name, attr = spec.split(":", 1)
    module = importlib.import_module(module_name)
    mapping: dict[str, Any] = getattr(module, attr)
    for activity_type, fn in mapping.items():
        registry.register(activity_type, fn)


def build_default_worker(settings: Settings | None = None) -> Worker:
    registry = builtin_handlers()
    extra = os.environ.get("LATCH_HANDLERS")
    if extra:
        for part in extra.split(","):
            part = part.strip()
            if part:
                load_extra_handlers(part, registry)
    return Worker(registry, settings=settings)


async def _amain() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    configure_tracing("latch-worker")
    worker = build_default_worker(settings)
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        # Windows event loop lacks add_signal_handler (KeyboardInterrupt is used there).
        with suppress(NotImplementedError):
            loop.add_signal_handler(sig, worker.stop)
    if os.name == "nt":
        # On Windows, Ctrl+C raises KeyboardInterrupt; handled in main().
        pass
    await worker.run_forever()


def main() -> None:
    try:
        asyncio.run(_amain())
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()

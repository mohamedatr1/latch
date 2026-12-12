"""Activity handler registry and built-in handlers.

Handlers are trusted worker code registered by the deploying team. Workflow
definitions only *name* an activity type; they can never supply code.
"""

from __future__ import annotations

import asyncio
import uuid
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

from latch.domain import PermanentError, TransientError

__all__ = [
    "ActivityContext",
    "Handler",
    "HandlerRegistry",
    "PermanentError",
    "TransientError",
    "builtin_handlers",
]

Handler = Callable[[dict[str, Any], "ActivityContext"], Awaitable[dict[str, Any]]]


@dataclass
class ActivityContext:
    tenant_id: uuid.UUID
    run_id: uuid.UUID
    activity_id: str
    activity_type: str
    attempt: int
    fencing_token: int
    worker_id: str


class HandlerRegistry:
    def __init__(self) -> None:
        self._handlers: dict[str, Handler] = {}

    def register(self, activity_type: str, handler: Handler) -> Handler:
        self._handlers[activity_type] = handler
        return handler

    def decorator(self, activity_type: str):
        def wrap(fn: Handler) -> Handler:
            self.register(activity_type, fn)
            return fn

        return wrap

    def get(self, activity_type: str) -> Handler | None:
        return self._handlers.get(activity_type)

    def types(self) -> list[str]:
        return sorted(self._handlers)


async def _echo(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    return {"echo": input}


async def _noop(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    return {"ok": True}


async def _sleep(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    seconds = float(input.get("seconds", 0))
    if seconds < 0 or seconds > 3600:
        raise PermanentError("sleep.seconds must be within 0..3600")
    await asyncio.sleep(seconds)
    return {"slept_seconds": seconds}


async def _flaky(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    """Fail transiently on attempts <= fail_times, then succeed.

    Deterministic and resumable: the decision uses only ctx.attempt, so a
    crashed/restarted worker behaves identically on retry.
    """
    fail_times = int(input.get("fail_times", 1))
    if ctx.attempt <= fail_times:
        raise TransientError(f"flaky failure on attempt {ctx.attempt}")
    return {"ok": True, "attempts": ctx.attempt}


async def _wait_signal(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    """Completes after a signal has been delivered (worker parks the
    activity in WAITING_SIGNAL until then; see engine.park_activity)."""
    return {"signal": input.get("_signal"), "waited": True}


async def _upper(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    text = input.get("text")
    if not isinstance(text, str):
        raise PermanentError("upper.text must be a string")
    return {"text": text.upper()}


def builtin_handlers() -> HandlerRegistry:
    registry = HandlerRegistry()
    registry.register("echo", _echo)
    registry.register("noop", _noop)
    registry.register("sleep", _sleep)
    registry.register("flaky", _flaky)
    registry.register("upper", _upper)
    registry.register("wait_signal", _wait_signal)
    return registry

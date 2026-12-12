"""Sample worker: built-in handlers plus a custom ``greet`` handler.

Run:  python examples/sample_worker.py
Env:  DATABASE_URL, LATCH_TENANT_ID (optional), LATCH_WORKER_CONCURRENCY.
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from latch.handlers import ActivityContext  # noqa: E402
from latch.worker import build_default_worker  # noqa: E402


async def greet(input_data, ctx: ActivityContext):
    name = input_data.get("name", "world")
    return {"greeting": f"hello, {name}"}


def main() -> None:
    worker = build_default_worker()
    worker.registry.register("greet", greet)
    asyncio.run(worker.run_forever())


if __name__ == "__main__":
    main()

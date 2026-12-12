"""Live contract test: the Python SDK against a real uvicorn subprocess.

Spawns the actual API server (separate process, real HTTP) on a free port
against the migrated test database and exercises the SDK end-to-end,
including retry behavior against a mock transport.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
import urllib.request

import httpx
import pytest

from latch_sdk import LatchClient, LatchError
from tests.conftest import TEST_URL, drain_worker, make_worker


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture()
def live_api():
    port = _free_port()
    env = {**os.environ, "DATABASE_URL": TEST_URL, "LATCH_RATE_LIMIT_BACKEND": "memory"}
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "latch.main:app", "--host", "127.0.0.1", "--port", str(port)],
        cwd=os.getcwd(),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.time() + 120
        while time.time() < deadline:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health/ready", timeout=2) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.5)
        else:
            raise RuntimeError("live API did not become ready")
        yield f"http://127.0.0.1:{port}"
    finally:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            # venv trampolines can leave the real uvicorn child behind; sweep the port.
            out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True).stdout
            for line in out.splitlines():
                if f":{port}" in line and "LISTENING" in line:
                    pid = line.split()[-1]
                    subprocess.run(
                        ["taskkill", "/F", "/T", "/PID", pid],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
        else:
            proc.terminate()


@pytest.mark.asyncio
async def test_python_sdk_against_live_api(live_api):
    client = LatchClient(live_api)
    client.bootstrap("SDK Co", "sdk-co", "admin@sdk.test", "sdk-password-1")
    login = client.login("sdk-co", "admin@sdk.test", "sdk-password-1")
    client.set_token(login["access_token"])

    definition = client.create_definition(
        "sdk-wf",
        "SDK WF",
        [
            {"id": "a", "type": "upper", "input": {"text": "sdk"}},
        ],
    )
    assert definition["version"] == 1

    run = client.start_run("sdk-wf", idempotency_key="sdk-1")
    assert run["status"] in ("PENDING", "RUNNING", "WAITING")
    await drain_worker(make_worker())
    finished = client.wait_for_run(run["id"], timeout_seconds=60)
    assert finished["status"] == "COMPLETED"
    assert finished["output"]["a"] == {"text": "SDK"}

    # Idempotent replay returns the same run.
    again = client.start_run("sdk-wf", idempotency_key="sdk-1")
    assert again["id"] == run["id"]

    schedule = client.create_schedule("sdk-wf", "0 9 * * 1", input={"x": 1})
    assert schedule["enabled"] is True
    assert client.set_schedule_enabled(schedule["id"], False)["enabled"] is False
    client.delete_schedule(schedule["id"])
    assert client.list_schedules() == []

    usage = client.usage()
    assert usage["tenant"]["slug"] == "sdk-co"
    assert "quotas" in usage

    with pytest.raises(LatchError) as excinfo:
        client.get_run("00000000-0000-0000-0000-000000000000")
    assert excinfo.value.status == 404
    assert excinfo.value.code == "NOT_FOUND"
    client.close()


def test_python_sdk_retries_transient_5xx():
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        if calls["n"] < 3:
            return httpx.Response(503, json={"error": {"code": "UNAVAILABLE", "message": "try later"}})
        return httpx.Response(200, json={"status": "ok"})

    client = LatchClient(
        "http://testserver",
        max_retries=2,
        retry_backoff_seconds=0.01,
        transport=httpx.MockTransport(handler),
    )
    assert client.health() == {"status": "ok"}
    assert calls["n"] == 3


def test_python_sdk_never_retries_4xx():
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        return httpx.Response(404, json={"error": {"code": "NOT_FOUND", "message": "nope"}})

    client = LatchClient(
        "http://testserver",
        max_retries=3,
        retry_backoff_seconds=0.01,
        transport=httpx.MockTransport(handler),
    )
    with pytest.raises(LatchError) as excinfo:
        client.get_run("00000000-0000-0000-0000-000000000000")
    assert excinfo.value.status == 404
    assert calls["n"] == 1

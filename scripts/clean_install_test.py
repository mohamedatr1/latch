"""Clean-install verification: fresh venv + fresh database + live workflow.

Steps (all via subprocesses from a brand-new virtualenv installed from the
local pyproject, NOT the developer venv):
  1. create .local/clean-install/venv with the current interpreter
  2. pip install <repo> into it (wheel build from pyproject)
  3. create a scratch database and run `alembic upgrade head` with it
  4. start `latch-server` + `latch-worker` from the clean venv
  5. bootstrap via HTTP, publish a definition, start a run, wait for COMPLETED
  6. tear everything down (processes killed, scratch DB dropped unless kept)

Usage: python scripts/clean_install_test.py [--keep]
Exit 0 = clean install works end-to-end.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PG_DSN = "host=127.0.0.1 port=5433 user=latch"
DB_NAME = "latch_clean_test"
PORT = 8021


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, text=True, capture_output=True, **kw)


def kill_tree(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        proc.kill()


def wait_http(url: str, timeout: float = 90) -> None:
    deadline = time.time() + timeout
    last: Exception | None = None
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=3) as resp:
                if resp.status == 200:
                    return
        except Exception as exc:  # noqa: BLE001
            last = exc
        time.sleep(0.75)
    raise RuntimeError(f"timed out waiting for {url}: {last}")


def http_json(method: str, url: str, body: dict | None = None, token: str | None = None) -> dict:
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, method=method)
    if data:
        req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode() or "{}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--keep", action="store_true", help="keep venv and database afterwards")
    args = parser.parse_args()

    import psycopg

    work = ROOT / ".local" / "clean-install"
    venv_python = work / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    evidence: dict = {}
    procs: list[subprocess.Popen] = []
    try:
        if not venv_python.exists():
            r = run([sys.executable, "-m", "venv", str(work / "venv")])
            assert r.returncode == 0, r.stderr[-2000:]
        r = run([str(venv_python), "-m", "pip", "install", "-q", str(ROOT)])
        assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]
        evidence["pip_install"] = "ok"

        with psycopg.connect(f"{PG_DSN} dbname=latch", autocommit=True) as conn:
            conn.execute(
                "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                f"WHERE datname='{DB_NAME}' AND pid <> pg_backend_pid()"
            )
            conn.execute(f'DROP DATABASE IF EXISTS "{DB_NAME}"')
            conn.execute(f'CREATE DATABASE "{DB_NAME}"')
        db_url = f"postgresql+psycopg://latch@127.0.0.1:5433/{DB_NAME}"
        env = {**os.environ, "DATABASE_URL": db_url, "LATCH_PORT": str(PORT)}

        alembic_exe = venv_python.parent / ("alembic.exe" if os.name == "nt" else "alembic")
        r = run([str(alembic_exe), "upgrade", "head"], cwd=str(ROOT), env=env)
        assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]
        evidence["migrations"] = "ok"

        server_exe = venv_python.parent / ("latch-server.exe" if os.name == "nt" else "latch-server")
        worker_exe = venv_python.parent / ("latch-worker.exe" if os.name == "nt" else "latch-worker")
        procs.append(
            subprocess.Popen(
                [str(server_exe)],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        wait_http(f"http://127.0.0.1:{PORT}/health/ready")
        procs.append(
            subprocess.Popen(
                [str(worker_exe)],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        evidence["services_started"] = "ok"

        base = f"http://127.0.0.1:{PORT}"
        boot = http_json(
            "POST",
            f"{base}/api/v1/auth/bootstrap",
            {
                "tenant_name": "Clean Co",
                "tenant_slug": "clean-co",
                "admin_email": "admin@clean.test",
                "password": "clean-password-1",
            },
        )
        token = boot["access_token"]
        http_json(
            "POST",
            f"{base}/api/v1/workflow-definitions",
            {
                "workflow_id": "clean-wf",
                "name": "Clean",
                "activities": [{"id": "a", "type": "upper", "input": {"text": "clean install"}}],
            },
            token,
        )
        run_row = http_json(
            "POST", f"{base}/api/v1/runs", {"workflow_id": "clean-wf", "idempotency_key": "clean-1"}, token
        )
        run_id = run_row["id"]
        deadline = time.time() + 120
        final = None
        while time.time() < deadline:
            final = http_json("GET", f"{base}/api/v1/runs/{run_id}", None, token)
            if final["status"] in ("COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"):
                break
            time.sleep(1)
        evidence["run_status"] = final["status"] if final else None
        evidence["run_output"] = final.get("output") if final else None
        evidence["passed"] = bool(
            final
            and final["status"] == "COMPLETED"
            and (final.get("output") or {}).get("a") == {"text": "CLEAN INSTALL"}
        )
    except Exception as exc:  # noqa: BLE001
        evidence["passed"] = False
        evidence["error"] = str(exc)
    finally:
        for proc in reversed(procs):
            kill_tree(proc)
        if not args.keep:
            with psycopg.connect(f"{PG_DSN} dbname=latch", autocommit=True) as conn:
                conn.execute(
                    "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                    f"WHERE datname='{DB_NAME}' AND pid <> pg_backend_pid()"
                )
                conn.execute(f'DROP DATABASE IF EXISTS "{DB_NAME}"')
    print(json.dumps(evidence, indent=2))
    return 0 if evidence.get("passed") else 1


if __name__ == "__main__":
    raise SystemExit(main())

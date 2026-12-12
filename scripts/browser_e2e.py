"""Real-browser end-to-end test of the Latch web UI.

Starts (as subprocesses): the API on :8011 against a scratch PostgreSQL
database, the sample worker, and the built web UI on :4173. Then drives a
headless Chromium via Playwright through: first-run bootstrap → create a
workflow definition in the UI → start a run in the UI → wait for COMPLETED
in the UI → workers page → logout. Asserts on rendered DOM text and saves a
screenshot to .local/browser-e2e.png.

Prerequisites: `npm run build` in web/ with VITE_API_URL=http://127.0.0.1:8011
(the script rebuilds it for you), a reachable PostgreSQL (BROWSER_E2E_PG
env, default latch@127.0.0.1:5433), and a Chromium binary (Playwright's
bundled download, or $BROWSER_E2E_CHROME).

Exit 0 = all browser assertions passed.
"""

from __future__ import annotations

import glob
import json
import os
import subprocess
import sys
import time
import urllib.request
from contextlib import suppress
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API_PORT = 8011
WEB_PORT = 4173
DB_NAME = "latch_browser_e2e"
PG = os.environ.get("BROWSER_E2E_PG", "host=127.0.0.1 port=5433 user=latch")
EVIDENCE: dict = {}


def log(msg: str) -> None:
    print(f"[browser-e2e] {msg}", flush=True)


def wait_http(url: str, timeout: float = 60, expect_json_status: bool = False) -> None:
    deadline = time.time() + timeout
    last: Exception | None = None
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=3) as resp:
                if resp.status == 200:
                    if expect_json_status:
                        body = resp.read().decode("utf-8", "replace")
                        if '"status"' not in body:
                            raise RuntimeError(f"unexpected body (wrong server?): {body[:80]}")
                    return
        except Exception as exc:  # noqa: BLE001 - retry loop
            last = exc
        time.sleep(0.5)
    raise RuntimeError(f"Timed out waiting for {url}: {last}")


def free_port(exclude: set[int]) -> int:
    import socket

    for _ in range(50):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        if port not in exclude:
            return port
    raise RuntimeError("could not find a free port")


def kill(proc: subprocess.Popen | None) -> None:
    if proc is None or proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        proc.kill()
    with suppress(Exception):
        proc.wait(timeout=15)


def ensure_port_free(port: int) -> None:
    """Kill any lingering listener on the port (stale E2E subprocess)."""
    import socket

    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", port))
            return
        except OSError:
            pass
    if os.name != "nt":
        return
    out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if f":{port}" in line and "LISTENING" in line:
            pid = line.split()[-1]
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", pid],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            log(f"killed stale listener pid={pid} on port {port}")


def find_chrome() -> str | None:
    env = os.environ.get("BROWSER_E2E_CHROME")
    if env and Path(env).exists():
        return env
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"
    candidates = sorted(
        glob.glob(str(base / "chromium-*" / "chrome-win64" / "chrome.exe"))
        + glob.glob(str(base / "chromium_headless_shell-*" / "**" / "*.exe"), recursive=True),
        reverse=True,
    )
    return candidates[0] if candidates else None


def main() -> int:
    import psycopg
    from playwright.sync_api import sync_playwright

    global API_PORT, WEB_PORT
    procs: list[subprocess.Popen] = []
    # Dynamic ports: fixed ports accumulate zombie listeners from earlier
    # runs on this machine and silently shadow the real servers.
    API_PORT = free_port({WEB_PORT})
    WEB_PORT = free_port({API_PORT})
    EVIDENCE["api_port"] = API_PORT
    EVIDENCE["web_port"] = WEB_PORT
    ensure_port_free(API_PORT)
    ensure_port_free(WEB_PORT)
    db_url = f"postgresql+psycopg://latch@127.0.0.1:5433/{DB_NAME}"
    try:
        # ---- scratch database -------------------------------------------
        with psycopg.connect(f"{PG} dbname=latch", autocommit=True) as conn:
            conn.execute(
                "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                f"WHERE datname='{DB_NAME}' AND pid <> pg_backend_pid()"
            )
            conn.execute(f'DROP DATABASE IF EXISTS "{DB_NAME}"')
            conn.execute(f'CREATE DATABASE "{DB_NAME}"')
        env = {**os.environ, "DATABASE_URL": db_url}
        subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=str(ROOT),
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )
        log(f"scratch database {DB_NAME} migrated")

        # ---- build UI pointed at the E2E API -----------------------------
        build_env = {**os.environ, "VITE_API_URL": f"http://127.0.0.1:{API_PORT}"}
        subprocess.run(
            ["npm.cmd" if os.name == "nt" else "npm", "run", "build"],
            cwd=str(ROOT / "web"),
            env=build_env,
            check=True,
            capture_output=True,
            text=True,
        )
        log("web UI built")

        # ---- services ------------------------------------------------------
        api_env = {
            **env,
            "LATCH_PORT": str(API_PORT),
            "LATCH_CORS_ORIGINS": f"http://127.0.0.1:{WEB_PORT},http://localhost:{WEB_PORT}",
        }
        api_log_path = ROOT / ".local" / "e2e-api.log"
        api_log_path.parent.mkdir(parents=True, exist_ok=True)
        api_log_file = open(api_log_path, "w", encoding="utf-8")  # noqa: SIM115 - kept open for the subprocess
        procs.append(
            subprocess.Popen(
                [
                    sys.executable,
                    "-u",
                    "-m",
                    "uvicorn",
                    "latch.main:app",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    str(API_PORT),
                ],
                cwd=str(ROOT),
                env=api_env,
                stdout=api_log_file,
                stderr=api_log_file,
            )
        )
        wait_http(f"http://127.0.0.1:{API_PORT}/health/ready", expect_json_status=True)

        procs.append(
            subprocess.Popen(
                [sys.executable, str(ROOT / "examples" / "sample_worker.py")],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        procs.append(
            subprocess.Popen(
                [
                    "npm.cmd" if os.name == "nt" else "npm",
                    "run",
                    "preview",
                    "--",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    str(WEB_PORT),
                    "--strictPort",
                ],
                cwd=str(ROOT / "web"),
                env=os.environ,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        wait_http(f"http://127.0.0.1:{WEB_PORT}/")
        log("API, worker, web UI up")

        chrome = find_chrome()
        EVIDENCE["chrome"] = chrome
        steps: list[str] = []

        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                headless=True,
                executable_path=chrome,
                args=["--no-sandbox"],
            )
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            errors: list[str] = []
            api_log: list[str] = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))

            def _on_resp(resp):
                if "/api/v1/" in resp.url:
                    api_log.append(f"{resp.status} {resp.request.method} {resp.url.split('/api/v1/')[-1]}")

            page.on("response", _on_resp)
            EVIDENCE["api_log"] = api_log

            # Chromium on this host flakes intermittently on first load; retry.
            loaded = False
            for _attempt in range(4):
                try:
                    page.goto(f"http://127.0.0.1:{WEB_PORT}/", wait_until="domcontentloaded", timeout=30_000)
                    page.get_by_role("tab", name="First-run setup").wait_for(timeout=15_000)
                    loaded = True
                    break
                except Exception:
                    with suppress(Exception):
                        EVIDENCE["first_dom"] = page.inner_text("body")[:1500]
                    page.reload(wait_until="domcontentloaded", timeout=30_000)
                    page.get_by_role("tab", name="First-run setup").wait_for(timeout=15_000)
                    loaded = True
                    break
            if not loaded:
                raise RuntimeError("login page never became ready after retries")
            page.get_by_role("tab", name="First-run setup").click()
            page.get_by_label("Tenant name").fill("Acme E2E")
            page.get_by_label("Tenant slug").fill("acme-e2e")
            page.get_by_label("Admin email").fill("admin@acme-e2e.test")
            page.get_by_label("Password").fill("browser-e2e-password-1")
            page.get_by_role("button", name="Create tenant & admin").click()
            page.get_by_role("heading", name="Overview").wait_for(timeout=30_000)
            steps.append("bootstrap via UI -> Overview")
            EVIDENCE["overview_tenant"] = "Acme E2E" in page.content()

            page.get_by_role("link", name="Workflow definitions").click()
            page.get_by_label("Workflow ID").fill("browser-wf")
            page.get_by_label("Name", exact=True).fill("Browser WF")
            # Visual builder: default template has 2 steps; add a third.
            page.get_by_role("button", name="+ Add step").click()
            page.get_by_label("Step name").last.fill("extra-e2e")
            # Drag the first node on the canvas.
            first_node = page.locator("[data-node-key]").first
            box = first_node.bounding_box()
            assert box is not None
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + 12)
            page.mouse.down()
            page.mouse.move(box["x"] + box["width"] / 2 + 36, box["y"] + 12 + 24, steps=8)
            page.mouse.up()
            moved = first_node.bounding_box()
            assert moved is not None and moved["x"] > box["x"] + 10
            # Connect first node's output port -> extra step's input port.
            out_box = page.locator('[data-testid^="port-out-"]').first.bounding_box()
            in_box = page.locator('[data-testid^="port-in-"]').last.bounding_box()
            assert out_box is not None and in_box is not None
            page.mouse.move(out_box["x"] + out_box["width"] / 2, out_box["y"] + out_box["height"] / 2)
            page.mouse.down()
            page.mouse.move(in_box["x"] + in_box["width"] / 2, in_box["y"] + in_box["height"] / 2, steps=10)
            page.mouse.up()
            # The new step is selected after adding; its "Runs after" greet
            # checkbox must now be checked from the canvas connection.
            page.locator("[data-node-key]").last.click()
            assert page.get_by_label("greet", exact=True).is_checked()
            page.get_by_role("button", name="Create definition version").click()
            try:
                page.get_by_text("Created browser-wf v1").wait_for(timeout=15_000)
            except Exception:
                EVIDENCE["dom_after_create"] = page.inner_text("body")[:3000]
                raise
            steps.append("definition created via UI")

            page.get_by_role("button", name="Start run").first.click()
            dialog = page.get_by_role("dialog")
            dialog.get_by_role("button", name="Start run").click()
            page.get_by_text("COMPLETED").first.wait_for(timeout=120_000)
            steps.append("run started in UI and COMPLETED in UI")

            page.get_by_role("link", name="Workers").click()
            page.get_by_text("online").first.wait_for(timeout=30_000)
            steps.append("workers page shows online worker")

            page.get_by_role("link", name="Runs").click()
            page.locator("table tbody").get_by_text("COMPLETED").first.wait_for(timeout=30_000)
            steps.append("runs page lists COMPLETED run")

            page.get_by_role("link", name="Schedules").click()
            page.get_by_label("Workflow ID").fill("browser-wf")
            page.get_by_label("Cron expression (minute hour day month weekday)").fill("*/5 * * * *")
            page.get_by_role("button", name="Create schedule").click()
            page.get_by_text("Schedule created for browser-wf").wait_for(timeout=30_000)
            steps.append("schedule created via UI")

            page.get_by_role("link", name="Settings").click()
            page.get_by_label("Current password").fill("browser-e2e-password-1")
            page.get_by_label("New password", exact=True).fill("browser-e2e-password-2")
            page.get_by_label("Confirm new password").fill("browser-e2e-password-2")
            page.get_by_role("button", name="Update password").click()
            page.get_by_text("Password updated.").wait_for(timeout=30_000)
            steps.append("password changed via UI")

            page.get_by_role("button", name="Sign out").click()
            page.get_by_role("tab", name="Sign in").wait_for(timeout=30_000)
            page.get_by_label("Tenant slug").fill("acme-e2e")
            page.get_by_label("Email").fill("admin@acme-e2e.test")
            page.get_by_label("Password").fill("browser-e2e-password-2")
            page.get_by_role("button", name="Sign in").click()
            page.get_by_role("heading", name="Overview").wait_for(timeout=30_000)
            steps.append("re-login with new password")

            shot = ROOT / ".local" / "browser-e2e.png"
            shot.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(shot))
            EVIDENCE["screenshot"] = str(shot)
            EVIDENCE["page_errors"] = errors
            browser.close()

        EVIDENCE["steps"] = steps
        EVIDENCE["passed"] = len(steps) == 8 and not EVIDENCE["page_errors"]
        if EVIDENCE["page_errors"]:
            EVIDENCE["passed"] = False
    except Exception as exc:  # noqa: BLE001 - report and exit nonzero
        import traceback

        traceback.print_exc()
        EVIDENCE["passed"] = False
        EVIDENCE["error"] = str(exc)
        with suppress(Exception):
            EVIDENCE["api_log_tail"] = (ROOT / ".local" / "e2e-api.log").read_text(
                encoding="utf-8", errors="replace"
            )[-2500:]
    finally:
        for proc in reversed(procs):
            kill(proc)
        # venv trampolines can leave uvicorn children behind; sweep by port.
        ensure_port_free(API_PORT)
        ensure_port_free(WEB_PORT)
    print(json.dumps(EVIDENCE, indent=2))
    return 0 if EVIDENCE.get("passed") else 1


if __name__ == "__main__":
    raise SystemExit(main())

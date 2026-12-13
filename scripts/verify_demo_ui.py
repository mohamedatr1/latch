"""Browser tour of the seeded demo tenant against the live services.

Logs in as the demo admin, tours every operational page asserting the
seeded records are rendered from the real API, approves the parked run
from the Approvals inbox, then verifies the visitor account is read-only.
Screenshots land in .local/demo-shots/.

Prereqs: API on :8010, web UI on :4173 (built for localhost:8010 or
127.0.0.1:8010), and `python scripts/seed_portfolio_demo.py` just run.
Exit 0 = all checks passed.
"""

from __future__ import annotations

import glob
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = os.environ.get("DEMO_WEB_URL", "http://127.0.0.1:4173")
SHOTS = ROOT / ".local" / "demo-shots"
RESULT: dict = {"checks": {}, "screenshots": []}


def find_chrome() -> str:
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"
    # Full Chromium (headless shell renderer starves on this loaded host).
    candidates = sorted(
        glob.glob(str(base / "chromium-*" / "chrome-win64" / "chrome.exe")),
        reverse=True,
    )
    if candidates:
        return candidates[0]
    shell = sorted(
        glob.glob(
            str(base / "chromium_headless_shell-*" / "**" / "chrome-headless-shell.exe"), recursive=True
        ),
        reverse=True,
    )
    if not shell:
        raise RuntimeError("no Playwright Chromium found")
    return shell[0]


def shot(page, name: str) -> None:
    SHOTS.mkdir(parents=True, exist_ok=True)
    path = SHOTS / f"{name}.png"
    page.screenshot(path=str(path))
    RESULT["screenshots"].append(str(path))


def check(name: str, ok: bool) -> None:
    RESULT["checks"][name] = bool(ok)


def main() -> int:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=True,
            executable_path=find_chrome(),
            args=["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage", "--disable-extensions"],
            timeout=120_000,
        )
        page = browser.new_page(viewport={"width": 1400, "height": 950})
        page.set_default_timeout(120_000)
        errors: list[str] = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))

        def nav(label: str) -> None:
            page.get_by_role("link", name=label).click()
            page.get_by_role("heading", name=label).wait_for(timeout=30_000)

        # --- demo admin tour -------------------------------------------------
        # This host is heavily loaded; commit-wait + patient locators are stable.
        loaded = False
        for _attempt in range(3):
            try:
                page.goto(f"{WEB}/", wait_until="commit", timeout=90_000)
                page.get_by_role("tab", name="Sign in").wait_for(timeout=60_000)
                loaded = True
                break
            except Exception:
                continue
        if not loaded:
            raise RuntimeError("login page never became ready after retries")
        page.get_by_label("Tenant slug").fill("demo")
        page.get_by_label("Email").fill("demo-admin@latch.demo")
        page.get_by_label("Password").fill("demo-admin-password-1")
        page.get_by_role("button", name="Sign in").click()
        page.get_by_role("heading", name="Overview").wait_for(timeout=30_000)
        body = page.inner_text("body")
        check("overview_shows_total_runs", "Total runs" in body)
        check("overview_shows_statuses", "COMPLETED" in body and "FAILED" in body)
        shot(page, "01-overview")

        nav("Workflow definitions")
        body = page.inner_text("body")
        check("definitions_listed", "order-fulfilment" in body and "approval-flow" in body)
        shot(page, "02-definitions")

        nav("Runs")
        body = page.inner_text("body")
        check("runs_statuses", all(s in body for s in ("COMPLETED", "FAILED", "WAITING", "CANCELLED")))
        shot(page, "03-runs")

        nav("Approvals")
        body = page.inner_text("body")
        check("approvals_pending_visible", "approval-flow" in body)
        shot(page, "04-approvals")
        page.get_by_role("button", name="Approve").first.click()
        page.get_by_text("Nothing is waiting right now").wait_for(timeout=30_000)
        check("approval_delivered_via_ui", True)
        shot(page, "05-approvals-after-approve")

        nav("Schedules")
        page.get_by_text("nightly-report").wait_for(timeout=20_000)
        check("schedule_listed", "nightly-report" in page.inner_text("body"))
        shot(page, "06-schedules")

        nav("Workers")
        page.get_by_text("demo-worker-01").wait_for(timeout=20_000)
        body = page.inner_text("body")
        check("workers_page", "demo-worker-01" in body and ("online" in body or "stale" in body))
        shot(page, "07-workers")

        nav("Queues & retries")
        check("queue_page", "Transactional outbox" in page.inner_text("body"))
        shot(page, "08-queues")

        nav("Dead letter")
        check("dead_letter_listed", "failing-job" in page.inner_text("body"))
        shot(page, "09-dead-letter")

        nav("Credentials")
        page.get_by_text("demo-scripting").wait_for(timeout=20_000)
        check("demo_api_key_listed", "demo-scripting" in page.inner_text("body"))
        shot(page, "10-credentials")

        nav("Settings")
        page.get_by_text("Usage limits").wait_for(timeout=20_000)
        page.get_by_text("Demo webhook (example.com)").wait_for(timeout=20_000)
        body = page.inner_text("body")
        check("settings_quotas_visible", "Usage limits" in body and "Demo webhook" in body)
        shot(page, "11-settings")

        # --- visitor is read-only --------------------------------------------
        page.get_by_role("button", name="Sign out").click()
        page.get_by_role("tab", name="Sign in").wait_for(timeout=30_000)
        page.get_by_label("Tenant slug").fill("demo")
        page.get_by_label("Email").fill("visitor@latch.demo")
        page.get_by_label("Password").fill("visitor-password-1")
        page.get_by_role("button", name="Sign in").click()
        page.get_by_role("heading", name="Overview").wait_for(timeout=30_000)
        body = page.inner_text("body")
        check("visitor_can_read", "Total runs" in body)
        check("visitor_no_create_buttons", "Create definition version" not in body)
        shot(page, "12-visitor-overview")

        # Role enforcement is server-side, not just hidden buttons:
        status = page.evaluate(
            """async () => {
              const csrf = document.cookie.match(/latch_csrf=([^;]*)/)?.[1] ?? "";
              const r = await fetch(location.origin.replace(':4173', ':8010') + '/api/v1/runs', {
                method: 'POST',
                credentials: 'include',
                headers: {'Content-Type': 'application/json', 'X-CSRF-Token': decodeURIComponent(csrf)},
                body: JSON.stringify({workflow_id: 'order-fulfilment'}),
              });
              return r.status;
            }"""
        )
        check("visitor_mutation_403", status == 403)

        RESULT["page_errors"] = errors
        browser.close()

    RESULT["passed"] = all(RESULT["checks"].values()) and not RESULT["page_errors"]
    print(json.dumps(RESULT, indent=2))
    return 0 if RESULT["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

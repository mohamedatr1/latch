# Latch — Portfolio Demo Guide

A 5-minute walkthrough of Latch against a **synthetic demo tenant** seeded
through the real engine. Everything you see is persisted PostgreSQL data
served by the live API — no hardcoded dashboard numbers, no mock pages.

## Logins (demo tenant only)

| Role | Tenant slug | Email | Password |
|---|---|---|---|
| Admin | `demo` | `demo-admin@latch.demo` | `demo-admin-password-1` |
| Visitor (read-only) | `demo` | `visitor@latch.demo` | `visitor-password-1` |

Quick link: **http://localhost:4173/?tenant=demo** prefills the tenant slug
so the demo login can't be mistyped (using slug `mohamed` with the demo
email correctly returns "invalid credentials" — accounts are per-tenant).

The tenant is labeled **"Latch Demo (synthetic)"** everywhere in the UI.
The visitor account is a real `viewer` role: reads work, every mutation is
rejected server-side with 403 (try it — hidden buttons are only half the
story).

## Reset / reseed anytime (deterministic)

```powershell
.\.venv\Scripts\python.exe scripts\seed_portfolio_demo.py
```

This deletes only tenant slug `demo` and recreates it: same definitions,
same five runs (completed order with a recovered payment retry, parked
approval, dead-lettered failure, cancelled run, schedule-fired report),
same worker registration, webhook channel, API key `demo-scripting`, and
quotas (100 runs/day, 10 active). If you approve the parked run during the
tour, reseed to restore the initial state.

## Guided tour (what to click, what it proves)

1. **Overview** — Total runs 5; status chips CANCELLED 1 · COMPLETED 2 ·
   FAILED 1 · WAITING 1; recent runs table. All counts are live API data.
2. **Workflow definitions** — four demo workflows with versions. Open
   `order-fulfilment` to see the dependency graph (validate → charge →
   ship) in the canvas editor.
3. **Runs → open the completed order-fulfilment run** — activity list with
   attempts; the `charge` activity output shows `"attempts": 2`: the
   payment failed once, backed off, and succeeded — durable retry, recorded
   in PostgreSQL. Inputs/outputs and timestamps are the persisted record.
4. **Approvals** — inbox shows the parked `approval-flow` run waiting on a
   signal (badge "1" in the nav). Click **Approve**: the signal is delivered
   through the real API, the worker resumes the run, and the inbox empties.
   This is the human-in-the-loop path working end-to-end.
5. **Dead letter** — the `failing-job` activity exhausted retries and sits
   dead-lettered with its error; **Retry** from here re-queues it.
6. **Schedules** — `nightly-report` (cron `0 2 * * *`) already fired once:
   next-run time and last-run link are persisted, firing was idempotent.
7. **Queues & retries** — transactional outbox events from the completions;
   **Workers** shows `demo-worker-01` registered by the seed drain (a live
   worker keeps heartbeating when running; stale registrations from older
   dev runs also appear — they are real rows, filter by recency).
8. **Credentials** — the `demo-scripting` API key (operator role). Machine
   clients use it as a Bearer token — a separate contract from browser
   cookie sessions, which never expose tokens to JavaScript.
9. **Settings** — usage limits (100/day, 10 active) and the demo webhook
   notification channel (HMAC-signed delivery to example.com).
10. **System health** — live liveness/readiness JSON plus tenant-scoped
    queue metrics straight from the API.

Sign out and back in as **visitor** to show the read-only experience:
same data, no create/edit actions, and mutations return 403.

## Automated tour (same path, scripted)

```powershell
.\.venv\Scripts\python.exe scripts\verify_demo_ui.py
```

Logs in as demo admin, asserts every screen above renders the seeded
records, approves the parked run from the inbox, then verifies the visitor
is read-only (including a live 403 on a forged mutation). Exit 0 = 15/15
checks. Screenshots land in `.local/demo-shots/`. Prereqs: API :8010, web
UI :4173 built against it, demo tenant freshly seeded. (On a heavily loaded
machine give Chromium time — the script already uses patient timeouts.)

## Running the stack locally

```powershell
$env:DATABASE_URL='postgresql+psycopg://latch@127.0.0.1:5433/latch'  # any PG 16+
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe scripts\seed_portfolio_demo.py
.\.venv\Scripts\python.exe -m uvicorn latch.main:app --host 127.0.0.1 --port 8010
.\.venv\Scripts\python.exe examples\sample_worker.py
$env:VITE_API_URL='http://localhost:8010'   # REQUIRED on this machine (API is not on 8000)
npm --prefix web run build; npm --prefix web run preview   # http://localhost:4173
```

> ⚠️ The web build embeds the API origin at build time. Building without
> `VITE_API_URL` bakes in the `http://localhost:8000` fallback and the UI
> will report "Cannot reach the Latch API". This machine keeps it durable
> via `web/.env` (gitignored, local only) containing
> `VITE_API_URL=http://localhost:8010` — recreate that file after a fresh
> clone, or set the env var before every build.

Browser auth is an HttpOnly session cookie + double-submit CSRF; machine
clients use `POST /api/v1/auth/token` or API keys. The two contracts never
mix. Production startup is fail-closed (weak secrets, wildcard CORS, or
missing TLS/proxy config refuse to boot) — see `SECURITY.md` and
`FINAL_DEPLOYMENT_REPORT.md` for the full verification matrix, including
what still needs a real operator environment (systemd execution, TLS,
managed PostgreSQL, live IdP/SMTP/providers).

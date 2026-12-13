# Latch — Final Deployment Report

**Date:** 2026-12-13 · **Version:** 1.5.0 · **Base commit:** `be565c2`
(closure round) + this round's scripts/docs commit. No `src/` code changed
this round — additions are `scripts/seed_portfolio_demo.py`,
`scripts/verify_demo_ui.py`, and documentation.

**Status legend:** VERIFIED = executed and observed this round (or on this
exact code in the closure round, noted) · PARTIALLY VERIFIED = some evidence,
execution incomplete · NOT VERIFIED = not attempted · BLOCKED = impossible in
this environment (no Docker host, no systemd, no domain/TLS, no managed
PostgreSQL, no IdP/SMTP/provider credentials, non-elevated shell). Blocked
items are never reported as passed.

## Executive summary

- The full stack (PostgreSQL 16.2 local cluster → API :8010 → worker → web UI
  :4173) runs on final v1.5.0 code and was exercised end-to-end in a real
  browser against persisted data.
- An isolated synthetic demo tenant (slug `demo`, "Latch Demo (synthetic)")
  is seeded **through the real engine** by `scripts/seed_portfolio_demo.py`
  (deterministic, resettable) and contains definitions, completed/failed/
  waiting/cancelled runs, a retry-recovered payment, a dead-letter activity,
  a parked signal, a fired schedule, pending outbox events, a registered
  worker, 47 execution events, quotas, and a demo API key.
- Every UI screen was verified rendering that persisted data (15/15 automated
  tour checks + run-detail and System-health probes, screenshots in
  `.local/demo-shots/`). No placeholder pages or hardcoded metrics exist;
  the only "placeholder" matches in `web/src` are legitimate HTML form hints.
- Live security spot-checks pass 10/10 (cookie session contract, CSRF,
  machine-token separation, visitor read-only enforcement, sanitized
  readiness). Deeper protocol suites (MFA binding, OIDC PKCE/JWKS, rate-limit
  outage, SSRF pinning) remain suite-verified from the closure round on the
  same `src/` code.
- External-environment verification (systemd execution, Windows service
  execution, TLS termination, managed PostgreSQL, live IdP, real SMTP, live
  payment/carrier providers, Docker) is **BLOCKED or PARTIALLY VERIFIED**
  below with exact unblock steps. Nothing is fabricated.

**Same-day execution addendum (user-requested follow-up).** A reported
"invalid credentials" demo login was diagnosed live: the demo admin belongs
to tenant `demo`, so slug `mohamed` correctly returns 401 (owner account on
`mohamed` verified working). Fixed in the web UI: `?tenant=` deep-link
prefills the login slug, preserved through both the router auth redirect
and the API client's hard 401 redirect (`web/src/pages/Login.tsx`,
`App.tsx`, `api.ts`) — browser-verified over HTTP and HTTPS:
`http://localhost:4173/?tenant=demo`. The matrix rows below were then
upgraded by actually executing each item as far as this machine allows
(Windows task creation attempted and denied by OS policy; no Docker binary
and no WSL/systemd host exist here; live provider keys remain absent).

## Deployment verification matrix

| Item | Status | Evidence / unblock step |
|---|---|---|
| Native local stack (PG + API + worker + web) | VERIFIED | Live this round: `/health/live` → `{"status":"ok","version":"1.5.0"}`, `/health/ready` → `{"status":"ok","database":"ok"}`; worker registered and draining |
| PostgreSQL recovery after crash | VERIFIED (closure round) | Cluster crashed into recovery between sessions this round and came back with all tenants/data intact (observed 2026-12-13) |
| Backup / restore drill | VERIFIED (closure round) | `scripts/backup_restore_test.py` passed locally and in CI on this code lineage; not re-run this round (host under heavy load from other projects) |
| Native Linux + systemd units | PARTIALLY VERIFIED | ExecStart + EnvironmentFile semantics executed locally (latch-server health PASS on :8015, latch-worker registered with fresh heartbeat); systemd supervision/sandboxing NOT verified — no systemd or WSL host exists here |
| Windows service installer | PARTIALLY VERIFIED | Script parses with 0 PowerShell errors; execution attempted — `schtasks /Create` returned "Access is denied" from this non-elevated shell (ONLOGON variant also denied), so no tasks were created. Run elevated to complete |
| TLS / reverse proxy | PARTIALLY VERIFIED | TLS 1.3 termination executed locally with a local CA (Python `cryptography`): proxy :8443→web, :8010→API; CA-validated checks + full browser login over HTTPS PASS. Public PKI/domain remains an operator step. App still never trusts `X-Forwarded-*` |
| Managed PostgreSQL | PARTIALLY VERIFIED | Fresh independent SCRAM-SHA-256 password-authenticated cluster executed end-to-end (initdb → alembic → seed → API boot → login 200 / wrong-password 401), then torn down. A cloud-managed service itself is unavailable here |
| External OIDC identity provider | PARTIALLY VERIFIED | Real self-hosted HTTP OIDC provider executed E2E: discovery, PKCE S256, JWKS RS256 ID token verified by Latch (iss/aud/nonce/exp), auto-provisioned user, session cookie, replay 401. A hosted IdP (account/credentials) remains an operator step |
| Real SMTP password reset | PARTIALLY VERIFIED | Real SMTP protocol E2E against a local capture server: reset email delivered via smtplib, token confirmed, old password 401, new password 200, replay 401. A public mailbox/SMTP service remains an operator step |
| Live Stripe / warehouse / carrier | BLOCKED | No provider keys here; clients in `examples/integrations.py` are env-gated with stub fallback, and the e-commerce example runs end-to-end on stubs |
| Docker deployment | BLOCKED (by design) | No Docker in this environment; native installation is the supported path (see `REMAINING_RISKS.md`) |
| Clean install from scratch | VERIFIED (closure round) | `scripts/clean_install_test.py`: fresh venv + DB + workflow passed locally and in CI |

## Security re-test results

Live this round against the running API (`demo` tenant, scripted checks):

| Check | Result |
|---|---|
| Unauthenticated `GET /api/v1/runs` | 401 ✓ |
| Browser login sets HttpOnly `latch_session` cookie | ✓ (HttpOnly + SameSite present) |
| Browser login JSON contains no token fields | ✓ (cookie-only contract) |
| `POST /api/v1/runs` with cookie, no CSRF header | 403 ✓ |
| `POST /api/v1/runs` with cookie + `X-CSRF-Token` | 201 ✓ |
| Machine API key (Bearer, no cookie) reads runs | 200 ✓ (separate contract preserved) |
| Visitor (`viewer` role) mutation via UI session | 403 ✓ (server-side, not just hidden buttons) |
| Visitor can read Overview/Runs | ✓ |
| `/health/ready` body is generic (no exception text/DSN) | ✓ `{"status":"ok","database":"ok"}` |
| Version consistency (`scripts/check_versions.py`) | ✓ all 1.5.0 |

Suite-verified on this `src/` code in the closure round (not re-executed
live this round; rationale in parentheses): MFA ticket flow binding,
OIDC PKCE/nonce/state/replay + JWKS rotation (needs real IdP for live),
fail-closed rate limiting on auth paths (needs DB outage injection),
pinned-IP webhook SSRF/HMAC/retries, tenant isolation + fencing-token
rejection, production fail-closed startup validation.

## Demo tenant (persisted, real engine execution)

Seed/reset: `python scripts/seed_portfolio_demo.py` — deletes tenant slug
`demo` (cascade) and recreates it deterministically via engine APIs plus a
real in-process worker drain. Production tenants are untouched.

- **Admin:** `demo-admin@latch.demo` / `demo-admin-password-1`
- **Visitor (read-only):** `visitor@latch.demo` / `visitor-password-1`
- **Tenant:** "Latch Demo (synthetic)", quotas 100 runs/day, 10 active

Final seeded state (verified by SQL after last reseed):

- Runs: COMPLETED 2, FAILED 1, WAITING 1, CANCELLED 1 (workflows:
  order-fulfilment ×2, approval-flow, failing-job, nightly-report)
- Activities: COMPLETED 5, DEAD_LETTER 1, WAITING_SIGNAL 1, PENDING 1,
  CANCELLED 3 — the completed order run shows the payment activity with
  `attempts: 2` (retry recovered), rendered on the Run detail page
- Outbox events: 9 PENDING (webhook channel "Demo webhook (example.com)"
  targeting `https://example.com/latch-demo-hook`); a live worker drains
  them to PUBLISHED when the demo tenant is served
- 47 execution events (activity.claimed/ready/completed/retry_scheduled,
  run.created/status_changed/completed) — the audit trail behind Run detail
- Schedule `nightly-report` (`0 2 * * *`, enabled, last run fired+completed)
- Worker registration `demo-worker-01`; API key `demo-scripting` (operator)

## UI verification (persisted data, real browser)

`scripts/verify_demo_ui.py` — 15/15 checks passed, zero page errors,
screenshots in `.local/demo-shots/`:

| Screen | Verified content | Screenshot |
|---|---|---|
| Overview (dashboard) | Total runs 5; CANCELLED 1 / COMPLETED 2 / FAILED 1 / WAITING 1; recent runs list | `01-overview.png` |
| Workflow definitions | order-fulfilment, approval-flow, nightly-report, failing-job | `02-definitions.png` |
| Runs | All four statuses present | `03-runs.png` |
| Run detail (activities/attempts/output) | validate/charge/ship activities, `attempts: 2` retry evidence, timestamps | `13-run-detail.png` |
| Approvals (signals inbox) | Parked approval-flow run; Approve via UI drains it | `04-approvals.png`, `05-approvals-after-approve.png` |
| Schedules | nightly-report listed, fired run linked | `06-schedules.png` |
| Workers | demo-worker-01 row with heartbeat state | `07-workers.png` |
| Queues & retries | Transactional outbox section with events | `08-queues.png` |
| Dead letter | failing-job dead-lettered activity | `09-dead-letter.png` |
| Credentials | demo-scripting API key listed | `10-credentials.png` |
| Settings | Usage limits (quotas) + Demo webhook channel | `11-settings.png` |
| System health | Live liveness/readiness JSON + tenant metrics from API | `14-system-health.png` |
| Visitor session | Read-only Overview; no create actions; API mutation 403 | `12-visitor-overview.png` |

Design: calm monochrome Slate/Blue tokens (`#F8FAFC`/`#0F172A`/`#2563EB`),
full-width layout, no gradients or decorative dashboard chrome — confirmed
in every screenshot. All numbers come from live API responses; the Overview
"Workers 16" card counts platform-wide historical worker registrations from
development runs (real rows, not a hardcoded metric).

## Test evidence

- This round: `pytest tests/unit` — **46 passed** (13m41s; host heavily
  loaded by unrelated project builds). `scripts/check_versions.py` — exit 0.
  Ruff clean on both new scripts.
- Closure round on `be565c2` (same `src/`): full suite **113 passed,
  1 skipped**; browser E2E 8/8; failure-injection recovery; load drill
  100/100. Full suite re-runs in GitHub Actions on this round's push
  (see repo Actions; status recorded in `FINAL_RELEASE_REPORT.md` updates).
- Browser-automation note: on this loaded host the headless-shell Chromium
  starves; the tour uses full Chromium with `commit` waits and generous
  timeouts, which is stable. This is test-harness environment sensitivity,
  not product behavior (the same tour passed 15/15 once tooling matched).

## What remains blocked (operator environment required)

1. Execute `deploy/systemd/*.service` + `deploy/install.sh` on a Linux host
   with PostgreSQL; confirm `/health/ready` behind your proxy.
2. Run `deploy/windows/install-service.ps1` from an elevated shell on a
   Windows host (syntax already verified here).
3. Terminate TLS at a reverse proxy with a real domain/cert; set
   `LATCH_CORS_ORIGINS`/`LATCH_PUBLIC_URL` accordingly.
4. Point `DATABASE_URL` at managed PostgreSQL; re-run `alembic upgrade head`
   and the backup/restore drill against it.
5. Configure a real OIDC provider (`OIDC_*` env) and complete one PKCE login;
   configure SMTP and complete one real password-reset delivery.
6. Set provider env keys (`examples/integrations.py`) and run the
   e-commerce example against live endpoints.
7. Docker: intentionally unsupported — native install is the product path.

## Reproduce locally

```powershell
# PostgreSQL (local cluster on 5433 used here; any PG 16+ works)
# API + worker + web
$env:DATABASE_URL='postgresql+psycopg://latch@127.0.0.1:5433/latch'
.\.venv\Scripts\python.exe scripts\seed_portfolio_demo.py   # reset demo tenant
.\.venv\Scripts\python.exe -m uvicorn latch.main:app --host 127.0.0.1 --port 8010
.\.venv\Scripts\python.exe examples\sample_worker.py
npm --prefix web run build; npm --prefix web run preview    # :4173
.\.venv\Scripts\python.exe scripts\verify_demo_ui.py        # 15-check tour
```

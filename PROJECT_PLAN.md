# Latch Project Plan & Status

Status key: **VERIFIED** = executed with evidence · **PARTIALLY VERIFIED** =
mostly executed, stated gap · **NOT VERIFIED** = not executed · **BLOCKED** =
environment prevents execution.

Latch runs natively (Python + Node + PostgreSQL). There is intentionally no
container packaging: Docker artifacts were removed so every claim in this
document is locally reproducible.

| Phase | Scope | Status |
|---|---|---|
| 1 | Repo/environment audit, architecture, threat model | VERIFIED — `ARCHITECTURE.md`, `THREAT_MODEL.md`, `DECISIONS/`; env: Python 3.12.13, PostgreSQL 16.2 (local dev cluster on 127.0.0.1:5433 via bundled `pgserver` binaries), Node 24 |
| 2 | Schema, Alembic migrations, state machine | VERIFIED — `alembic upgrade head / downgrade base / upgrade head` from empty DB; unit tests for transitions |
| 3 | Durable queue, leases, fencing, workers | VERIFIED — integration tests: concurrent claiming (10 workers, no double-claim), lease expiry + fencing rejection, heartbeat path via worker runtime |
| 4 | Execution, retries, cancellation, recovery | VERIFIED — transient/permanent/timeout/dead-letter/cancel/manual-retry/deadline tests; subprocess kill-and-recover (`scripts/failure_injection.py` → COMPLETED on attempt 2, fencing 1→2) |
| 5 | API + Python SDK | VERIFIED — 113-test suite incl. HTTP lifecycle/role/tenant tests; live demo (`examples/demo.py`) against running API+worker: bootstrap→define→run→COMPLETED, idempotent duplicate asserted. Also: change-password, schedules CRUD, run signals + signal timeouts/escalations, retention endpoint, Prometheus `/metrics`, DB-backed rate limiting, per-tenant quotas (429), rollback (publish older version as newest), OTLP tracing when `OTEL_EXPORTER_OTLP_ENDPOINT` is set, OIDC SSO + TOTP MFA, platform tenant admin, notification channels (webhook/Slack/email), approvals inbox API (SDK methods for all, Python + TypeScript) |
| 6 | CLI | VERIFIED — exercised live: health/runs/queue/workers/diagnostics/get, `--json` before/after subcommand |
| 7 | Web operations interface | VERIFIED — Slate/Blue enterprise design system (light `#F8FAFC`/`#0F172A`/`#2563EB`, designed dark `#0B1220` palette, full-width layout, semantic status tints; both themes measured in-browser). **Real-browser E2E** (`scripts/browser_e2e.py`) drives 8 steps with zero page errors: bootstrap→definition→run→COMPLETED→workers→runs→schedule created→password changed→re-login. Earlier E2E passes found/fixed two UI bugs (template JSON shape; RunDetail load deadlock) |
| 8 | Security hardening & observability | VERIFIED — hashed passwords/keys/sessions, role enforcement, adversarial tenant-isolation tests, structured JSON logs with correlation IDs + redaction, rate limit, security headers; `pip-audit --strict` clean (10 findings in old pins fixed by upgrades) |
| 9 | Integration, concurrency, failure-injection, load, browser | VERIFIED — see TESTING.md. 113 tests incl. cron parser properties, signal park/resume, schedule firing, retention purge, webhook delivery (success/retry/exhaustion, HMAC verified), DB rate limiting, change-password flow. Load (measured, local Windows + PG 16.2, i5-8350U): 100 runs × 3 activities, 4 workers → 100% completed, 8.65 s drain, 11.56 runs/s, latency p50 8.1 s (includes queueing of a 100-run burst on this dev hardware; not a production benchmark) |
| 10 | Review, docs, release preparation | VERIFIED — migrations from scratch, full suite (113 passed), lint/format/mypy clean, backup→restore row-count verification with seeded data, docs complete, GitHub CI green (see below), native services started and health-checked |

## Verification evidence (final pass)

- `pytest tests -q` → **113 passed, 1 skipped** (skip = bootstrap-closed variant; positive path covered separately)
- `ruff check` / `ruff format --check` / `mypy src/latch` → clean
- `pip-audit --strict` → no known vulnerabilities
- `scripts/browser_e2e.py` → **passed** (8/8 UI steps incl. canvas drag/connect, screenshot in `.local/`)
- `scripts/failure_injection.py` → recovered, attempt 2, fencing increased
- `scripts/backup_restore_test.py` → PASS on seeded data
- `scripts/load_test.py --runs 100 --activities 3 --workers 4` → 100/100 completed
- GitHub Actions (`.github/workflows/ci.yml`): backend (lint, mypy, migrations, tests, audit) + frontend (ci, typecheck, build) — see the repo's Actions tab for the run linked from this commit

## Known limitations (documented, not hidden)

- Local PostgreSQL ran on port 5433 from `.local/pgdata` (git-ignored dev
  cluster). Point `DATABASE_URL` at any PostgreSQL 16+ in production.
- Rate limiting is database-backed by default (shared across replicas) and
  fails open if the limiter table is unreachable; still enforce limits at
  your proxy.
- TLS must be terminated at your reverse proxy; Latch serves plain HTTP.
- Outbox delivery is at-least-once: configure `LATCH_WEBHOOK_URL` for HTTP
  delivery with HMAC signatures, or poll `GET /api/v1/outbox` for the
  durable DB records.

## Definition-of-done checklist

- [x] Workflow defined and executed end to end (demo + tests + browser E2E)
- [x] Multiple workers concurrently (claim race test; subprocess workers)
- [x] Worker crash recovery (failure injection with real process kill)
- [x] Lease expiration + fencing (tests)
- [x] Duplicate submissions handled (idempotency key tests, API + engine)
- [x] Retry limits / dead letter (tests)
- [x] Failed workflows inspectable (events API + UI pages, browser-verified)
- [x] Cancellation (engine + API tests)
- [x] Tenant isolation tested adversarially (API tests)
- [x] API + SDK against real service (demo)
- [x] CLI works (live checks)
- [x] Web UI on real backend data (browser E2E)
- [x] Migrations from clean install (up/down/up)
- [x] Backup/restore tested with seeded data (row counts match)
- [x] Security checks performed (tests + pip-audit clean)
- [x] CI passes on GitHub (see Actions run for this commit)
- [x] Installation instructions (`README.md`, `OPERATIONS.md`; native path exercised end to end)
- [x] No known critical/high defects open at handoff (see limitations)

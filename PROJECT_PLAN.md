# Latch Project Plan & Status

Status key: **VERIFIED** = executed with evidence · **PARTIALLY VERIFIED** =
mostly executed, stated gap · **NOT VERIFIED** = not executed · **BLOCKED** =
environment prevents execution.

| Phase | Scope | Status |
|---|---|---|
| 1 | Repo/environment audit, architecture, threat model | VERIFIED — `ARCHITECTURE.md`, `THREAT_MODEL.md`, `DECISIONS/`; env: Python 3.12.13, PostgreSQL 16.2 (local dev cluster on 127.0.0.1:5433 via bundled `pgserver` binaries), Node 24 |
| 2 | Schema, Alembic migrations, state machine | VERIFIED — `alembic upgrade head / downgrade base / upgrade head` from empty DB; unit tests for transitions |
| 3 | Durable queue, leases, fencing, workers | VERIFIED — integration tests: concurrent claiming (10 workers, no double-claim), lease expiry + fencing rejection, heartbeat path via worker runtime |
| 4 | Execution, retries, cancellation, recovery | VERIFIED — transient/permanent/timeout/dead-letter/cancel/manual-retry/deadline tests; subprocess kill-and-recover (`scripts/failure_injection.py` → COMPLETED on attempt 2, fencing 1→2) |
| 5 | API + Python SDK | VERIFIED — 33-test suite incl. HTTP lifecycle/roled/tenant tests; live demo (`examples/demo.py`) against running API+worker: bootstrap→define→run→COMPLETED, idempotent duplicate asserted |
| 6 | CLI | VERIFIED — exercised live: health/runs/queue/workers/diagnostics/get, `--json` before/after subcommand |
| 7 | Web operations interface | PARTIALLY VERIFIED — `npm run build` passes (tsc + vite), built UI served with HTTP 200; all views call the real API. In-browser interaction was **not** exercised (no browser automation in this environment) — API contract itself is covered by TestClient + live demo |
| 8 | Security hardening & observability | VERIFIED (as far as testable locally) — hashed passwords/keys/sessions, role enforcement, adversarial tenant-isolation tests, structured JSON logs with correlation IDs + redaction, rate limit, security headers; `pip-audit` clean after dependency upgrades (10 findings in old pins fixed) |
| 9 | Integration, concurrency, failure-injection, load | VERIFIED — see TESTING.md. Load (measured, local Windows + PG 16.2, i5-8350U): 100 runs × 3 activities, 4 workers → 100% completed, 8.65 s drain, 11.56 runs/s, latency p50 8.1 s (includes queueing of a 100-run burst on this dev hardware; not a production benchmark) |
| 10 | Review, docs, release preparation | VERIFIED with gaps below — migrations from scratch, full suite, lint/format/mypy, backup→restore row-count verification with seeded data, docs (README/ARCHITECTURE/SECURITY/THREAT_MODEL/TESTING/OPERATIONS), CI workflow, Docker Compose + Dockerfiles |

## Known gaps / not verified

- **Docker image builds: NOT VERIFIED locally** — Docker is not installed in
  this environment. `docker-compose.yml`, `Dockerfile.api`, `Dockerfile.web`
  are written for the standard flow and CI contains build steps, but no local
  `docker build` evidence exists. CI on GitHub will be the first real build.
- **In-browser E2E: PARTIALLY VERIFIED** — production build + static serving
  verified; no Playwright/browser run was performed.
- **GitHub CI: NOT VERIFIED** — workflow authored but not executed (no remote
  push performed in this engagement).
- Local PostgreSQL ran on port 5433 from `.local/pgdata` (git-ignored,
  throwaway dev cluster). Production uses Docker Compose `postgres:16.4-alpine`
  or a managed PostgreSQL.

## Definition-of-done checklist

- [x] Workflow defined and executed end to end (demo + tests)
- [x] Multiple workers concurrently (in-process claim race test; subprocess worker in failure injection)
- [x] Worker crash recovery (failure injection with real `taskkill /F`)
- [x] Lease expiration + fencing (tests)
- [x] Duplicate submissions handled (idempotency key tests, API + engine)
- [x] Retry limits / dead letter (tests)
- [x] Failed workflows inspectable (events API + UI pages)
- [x] Cancellation (engine + API tests)
- [x] Tenant isolation tested adversarially (API tests)
- [x] API + SDK against real service (demo)
- [x] CLI works (live checks)
- [x] Web UI on real backend data (build/serve verified; browser interaction partial)
- [x] Migrations from clean install (up/down/up)
- [x] Backup/restore tested with seeded data (row counts match)
- [x] Security checks performed (tests + pip-audit clean)
- [ ] CI passes — workflow authored, not yet executed on a remote
- [x] Installation instructions (`README.md`, `OPERATIONS.md`; native path exercised locally, Docker path not locally built)
- [x] No known critical/high defects open at handoff (see limitations)

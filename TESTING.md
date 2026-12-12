# Latch Testing

## Test layers

- **Unit** (`tests/unit/`): state-machine tables, backoff bounds (including a
  Hypothesis property test), definition validation (cycles, duplicates,
  unknown/self dependencies, limits), password/API-key hashing, log redaction.
- **Integration** (`tests/integration/`): **real PostgreSQL** (no SQLite
  substitution). Engine tests drive actual claiming/execution in-process;
  API tests use FastAPI's TestClient against the migrated test DB.
  Covered: lifecycle with dependencies, definition versioning/pinning,
  idempotent duplicate submission, transient retry→success, permanent failure
  (no retry), retry exhaustion→dead letter, activity timeout, lease expiry +
  fencing rejection of stale workers, 10-way concurrent claiming without
  double-claims, cancellation, manual retry, run deadline via reconciler,
  unknown-handler handling, outbox publish, auth/bootstrap/login, role
  enforcement (viewer/operator/admin), API-key lifecycle, adversarial tenant
  isolation, validation envelopes, pagination.
- **Failure injection** (`scripts/failure_injection.py`): spawns the sample
  worker as a real subprocess, kills it mid-`sleep` activity
  (`taskkill /F` on Windows, SIGKILL on POSIX), waits for lease expiry,
  starts a replacement worker, and asserts completion on attempt ≥ 2 with a
  higher fencing token — verified from database state, not process liveness.
- **Load** (`scripts/load_test.py`): measured throughput/latency from DB
  timestamps under configurable runs/activities/workers; prints platform.
- **Backup/restore** (`scripts/backup_restore_test.py`): `pg_dump` →
  scratch DB restore → per-table row-count comparison.

- **Browser E2E** (`scripts/browser_e2e.py`): starts the API (scratch DB),
  sample worker, and built UI as subprocesses, then drives headless
  Chromium (Playwright) through 8 steps — bootstrap → create definition →
  start run → COMPLETED → workers → runs → create schedule → change
  password → re-login — asserting on rendered DOM with zero page errors.
  This caught two real UI bugs (template JSON shape; run-detail
  initial-load deadlock) that unit/API tests could not see.
- **Feature tests**: cron parser (steps/ranges/lists/DOM-DOW OR-rule/leap
  day), signal park→resume + timeout continue/fail (engine + API), schedule
  firing exactly once, retention purge, webhook delivery against a real
  local HTTP server (200 → PUBLISHED with valid HMAC; 500 → retry → FAILED),
  change-password flow incl. old-password rejection, DB-backed rate
  limiting (429 after limit), Prometheus `/metrics` exposition, per-tenant
  quotas (429 + idempotent-replay exemption), definition rollback,
  TOTP MFA (RFC 6238 vectors + full enroll→login→verify flow), OIDC
  authorization-code flow against a stub IdP (auto-provisioning), platform
  tenant lifecycle (create/suspend/resume/quotas), notification channels
  (webhook HMAC, Slack payload, SMTP via monkeypatched transport),
  provider clients (Stripe-shaped charges with Idempotency-Key, warehouse,
  carrier) against `httpx.MockTransport`.

## Running

```bash
# PostgreSQL required. Point at a disposable database, e.g.:
export TEST_DATABASE_URL=postgresql+psycopg://latch@localhost:5432/latch_test
pytest tests -q                 # unit + integration (migrates latch_test from scratch)
ruff check src tests examples scripts
ruff format --check src tests examples scripts
mypy src/latch
alembic upgrade head && alembic downgrade base && alembic upgrade head
python scripts/failure_injection.py
python scripts/browser_e2e.py   # rebuilds web/ with VITE_API_URL=http://127.0.0.1:8011; needs Chromium (Playwright)
python scripts/load_test.py --runs 100 --activities 3 --workers 4
python scripts/backup_restore_test.py
```

CI (`.github/workflows/ci.yml`) runs the same gates on every push/PR with a
PostgreSQL 16 service container, plus the frontend typecheck/build.

## Notes

- Integration fixtures drop/recreate the `public` schema of the **test**
  database and run Alembic from scratch; never point `TEST_DATABASE_URL` at
  a database you care about.
- Local Windows runs against a bundled PostgreSQL 16 were measurably slower
  (setup dominated by PBKDF2 + DDL fsync); CI on Linux is the reference.

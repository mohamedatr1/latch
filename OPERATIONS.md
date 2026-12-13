# Latch Operations

## Installation

Native installation on Linux, Windows, or macOS (no container runtime needed).
You need Python 3.11+ (3.12 recommended), Node.js 20+, and a reachable
PostgreSQL 16 instance (local or managed).

```bash
python3.12 -m venv .venv && .venv/bin/pip install .
export DATABASE_URL=postgresql+psycopg://user:pw@db-host:5432/latch
alembic upgrade head
latch-server     # uvicorn, port $LATCH_PORT (default 8000)
latch-worker     # register custom handlers via LATCH_HANDLERS=module:dict
```

Web UI:

```bash
cd web && npm install && npm run build && npm run preview   # http://localhost:4173
```

For production, serve the built `web/dist` from any static host/proxy and set
`VITE_API_URL` at build time to the public API URL (see `.env.example`).

Run API and workers under your supervisor/systemd with graceful restarts;
workers drain in-flight tasks briefly, then stop claiming.

## First run

1. Open the web UI → “First-run setup”: create the first tenant + admin
   (only possible while no tenant exists).
2. Or via API: `POST /api/v1/auth/bootstrap`.
3. Create an API key for automation (Credentials page or `latch keys create`).

## Configuration

All settings are environment variables (see `.env.example`): database URL,
host/port, CORS origins, lease/heartbeat/claim/reconcile intervals, worker
concurrency, per-tenant concurrency cap, session TTL, rate limit, payload
cap, worker staleness window. The Settings page shows effective non-secret
values.

**Production fail-closed:** with `LATCH_ENVIRONMENT=production` the API
refuses to start when the session cookie is not `Secure`, `SameSite` is not
`lax`/`strict`, CORS contains a wildcard, or a configured OIDC issuer is not
HTTPS. Browser sessions are HttpOnly cookies (`latch_session`) plus a
readable CSRF cookie echoed as `X-CSRF-Token`; SDK/CLI clients authenticate
with bearer tokens from `POST /api/v1/auth/token` or API keys — the two
contracts are deliberately separate and browsers never receive bearer tokens
in JSON responses. Local development keeps plain-HTTP cookies
(`LATCH_COOKIE_SECURE=false`, the default outside production).

## Migrations

`alembic upgrade head` from a clean database creates the full schema.
Deploy order: migrate first, then roll API/workers. Downgrade with
`alembic downgrade base` (destructive — back up first).

## Backup & restore

```bash
pg_dump -Fc -f latch.backup "$DATABASE_URL"        # or latch_restore via scripts/
createdb latch_restored
pg_restore -d latch_restored latch.backup
```

`scripts/backup_restore_test.py` automates dump→restore→row-count
verification. Test restores regularly; an untested backup is not a backup.

## Recovery scenarios

- **Worker killed mid-activity:** lease expires (default 30s), reconciler
  reschedules (RETRYING with backoff) or dead-letters when attempts are
  exhausted. Stale workers are fenced out by token checks.
- **API restart:** stateless; sessions/keys are DB-backed.
- **PostgreSQL briefly unavailable:** API returns 503 (`/health/ready`);
  workers log claim/heartbeat failures and keep retrying.
- **Run deadline exceeded:** reconciler marks the run TIMED_OUT.
- **Poison activity:** ends in DEAD_LETTER after `max_attempts`; inspect in
  the Dead-letter page, fix the cause, then retry the run.

## Scaling

- Scale workers horizontally (stateless; SKIP LOCKED claiming prevents
  double-claims). Bound per-process concurrency with
  `LATCH_WORKER_CONCURRENCY`; optionally cap per tenant with
  `LATCH_PER_TENANT_CONCURRENCY`.
- Scale the API behind a load balancer; note rate limiting is per-process —
  enforce global limits at the proxy.
- PostgreSQL is the bottleneck to watch: index health is covered by the
  claim/tenant/status indexes; watch `pg_stat_activity` and queue age
  (`GET /api/v1/queue/health`).

## Schedules, signals, retention

- **Schedules** (`/schedules` page or `POST /api/v1/schedules`): 5-field cron
  (`minute hour day-of-month month day-of-week`, UTC). Firing is idempotent
  per (schedule, slot) — reconciler races cannot duplicate runs. Missed slots
  are skipped, not caught up. Pause/resume/delete from the page or API.
- **Signals**: an activity of type `wait_signal` parks in `WAITING_SIGNAL`
  until `POST /api/v1/runs/{id}/signal` delivers a payload (optional signal
  name filter). The run shows as `WAITING`; the payload reaches the activity
  as `_signal` on resume. The run-detail page has a signal form.
- **Signal timeouts**: a `wait_signal` activity input may set
  `signal_timeout_seconds` and `on_signal_timeout: "fail"` (default: activity
  fails with `SIGNAL_TIMEOUT`) or `"continue"` (resume with a
  `{"timeout": true}` payload). Enforced by the reconciler.
- **Retention**: set `LATCH_RETENTION_DAYS` (>0) and the worker reconciler
  purges terminal runs older than that (cascading to activities/events/
  outbox), or run it on demand via the Settings page / `POST
  /api/v1/admin/retention/run` (admin, tenant-scoped, irreversible).

## Webhook delivery (outbox)

Set `LATCH_WEBHOOK_URL` (and optionally `LATCH_WEBHOOK_SECRET`) and every
outbox event is POSTed as JSON with `X-Latch-Event`,
`X-Latch-Delivery-Attempt`, and an HMAC `X-Latch-Signature: sha256=…` header
when a secret is configured. The envelope carries a stable **`id`** (the
outbox row id, identical across retries) and a **`timestamp`** — receivers
should deduplicate on `id` and may enforce a freshness window against
`timestamp` for replay resistance. Secrets support rotation: configure a
comma-separated list (`new,old`) — the first secret signs; receivers should
verify against each secret during the rotation window, then drop the old
one. Non-2xx responses retry with exponential backoff up to
`LATCH_WEBHOOK_MAX_ATTEMPTS`, then the row is marked `FAILED` (inspect in
the Queues page outbox table). Delivery is at-least-once. Without a webhook
URL, rows are marked `PUBLISHED` as the durable DB record.

Outbound delivery uses a pinned-IP connector (`latch/httpsec.py`): the host
is resolved once, every IP is validated (metadata/link-local always
blocked; private/loopback only with `LATCH_WEBHOOK_ALLOW_PRIVATE=true`),
the connection goes to a validated IP with TLS SNI + hostname verification
preserved, redirects are never followed, and one monotonic deadline bounds
DNS+connect+TLS+body. In production, prefer permitting only `80/443` and
consider an egress proxy for defense in depth.

## Passwords

Users change their own password under **Settings → Change password**
(`POST /api/v1/auth/change-password`); other sessions are revoked on change.
API-key-only principals cannot change passwords (they have none).

## Deployment packaging

- **Linux (systemd):** `sudo bash deploy/install.sh` installs to `/opt/latch`,
  creates the `latch` user, runs migrations, and enables
  `deploy/systemd/latch-api.service` + `latch-worker.service`. Edit
  `/opt/latch/.env` (database URL, secrets, webhook/retention settings)
  before starting.
- **Windows:** run elevated
  `powershell -ExecutionPolicy Bypass -File deploy\windows\install-service.ps1 -DatabaseUrl "..." -Port 8000`
  to register startup tasks for the API and worker (syntax-checked; the
  Linux installer is syntax-checked in CI via `bash -n`).
- **Tenant quotas:** admins set per-tenant daily/active run caps under
  **Settings → Usage limits** (or `PATCH /api/v1/tenants/me/quotas`);
  exceeding a cap returns 429 `QUOTA_EXCEEDED` (idempotent replays exempt).
- **Tracing:** set `OTEL_EXPORTER_OTLP_ENDPOINT` (e.g.
  `http://collector:4318/v1/traces`) to export API/worker spans via OTLP/HTTP.
- **Prometheus alerts:** copy `ops/prometheus/alerts.yml` into your rules and
  the scrape example from `ops/prometheus/prometheus-scrape.example.yml`.

## Identity: OIDC SSO and MFA

- **OIDC**: set `OIDC_ISSUER_URL`, `OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET`,
  `OIDC_REDIRECT_URI` (your API's `/api/v1/auth/oidc/callback`) and
  `LATCH_FRONTEND_URL`. The login page then shows a “Continue with SSO”
  button (tenant slug first). Users are matched by email; with
  `OIDC_AUTO_PROVISION=true` unknown users are created as **viewer**.
- **MFA (TOTP)**: generate a key with
  `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`,
  set `LATCH_TOTP_ENCRYPTION_KEY`, restart the API. Users enroll under
  **Settings → Two-factor authentication** (manual secret key or otpauth
  URI for authenticator apps) and are challenged at every password login.
  MFA tickets are bound at issuance to the browser or machine flow — a
  browser ticket can never be upgraded to a bearer token by adding a
  header, and machine tickets require the machine indication.
- **Password reset**: “Forgot password?” on the login page sends a
  single-use, 30-minute reset link by email when `LATCH_SMTP_HOST` is
  configured. Responses are generic (no account enumeration); confirming a
  reset revokes all of the user's sessions. Without SMTP configured the
  request still returns success but no email is sent (logged) — configure
  SMTP in production.
- **Metrics auth**: `GET /metrics` (Prometheus) requires either
  `LATCH_METRICS_TOKEN` as a Bearer credential or any authenticated
  principal. `/health/live` is unauthenticated by design; `/health/ready`
  returns only `{status, database}` (no internal details).

## Platform tenants (super-admins)

The first bootstrap admin is a platform admin (`is_platform_admin`). Platform
admins manage **all** tenants from **Platform tenants**: create tenants,
suspend/resume them (suspended tenants cannot sign in or call the API), and
set their quotas. Regular tenant admins never see this page (403).

## Notifications

Admins configure channels under **Settings → Completion notifications**
(webhook with optional HMAC secret, Slack incoming webhook, or email via
`LATCH_SMTP_*`). Events (`run.completed`, `run.failed`, `activity.*`, or
empty = all) are delivered by the worker's outbox pass; failures are logged
and never block the authoritative webhook/DB record.

## Approvals inbox

Runs parked on `wait_signal` appear under **Approvals** (with a nav badge
count). Approve/reject delivers the signal payload
(`{"decision": "approved"|"rejected"}`) to that activity.

## Calling external APIs from activities

Handlers are async Python functions registered in your worker code
(`examples/sample_worker.py`, `examples/ecommerce_fulfilment.py`). Any
library your worker can import works — `httpx`, a vendor SDK, `boto3`,
`grpc`, a database driver, etc. Patterns that keep retries safe:

| Concern | Pattern |
|---|---|
| Provider supports idempotency keys (Stripe, many payment APIs) | Send a stable key derived from the run/activity, e.g. `f"{ctx.run_id}:{ctx.activity_id}"`, on every attempt |
| Provider has no idempotency support | Check-before-effect inside the handler (lookup by your order/entity id), or record intent in your own DB in the same handler before calling out |
| Provider 4xx (validation, declined card, not found) | Raise `PermanentError` — no retry, run fails with the reason |
| Provider 429/5xx or network errors | Raise `TransientError` — retries with backoff+jitter up to `max_attempts`, then dead-letter |
| Slow providers | Set the activity `timeout_seconds`; the handler is cancelled at the deadline and the attempt counts as a (retryable) timeout |
| Credentials | Worker environment variables only — never workflow inputs, never logged (log redaction covers key-shaped fields) |
| Receivers of your webhooks (outbox) | Verify `X-Latch-Signature` HMAC when a secret is configured; deduplicate events (at-least-once delivery) |

Reference clients with exactly this error mapping live in
`examples/integrations.py` and are unit-tested (`tests/unit/test_integrations.py`).

## Monitoring

- Health: `/health/live`, `/health/ready`.
- Metrics: `GET /api/v1/metrics` (tenant-scoped JSON), queue health endpoint,
  workers heartbeat staleness, and Prometheus text exposition at `GET
  /metrics` (aggregate activity counts only — restrict it at your proxy).
- Logs: structured JSON on stdout with `correlation_id`; ship to your log
  platform. Sensitive keys are redacted.
- Retention: periodically archive/purge old `execution_events` and completed
  runs per your policy (no automatic purge is performed by default).

## Production deployment checklist

- TLS termination + HSTS at the reverse proxy; restrict DB network access.
- Strong `LATCH_DB_PASSWORD`/managed secrets; rotate API keys periodically.
- Backups enabled **and restore-tested**; WAL archiving for point-in-time
  recovery if required.
- Alert on: ready-queue age, dead-letter growth, stale workers, DB
  connections, 5xx rate.
- Resource limits: payload cap, rate limits, worker concurrency set
  deliberately for your PostgreSQL sizing.

## Troubleshooting

| Symptom | Likely cause / check |
|---|---|
| Activities stuck READY | No worker online for the tenant (`/workers`), or per-tenant cap reached |
| Run WAITING | All remaining activities are RETRYING (backoff) — check `next_attempt_at` |
| Repeated attempts | Handler raises transient errors; inspect run events/errors |
| 401 everywhere | Expired/revoked token or key; check `expires_at`/`revoked_at` |
| Web UI login fails (network) | `VITE_API_URL` mismatch or CORS (`LATCH_CORS_ORIGINS`) |
| Workers “stale” | Heartbeat blocked (DB unreachable) or process hung |

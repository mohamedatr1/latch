# Latch Architecture

## Overview

Latch is a PostgreSQL-backed durable workflow execution engine. PostgreSQL is
the **only** stateful dependency: workflow definitions, runs, the task queue,
leases, events, outbox, workers, tenants, users, sessions, and API keys all
live in one database. Workers claim work directly from PostgreSQL; the API is
the control plane. There is no Redis, Kafka, or extra infrastructure.

## Components

| Component | Entry point | Role |
|---|---|---|
| API server | `latch-server` (`latch.main`) | FastAPI app: auth, definitions, runs, operations endpoints |
| Worker | `latch-worker` (`latch.worker`) | Async claim/execute loop, heartbeats, reconciler, outbox publisher |
| Engine | `latch.engine` | All state transitions, queue claiming, leases/fencing, recomputation |
| Domain | `latch.domain` | Pure state machines, retry policy, definition validation |
| SDK | `latch_sdk.LatchClient` | Synchronous typed HTTP client |
| CLI | `latch` (`latch.cli`) | Operator commands with `--json` output |
| Web UI | `web/` | React/TypeScript operations interface |

## Integrations: works with *any* external API

Latch is provider-agnostic. Activity handlers are ordinary async Python
functions running in your workers; a handler can call **any** external
system — REST/GraphQL/gRPC APIs via `httpx`, official SDKs (Stripe, AWS,
Google, …), message queues, other databases, or subprocesses. The engine
only imposes: the handler's async timeout (`timeout_seconds`), retry
classification (`TransientError` vs `PermanentError`), and output size caps.
Secrets belong in the worker's environment, never in workflow inputs.

The shipped `StripePaymentClient` / `WarehouseClient` / `CarrierClient`
(`examples/integrations.py`) are *reference implementations* of that pattern
for three common commerce APIs — swap them for any other provider client;
the workflow definition, retries, leases, and fencing are unchanged.
Outbound event delivery is likewise generic: the outbox posts to any
configured HTTP webhook, Slack incoming webhook, or SMTP mailbox.

## Execution semantics (honest guarantees)

- **At-least-once task delivery.** An activity may execute more than once
  (e.g. worker killed after the external effect but before recording
  completion). Handlers with external side effects **must** be idempotent.
- **No exactly-once claim for external effects.** Latch guarantees exactly-once
  *state recording* inside PostgreSQL (fencing + constraints), not exactly-once
  execution of third-party side effects it does not control.
- **Definition immutability.** Runs pin a definition version (`definition_id`
  FK). Publishing a new version never changes existing runs.
- **Handlers are trusted worker code.** Definitions only *name* an activity
  type. Arbitrary code from definitions is never executed.

## Data model

- `tenants`, `users` (unique per tenant+email), `sessions` (hashed tokens),
  `api_keys` (hashed secrets, prefix, role, expiry/revocation)
- `workflow_definitions` (unique tenant+workflow_id+version, JSONB definition,
  content hash)
- `workflow_runs` (status, input/output, idempotency key unique per tenant,
  cancel flag, deadline)
- `activity_runs` (status, attempt/max_attempts, retry policy, depends_on,
  lease expiry, **fencing_token**, worker_id, next_attempt_at)
- `execution_events` (append-only audit timeline, written in the same
  transaction as each transition)
- `outbox_events` (transactional outbox; PENDING → PUBLISHED/FAILED by
  workers, optionally delivered as HMAC-signed webhooks)
- `schedules` (cron-triggered runs; firing keyed idempotently by slot)
- `rate_limit_buckets` (fixed-window counters shared across API replicas)
- `oidc_states`, `user_totps`, `mfa_tickets` (SSO + TOTP MFA; secrets Fernet-encrypted)
- `notification_channels` (per-tenant webhook/Slack/email delivery targets)
- `workers` (registration + heartbeat)

All timestamps that matter for leases/deadlines are compared against
**database time** (`func.now()`), never worker clocks.

## State machines

Runs: `PENDING → RUNNING/WAITING → COMPLETED/FAILED/CANCELLED/TIMED_OUT`
(FAILED/TIMED_OUT may be reopened only by explicit manual retry).
Activities: `PENDING → READY → RUNNING → COMPLETED/RETRYING/FAILED/
TIMED_OUT/DEAD_LETTER/CANCELLED`. Legal transitions are enforced in
`latch.domain` and applied inside service transactions; every transition
writes an `execution_events` row in the same transaction.

## Durable queue, leases, fencing

Claiming runs in one transaction: `SELECT … FOR UPDATE SKIP LOCKED` over due
READY/RETRYING activities (oldest first), filtered by run state, deadline,
cancel flag, worker tenant scope, and per-tenant concurrency cap. The claim
increments `attempt` and `fencing_token`, assigns the worker, and sets a
lease expiry. Heartbeats extend the lease only when worker+fencing match and
the lease is unexpired. Completions/failures re-check fencing+lease, so a
stale worker **cannot** overwrite newer state. Expired leases are reconciled
back to RETRYING (or DEAD_LETTER when attempts are exhausted).

## Retries and failures

Transient errors retry with exponential backoff + jitter up to `max_attempts`,
then DEAD_LETTER. Permanent errors fail immediately. Activity timeouts are
transient failures with code `TIMEOUT` (terminal status TIMED_OUT when
exhausted). A terminally failed activity fails the run and cancels siblings
that have not started. Manual retry resets failed activities (attempt=0,
fencing bumped to invalidate stale workers).

## Cancellation

Cancelling sets `cancel_requested`, cancels not-yet-running activities, and
signals running workers via heartbeat; workers cooperatively abort. The run
becomes CANCELLED once no activity is RUNNING. Cancellation is idempotent.

## Signals and schedules

A `wait_signal` activity parks in `WAITING_SIGNAL` (run shows `WAITING`)
until `POST /runs/{id}/signal` delivers a payload; the activity then resumes
as READY with the payload under `_signal`. Cron schedules are fired by the
reconciler; each firing creates a run with idempotency key
`schedule:{id}:{slot}`, so duplicate firings collapse to one run. Missed
slots are skipped (next run computed from now).

## Outbox delivery

Workers POST each outbox event to `LATCH_WEBHOOK_URL` (if configured) with an
optional HMAC-SHA256 signature, retrying with backoff up to
`LATCH_WEBHOOK_MAX_ATTEMPTS` before marking the row `FAILED`. Without a URL,
rows are marked `PUBLISHED` as the durable record. Delivery is
at-least-once; receivers deduplicate.

## Crash recovery

Recovery uses only persisted state: the reconciler (run by every worker)
expires leases, enforces run deadlines, recomputes run states, and publishes
the outbox. API/worker restarts need no special procedure. See
`scripts/failure_injection.py` for a real kill-and-recover verification.

## Tenant isolation

Every tenant-owned query is scoped by the authenticated principal's
`tenant_id`. Cross-tenant IDs resolve to 404. Workers may be tenant-scoped or
global; API principals see their tenant's workers plus global workers.

## Observability

Structured JSON logs with correlation IDs (echoed/propagated via
`X-Correlation-ID`), sensitive-key redaction, `/health/live|ready`,
tenant-scoped `/api/v1/metrics`, queue health, full per-run event timeline,
and optional OpenTelemetry API instrumentation (no-op when unconfigured).

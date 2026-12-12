# Latch

Latch is a PostgreSQL-backed durable workflow execution engine. Long-running
multi-activity workflows survive worker crashes, API restarts, and transient
failures without losing execution state: PostgreSQL is the only stateful
dependency (no Redis, no Kafka).

> Delivery semantics: task claiming is **at-least-once**. Activities must be
> idempotent if they perform external side effects. Latch never claims
> exactly-once execution of external effects it does not control.

## Quick start (native — Windows/Linux/macOS, no Docker required)

Requires Python 3.11+ (3.12 recommended), Node.js 20+, and a reachable
PostgreSQL 16 database.

```bash
python -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"        # Windows: .venv\Scripts\python.exe
export DATABASE_URL=postgresql+psycopg://latch@localhost:5432/latch   # your PG16
alembic upgrade head
latch-server                                       # API on :8000
latch-worker                                       # worker with built-in handlers (separate terminal)
```

Web UI (separate terminal):

```bash
cd web
npm install
npm run build
npm run preview                                    # http://localhost:4173 (dev: npm run dev → :5173)
```

- API: http://localhost:8000 — health at `/health/live`
- Web UI: http://localhost:4173

Bootstrap the first tenant/admin, then define workflows, register activity
handlers in worker code (never arbitrary code from definitions), start runs,
and operate everything from the web UI, REST API, Python SDK, or CLI.

Also included: cron **schedules**, **signals** (park a run until an external
event arrives), transactional **outbox with signed webhook delivery**,
multi-instance **database-backed rate limiting**, Prometheus `/metrics`,
retention cleanup, self-service password change + TOTP MFA + OIDC SSO,
per-tenant quotas, and super-admin tenant management.

**Works with any API, not just the example providers.** Activity handlers
are your own async Python code running in workers — call REST/GraphQL/gRPC
endpoints, vendor SDKs (Stripe, AWS, …), queues, or databases from them;
Latch supplies the durable scheduling, retries, timeouts, and fencing
around those calls (see `OPERATIONS.md` → “Calling external APIs”).

### Real-world example

`examples/ecommerce_fulfilment.py` is a runnable Acme Store order pipeline
(validate → reserve inventory → charge payment with retry + idempotency →
pack → ship → confirm). Run it against a live API/worker setup — see the
file header for details, including the worker-pool handler contract.

See `ARCHITECTURE.md`, `OPERATIONS.md`, `SECURITY.md`, and `TESTING.md`.

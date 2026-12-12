# Latch

Latch is a PostgreSQL-backed durable workflow execution engine. Long-running
multi-activity workflows survive worker crashes, API restarts, and transient
failures without losing execution state: PostgreSQL is the only stateful
dependency (no Redis, no Kafka).

> Delivery semantics: task claiming is **at-least-once**. Activities must be
> idempotent if they perform external side effects. Latch never claims
> exactly-once execution of external effects it does not control.

## Quick start (Docker Compose)

```bash
cp .env.example .env   # set LATCH_DB_PASSWORD
docker compose up --build
docker compose run --rm api latch-migrate
```

- API: http://localhost:8000 — health at `/health/live`
- Web UI: http://localhost:5173

## Quick start (native, Windows/Linux/macOS)

Requires Python 3.11+ and a reachable PostgreSQL 16 database.

```bash
python -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"        # Windows: .venv\Scripts\python.exe
export DATABASE_URL=postgresql+psycopg://latch@localhost:5432/latch
alembic upgrade head
latch-server                                       # API on :8000
latch-worker                                       # worker with built-in handlers
```

Bootstrap the first tenant/admin, then define workflows, register activity
handlers in worker code (never arbitrary code from definitions), start runs,
and operate everything from the web UI, REST API, Python SDK, or CLI.

See `ARCHITECTURE.md`, `OPERATIONS.md`, `SECURITY.md`, and `TESTING.md`.

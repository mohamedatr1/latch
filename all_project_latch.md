# Latch — complete project snapshot

Generated: 2026-12-14 15:13 UTC by `scripts/generate_all_project.py`.

Excludes caches and temporary/build artifacts: `.git`, `.venv`, `.local`,
`node_modules`, `dist`, `build`, `__pycache__`, `.pytest_cache`, `.mypy_cache`,
`.ruff_cache`, `*.egg-info`, `*.pyc`, `*.tsbuildinfo`, `*.log`, binary files,
and generated lockfiles (pass `--include-lockfiles` to include them).

Files included: **119** (binary files skipped: 0).

## Contents

- [`.env.example`](#.env.example)
- [`.github/workflows/ci.yml`](#.github/workflows/ci.yml)
- [`.gitignore`](#.gitignore)
- [`alembic/env.py`](#alembic/env.py)
- [`alembic/versions/1cb65805a9da_mfa_flow_and_password_resets.py`](#alembic/versions/1cb65805a9da_mfa_flow_and_password_resets.py)
- [`alembic/versions/5005c75f77e9_quotas_and_signal_deadlines.py`](#alembic/versions/5005c75f77e9_quotas_and_signal_deadlines.py)
- [`alembic/versions/949b8cf7601c_initial_schema.py`](#alembic/versions/949b8cf7601c_initial_schema.py)
- [`alembic/versions/c08f1d602e06_oidc_mfa_platform_notifications.py`](#alembic/versions/c08f1d602e06_oidc_mfa_platform_notifications.py)
- [`alembic/versions/c949f4f6de44_oidc_identity_and_pkce.py`](#alembic/versions/c949f4f6de44_oidc_identity_and_pkce.py)
- [`alembic/versions/e6094dd17620_schedules_and_rate_limits.py`](#alembic/versions/e6094dd17620_schedules_and_rate_limits.py)
- [`alembic.ini`](#alembic.ini)
- [`ARCHITECTURE.md`](#ARCHITECTURE.md)
- [`CHANGELOG.md`](#CHANGELOG.md)
- [`DECISIONS/0001-postgres-only-state.md`](#DECISIONS/0001-postgres-only-state.md)
- [`DECISIONS/0002-at-least-once-semantics.md`](#DECISIONS/0002-at-least-once-semantics.md)
- [`DECISIONS/0003-fencing-tokens.md`](#DECISIONS/0003-fencing-tokens.md)
- [`deploy/install.sh`](#deploy/install.sh)
- [`deploy/systemd/latch-api.service`](#deploy/systemd/latch-api.service)
- [`deploy/systemd/latch-worker.service`](#deploy/systemd/latch-worker.service)
- [`deploy/windows/install-service.ps1`](#deploy/windows/install-service.ps1)
- [`examples/demo.py`](#examples/demo.py)
- [`examples/ecommerce_fulfilment.py`](#examples/ecommerce_fulfilment.py)
- [`examples/integrations.py`](#examples/integrations.py)
- [`examples/sample_worker.py`](#examples/sample_worker.py)
- [`FINAL_AUDIT.md`](#FINAL_AUDIT.md)
- [`FINAL_CLOSURE_AUDIT.md`](#FINAL_CLOSURE_AUDIT.md)
- [`FINAL_DEPLOYMENT_REPORT.md`](#FINAL_DEPLOYMENT_REPORT.md)
- [`FINAL_RELEASE_REPORT.md`](#FINAL_RELEASE_REPORT.md)
- [`OPERATIONS.md`](#OPERATIONS.md)
- [`ops/prometheus/alerts.yml`](#ops/prometheus/alerts.yml)
- [`ops/prometheus/prometheus-scrape.example.yml`](#ops/prometheus/prometheus-scrape.example.yml)
- [`PORTFOLIO_DEMO_GUIDE.md`](#PORTFOLIO_DEMO_GUIDE.md)
- [`PROJECT_PLAN.md`](#PROJECT_PLAN.md)
- [`pyproject.toml`](#pyproject.toml)
- [`README.md`](#README.md)
- [`REMAINING_RISKS.md`](#REMAINING_RISKS.md)
- [`scripts/backup_restore_test.py`](#scripts/backup_restore_test.py)
- [`scripts/browser_e2e.py`](#scripts/browser_e2e.py)
- [`scripts/check_versions.py`](#scripts/check_versions.py)
- [`scripts/clean_install_test.py`](#scripts/clean_install_test.py)
- [`scripts/failure_injection.py`](#scripts/failure_injection.py)
- [`scripts/generate_all_project.py`](#scripts/generate_all_project.py)
- [`scripts/load_test.py`](#scripts/load_test.py)
- [`scripts/seed_demo_data.py`](#scripts/seed_demo_data.py)
- [`scripts/seed_portfolio_demo.py`](#scripts/seed_portfolio_demo.py)
- [`scripts/verify_demo_ui.py`](#scripts/verify_demo_ui.py)
- [`sdk/typescript/examples/demo.mjs`](#sdk/typescript/examples/demo.mjs)
- [`sdk/typescript/package.json`](#sdk/typescript/package.json)
- [`sdk/typescript/README.md`](#sdk/typescript/README.md)
- [`sdk/typescript/src/client.ts`](#sdk/typescript/src/client.ts)
- [`sdk/typescript/src/index.ts`](#sdk/typescript/src/index.ts)
- [`sdk/typescript/tsconfig.json`](#sdk/typescript/tsconfig.json)
- [`SECURITY.md`](#SECURITY.md)
- [`src/latch/__init__.py`](#src/latch/__init__.py)
- [`src/latch/api.py`](#src/latch/api.py)
- [`src/latch/cli.py`](#src/latch/cli.py)
- [`src/latch/config.py`](#src/latch/config.py)
- [`src/latch/cron.py`](#src/latch/cron.py)
- [`src/latch/db.py`](#src/latch/db.py)
- [`src/latch/domain.py`](#src/latch/domain.py)
- [`src/latch/engine.py`](#src/latch/engine.py)
- [`src/latch/handlers.py`](#src/latch/handlers.py)
- [`src/latch/httpsec.py`](#src/latch/httpsec.py)
- [`src/latch/main.py`](#src/latch/main.py)
- [`src/latch/models.py`](#src/latch/models.py)
- [`src/latch/observability.py`](#src/latch/observability.py)
- [`src/latch/oidc.py`](#src/latch/oidc.py)
- [`src/latch/ratelimit.py`](#src/latch/ratelimit.py)
- [`src/latch/schemas.py`](#src/latch/schemas.py)
- [`src/latch/security.py`](#src/latch/security.py)
- [`src/latch/serializers.py`](#src/latch/serializers.py)
- [`src/latch/totp.py`](#src/latch/totp.py)
- [`src/latch/worker.py`](#src/latch/worker.py)
- [`src/latch_sdk/__init__.py`](#src/latch_sdk/__init__.py)
- [`src/latch_sdk/client.py`](#src/latch_sdk/client.py)
- [`TESTING.md`](#TESTING.md)
- [`tests/__init__.py`](#tests/__init__.py)
- [`tests/conftest.py`](#tests/conftest.py)
- [`tests/integration/__init__.py`](#tests/integration/__init__.py)
- [`tests/integration/test_api.py`](#tests/integration/test_api.py)
- [`tests/integration/test_browser_auth.py`](#tests/integration/test_browser_auth.py)
- [`tests/integration/test_engine.py`](#tests/integration/test_engine.py)
- [`tests/integration/test_identity_platform.py`](#tests/integration/test_identity_platform.py)
- [`tests/integration/test_mfa_flow.py`](#tests/integration/test_mfa_flow.py)
- [`tests/integration/test_rate_limiting.py`](#tests/integration/test_rate_limiting.py)
- [`tests/integration/test_sdk_contract.py`](#tests/integration/test_sdk_contract.py)
- [`tests/unit/__init__.py`](#tests/unit/__init__.py)
- [`tests/unit/test_cron.py`](#tests/unit/test_cron.py)
- [`tests/unit/test_domain.py`](#tests/unit/test_domain.py)
- [`tests/unit/test_httpsec.py`](#tests/unit/test_httpsec.py)
- [`tests/unit/test_integrations.py`](#tests/unit/test_integrations.py)
- [`tests/unit/test_versions.py`](#tests/unit/test_versions.py)
- [`THREAT_MODEL.md`](#THREAT_MODEL.md)
- [`web/.env.example`](#web/.env.example)
- [`web/index.html`](#web/index.html)
- [`web/package.json`](#web/package.json)
- [`web/src/api.ts`](#web/src/api.ts)
- [`web/src/App.tsx`](#web/src/App.tsx)
- [`web/src/auth.tsx`](#web/src/auth.tsx)
- [`web/src/components.tsx`](#web/src/components.tsx)
- [`web/src/icons.tsx`](#web/src/icons.tsx)
- [`web/src/main.tsx`](#web/src/main.tsx)
- [`web/src/pages/Admin.tsx`](#web/src/pages/Admin.tsx)
- [`web/src/pages/Approvals.tsx`](#web/src/pages/Approvals.tsx)
- [`web/src/pages/Definitions.tsx`](#web/src/pages/Definitions.tsx)
- [`web/src/pages/Login.tsx`](#web/src/pages/Login.tsx)
- [`web/src/pages/Ops.tsx`](#web/src/pages/Ops.tsx)
- [`web/src/pages/Overview.tsx`](#web/src/pages/Overview.tsx)
- [`web/src/pages/Platform.tsx`](#web/src/pages/Platform.tsx)
- [`web/src/pages/ResetPassword.tsx`](#web/src/pages/ResetPassword.tsx)
- [`web/src/pages/RunDetail.tsx`](#web/src/pages/RunDetail.tsx)
- [`web/src/pages/Runs.tsx`](#web/src/pages/Runs.tsx)
- [`web/src/pages/Schedules.tsx`](#web/src/pages/Schedules.tsx)
- [`web/src/pages/workflow-canvas.tsx`](#web/src/pages/workflow-canvas.tsx)
- [`web/src/styles.css`](#web/src/styles.css)
- [`web/src/types.ts`](#web/src/types.ts)
- [`web/src/vite-env.d.ts`](#web/src/vite-env.d.ts)
- [`web/tsconfig.json`](#web/tsconfig.json)
- [`web/vite.config.ts`](#web/vite.config.ts)

## .env.example

```example
# Copy to .env and set real values. Never commit .env.
# API / worker database URL (native dev example; point at your PostgreSQL 16)
DATABASE_URL=postgresql+psycopg://latch:latch@localhost:5432/latch

LATCH_ENVIRONMENT=development
LATCH_HOST=0.0.0.0
LATCH_PORT=8000
LATCH_LOG_LEVEL=INFO
LATCH_CORS_ORIGINS=http://localhost:5173,http://localhost:4173,http://127.0.0.1:4173

# Worker
LATCH_WORKER_CONCURRENCY=4
LATCH_TENANT_ID=
LATCH_LEASE_SECONDS=30
LATCH_HEARTBEAT_SECONDS=10
LATCH_CLAIM_POLL_SECONDS=0.5
LATCH_RECONCILE_SECONDS=5
LATCH_PER_TENANT_CONCURRENCY=0

# Security / limits
LATCH_SESSION_TTL_DAYS=7
LATCH_RATE_LIMIT_PER_MINUTE=1000
LATCH_RATE_LIMIT_BACKEND=database
LATCH_MAX_PAYLOAD_BYTES=1000000

# Outbox webhook delivery (leave URL empty for DB-record-only publishing)
LATCH_WEBHOOK_URL=
LATCH_WEBHOOK_SECRET=
LATCH_WEBHOOK_MAX_ATTEMPTS=5
LATCH_WEBHOOK_TIMEOUT_SECONDS=5
# Private/loopback webhook destinations: prefer an exact host allowlist
# (comma-separated hostnames/IPs). ALLOW_PRIVATE is a development-only
# blanket opt-in and is refused at startup in production.
LATCH_WEBHOOK_ALLOW_HOSTS=
LATCH_WEBHOOK_ALLOW_PRIVATE=false

# Retention: reconciler purges terminal runs older than this many days (0 = disabled)
LATCH_RETENTION_DAYS=0

# Browser cookie hardening (leave defaults; production requires Secure)
LATCH_COOKIE_SECURE=
LATCH_COOKIE_SAMESITE=lax
LATCH_FRONTEND_URL=http://localhost:4173

# OIDC SSO (blank = disabled). Redirect URI must exactly match the IdP config.
OIDC_ISSUER_URL=
OIDC_CLIENT_ID=
OIDC_CLIENT_SECRET=
OIDC_REDIRECT_URI=
OIDC_AUTO_PROVISION=false

# TOTP MFA secret encryption (required to enable MFA for users)
# Generate: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
LATCH_TOTP_ENCRYPTION_KEY=

# Email notifications (SMTP) for notification channels of kind "email"
LATCH_SMTP_HOST=
LATCH_SMTP_PORT=587
LATCH_SMTP_USERNAME=
LATCH_SMTP_PASSWORD=
LATCH_SMTP_FROM=latch@localhost
LATCH_SMTP_USE_TLS=true

# OpenTelemetry: set to your collector endpoint to export spans (blank = no-op)
OTEL_EXPORTER_OTLP_ENDPOINT=

# Frontend (build-time)
VITE_API_URL=http://localhost:8000
```

## .github/workflows/ci.yml

```yaml
name: CI

on:
  push:
  pull_request:

jobs:
  backend:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16.4-alpine
        env:
          POSTGRES_USER: latch
          POSTGRES_PASSWORD: latch_ci_pw
          POSTGRES_DB: latch_test
        ports:
          - 5432:5432
        options: >-
          --health-cmd "pg_isready -U latch -d latch_test"
          --health-interval 5s --health-timeout 3s --health-retries 20
    env:
      DATABASE_URL: postgresql+psycopg://latch:latch_ci_pw@127.0.0.1:5432/latch_test
      TEST_DATABASE_URL: postgresql+psycopg://latch:latch_ci_pw@127.0.0.1:5432/latch_test
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -e ".[dev]"
      - name: Version consistency
        run: python scripts/check_versions.py
      - name: Lint
        run: ruff check src tests examples scripts
      - name: Format check
        run: ruff format --check src tests examples scripts
      - name: Type check
        run: mypy src/latch
      - name: Migrations from scratch
        run: |
          alembic upgrade head
          alembic downgrade base
          alembic upgrade head
      - name: Unit tests
        run: pytest tests/unit -q
      - name: Integration tests (real PostgreSQL)
        run: pytest tests/integration -q
      - name: Seed data for backup drill
        run: python scripts/seed_demo_data.py
      - name: Backup and restore drill
        env:
          PGPASSWORD: latch_ci_pw
        run: python scripts/backup_restore_test.py --host 127.0.0.1 --port 5432 --user latch --source latch_test
      - name: Dependency audit
        run: pip-audit --strict
      - name: Deployment scripts syntax
        run: bash -n deploy/install.sh && echo "install.sh syntax OK"

  frontend:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: web
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "22"
          cache: npm
          cache-dependency-path: web/package-lock.json
      - run: npm ci
      - run: npm run typecheck
      - run: npm run build
      - name: TypeScript SDK build
        working-directory: sdk/typescript
        run: |
          npm ci
          npm run build
```

## .gitignore

```
.venv/
.local/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/
.env
*.log
node_modules/
web/node_modules/
web/dist/
dist/
*.egg-info/
build/

*.tsbuildinfo
```

## alembic/env.py

```py
"""Alembic environment. URL comes from DATABASE_URL (falls back to dev default)."""

from __future__ import annotations

import os
import sys
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from latch.models import Base  # noqa: E402

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = Base.metadata


def get_url() -> str:
    return os.environ.get(
        "DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"
    )


def run_migrations_offline() -> None:
    context.configure(
        url=get_url(),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    cfg = config.get_section(config.config_ini_section, {})
    cfg["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(cfg, prefix="sqlalchemy.", poolclass=pool.NullPool)
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

## alembic/versions/1cb65805a9da_mfa_flow_and_password_resets.py

```py
"""mfa_flow_and_password_resets

Revision ID: 1cb65805a9da
Revises: c949f4f6de44
Create Date: 2026-12-13 00:25:20.478631+00:00
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = '1cb65805a9da'
down_revision: str | None = 'c949f4f6de44'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('password_resets',
    sa.Column('token_hash', sa.String(length=64), nullable=False),
    sa.Column('user_id', sa.UUID(), nullable=False),
    sa.Column('expires_at', sa.DateTime(timezone=True), nullable=False),
    sa.Column('used_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('token_hash')
    )
    op.create_index(op.f('ix_password_resets_user_id'), 'password_resets', ['user_id'], unique=False)
    op.add_column('mfa_tickets', sa.Column('flow', sa.String(length=16), server_default='browser', nullable=False))
    # ### end Alembic commands ###


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('mfa_tickets', 'flow')
    op.drop_index(op.f('ix_password_resets_user_id'), table_name='password_resets')
    op.drop_table('password_resets')
    # ### end Alembic commands ###
```

## alembic/versions/5005c75f77e9_quotas_and_signal_deadlines.py

```py
"""quotas_and_signal_deadlines

Revision ID: 5005c75f77e9
Revises: e6094dd17620
Create Date: 2026-12-12 14:38:47.447868+00:00
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = '5005c75f77e9'
down_revision: str | None = 'e6094dd17620'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('activity_runs', sa.Column('signal_deadline_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('tenants', sa.Column('max_runs_per_day', sa.Integer(), server_default='0', nullable=False))
    op.add_column('tenants', sa.Column('max_active_runs', sa.Integer(), server_default='0', nullable=False))
    # ### end Alembic commands ###


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('tenants', 'max_active_runs')
    op.drop_column('tenants', 'max_runs_per_day')
    op.drop_column('activity_runs', 'signal_deadline_at')
    # ### end Alembic commands ###
```

## alembic/versions/949b8cf7601c_initial_schema.py

```py
"""initial_schema

Revision ID: 949b8cf7601c
Revises: 
Create Date: 2026-12-12 09:08:30.804714+00:00
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '949b8cf7601c'
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('tenants',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('name', sa.String(length=200), nullable=False),
    sa.Column('slug', sa.String(length=80), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_tenants_slug'), 'tenants', ['slug'], unique=True)
    op.create_table('workers',
    sa.Column('worker_id', sa.String(length=80), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=True),
    sa.Column('host', sa.String(length=200), nullable=False),
    sa.Column('pid', sa.Integer(), nullable=False),
    sa.Column('concurrency', sa.Integer(), nullable=False),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('metadata', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('last_heartbeat_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('started_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('worker_id')
    )
    op.create_index(op.f('ix_workers_tenant_id'), 'workers', ['tenant_id'], unique=False)
    op.create_table('api_keys',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('name', sa.String(length=120), nullable=False),
    sa.Column('key_hash', sa.String(length=64), nullable=False),
    sa.Column('prefix', sa.String(length=24), nullable=False),
    sa.Column('role', sa.String(length=20), nullable=False),
    sa.Column('created_by', sa.UUID(), nullable=True),
    sa.Column('last_used_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('revoked_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_api_keys_key_hash'), 'api_keys', ['key_hash'], unique=True)
    op.create_index(op.f('ix_api_keys_tenant_id'), 'api_keys', ['tenant_id'], unique=False)
    op.create_table('outbox_events',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('aggregate_type', sa.String(length=60), nullable=False),
    sa.Column('aggregate_id', sa.String(length=120), nullable=False),
    sa.Column('event_type', sa.String(length=80), nullable=False),
    sa.Column('payload', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('attempts', sa.Integer(), nullable=False),
    sa.Column('next_attempt_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('last_error', sa.Text(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('published_at', sa.DateTime(timezone=True), nullable=True),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_outbox_events_aggregate_id'), 'outbox_events', ['aggregate_id'], unique=False)
    op.create_index(op.f('ix_outbox_events_status'), 'outbox_events', ['status'], unique=False)
    op.create_index(op.f('ix_outbox_events_tenant_id'), 'outbox_events', ['tenant_id'], unique=False)
    op.create_index('ix_outbox_pending', 'outbox_events', ['status', 'next_attempt_at'], unique=False)
    op.create_table('users',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('email', sa.String(length=320), nullable=False),
    sa.Column('password_hash', sa.String(length=500), nullable=False),
    sa.Column('role', sa.String(length=20), nullable=False),
    sa.Column('is_active', sa.Boolean(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('tenant_id', 'email', name='uq_users_tenant_email')
    )
    op.create_index(op.f('ix_users_tenant_id'), 'users', ['tenant_id'], unique=False)
    op.create_table('workflow_definitions',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('workflow_id', sa.String(length=120), nullable=False),
    sa.Column('version', sa.Integer(), nullable=False),
    sa.Column('name', sa.String(length=200), nullable=False),
    sa.Column('description', sa.Text(), nullable=True),
    sa.Column('definition', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('definition_hash', sa.String(length=64), nullable=False),
    sa.Column('timeout_seconds', sa.Integer(), nullable=True),
    sa.Column('created_by', sa.UUID(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('tenant_id', 'workflow_id', 'version', name='uq_definition_version')
    )
    op.create_index(op.f('ix_workflow_definitions_tenant_id'), 'workflow_definitions', ['tenant_id'], unique=False)
    op.create_index(op.f('ix_workflow_definitions_workflow_id'), 'workflow_definitions', ['workflow_id'], unique=False)
    op.create_table('sessions',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('user_id', sa.UUID(), nullable=False),
    sa.Column('token_hash', sa.String(length=64), nullable=False),
    sa.Column('expires_at', sa.DateTime(timezone=True), nullable=False),
    sa.Column('revoked_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_sessions_tenant_id'), 'sessions', ['tenant_id'], unique=False)
    op.create_index(op.f('ix_sessions_token_hash'), 'sessions', ['token_hash'], unique=True)
    op.create_index(op.f('ix_sessions_user_id'), 'sessions', ['user_id'], unique=False)
    op.create_table('workflow_runs',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('definition_id', sa.UUID(), nullable=False),
    sa.Column('workflow_id', sa.String(length=120), nullable=False),
    sa.Column('version', sa.Integer(), nullable=False),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('input', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('output', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('error', sa.Text(), nullable=True),
    sa.Column('idempotency_key', sa.String(length=200), nullable=True),
    sa.Column('cancel_requested', sa.Boolean(), nullable=False),
    sa.Column('deadline_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('started_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('finished_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['definition_id'], ['workflow_definitions.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('tenant_id', 'idempotency_key', name='uq_run_tenant_idempotency')
    )
    op.create_index('ix_runs_claim', 'workflow_runs', ['tenant_id', 'status', 'created_at'], unique=False)
    op.create_index(op.f('ix_workflow_runs_status'), 'workflow_runs', ['status'], unique=False)
    op.create_index(op.f('ix_workflow_runs_tenant_id'), 'workflow_runs', ['tenant_id'], unique=False)
    op.create_index(op.f('ix_workflow_runs_workflow_id'), 'workflow_runs', ['workflow_id'], unique=False)
    op.create_table('activity_runs',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('run_id', sa.UUID(), nullable=False),
    sa.Column('activity_id', sa.String(length=120), nullable=False),
    sa.Column('activity_type', sa.String(length=120), nullable=False),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('attempt', sa.Integer(), nullable=False),
    sa.Column('max_attempts', sa.Integer(), nullable=False),
    sa.Column('timeout_seconds', sa.Integer(), nullable=False),
    sa.Column('retry_policy', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('depends_on', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('input', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('output', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('error', sa.Text(), nullable=True),
    sa.Column('error_code', sa.String(length=80), nullable=True),
    sa.Column('worker_id', sa.String(length=80), nullable=True),
    sa.Column('fencing_token', sa.BigInteger(), nullable=False),
    sa.Column('lease_expires_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('next_attempt_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('started_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('finished_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['run_id'], ['workflow_runs.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('run_id', 'activity_id', name='uq_activity_per_run')
    )
    op.create_index('ix_activities_claim', 'activity_runs', ['status', 'next_attempt_at', 'lease_expires_at'], unique=False)
    op.create_index('ix_activities_tenant_status', 'activity_runs', ['tenant_id', 'status'], unique=False)
    op.create_index(op.f('ix_activity_runs_run_id'), 'activity_runs', ['run_id'], unique=False)
    op.create_index(op.f('ix_activity_runs_status'), 'activity_runs', ['status'], unique=False)
    op.create_index(op.f('ix_activity_runs_tenant_id'), 'activity_runs', ['tenant_id'], unique=False)
    op.create_index(op.f('ix_activity_runs_worker_id'), 'activity_runs', ['worker_id'], unique=False)
    op.create_table('execution_events',
    sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('run_id', sa.UUID(), nullable=False),
    sa.Column('activity_id', sa.String(length=120), nullable=True),
    sa.Column('event_type', sa.String(length=60), nullable=False),
    sa.Column('from_status', sa.String(length=20), nullable=True),
    sa.Column('to_status', sa.String(length=20), nullable=True),
    sa.Column('actor', sa.String(length=80), nullable=False),
    sa.Column('worker_id', sa.String(length=80), nullable=True),
    sa.Column('message', sa.Text(), nullable=True),
    sa.Column('payload', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['run_id'], ['workflow_runs.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_events_run_created', 'execution_events', ['run_id', 'created_at'], unique=False)
    op.create_index(op.f('ix_execution_events_run_id'), 'execution_events', ['run_id'], unique=False)
    op.create_index(op.f('ix_execution_events_tenant_id'), 'execution_events', ['tenant_id'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_execution_events_tenant_id'), table_name='execution_events')
    op.drop_index(op.f('ix_execution_events_run_id'), table_name='execution_events')
    op.drop_index('ix_events_run_created', table_name='execution_events')
    op.drop_table('execution_events')
    op.drop_index(op.f('ix_activity_runs_worker_id'), table_name='activity_runs')
    op.drop_index(op.f('ix_activity_runs_tenant_id'), table_name='activity_runs')
    op.drop_index(op.f('ix_activity_runs_status'), table_name='activity_runs')
    op.drop_index(op.f('ix_activity_runs_run_id'), table_name='activity_runs')
    op.drop_index('ix_activities_tenant_status', table_name='activity_runs')
    op.drop_index('ix_activities_claim', table_name='activity_runs')
    op.drop_table('activity_runs')
    op.drop_index(op.f('ix_workflow_runs_workflow_id'), table_name='workflow_runs')
    op.drop_index(op.f('ix_workflow_runs_tenant_id'), table_name='workflow_runs')
    op.drop_index(op.f('ix_workflow_runs_status'), table_name='workflow_runs')
    op.drop_index('ix_runs_claim', table_name='workflow_runs')
    op.drop_table('workflow_runs')
    op.drop_index(op.f('ix_sessions_user_id'), table_name='sessions')
    op.drop_index(op.f('ix_sessions_token_hash'), table_name='sessions')
    op.drop_index(op.f('ix_sessions_tenant_id'), table_name='sessions')
    op.drop_table('sessions')
    op.drop_index(op.f('ix_workflow_definitions_workflow_id'), table_name='workflow_definitions')
    op.drop_index(op.f('ix_workflow_definitions_tenant_id'), table_name='workflow_definitions')
    op.drop_table('workflow_definitions')
    op.drop_index(op.f('ix_users_tenant_id'), table_name='users')
    op.drop_table('users')
    op.drop_index('ix_outbox_pending', table_name='outbox_events')
    op.drop_index(op.f('ix_outbox_events_tenant_id'), table_name='outbox_events')
    op.drop_index(op.f('ix_outbox_events_status'), table_name='outbox_events')
    op.drop_index(op.f('ix_outbox_events_aggregate_id'), table_name='outbox_events')
    op.drop_table('outbox_events')
    op.drop_index(op.f('ix_api_keys_tenant_id'), table_name='api_keys')
    op.drop_index(op.f('ix_api_keys_key_hash'), table_name='api_keys')
    op.drop_table('api_keys')
    op.drop_index(op.f('ix_workers_tenant_id'), table_name='workers')
    op.drop_table('workers')
    op.drop_index(op.f('ix_tenants_slug'), table_name='tenants')
    op.drop_table('tenants')
    # ### end Alembic commands ###
```

## alembic/versions/c08f1d602e06_oidc_mfa_platform_notifications.py

```py
"""oidc_mfa_platform_notifications

Revision ID: c08f1d602e06
Revises: 5005c75f77e9
Create Date: 2026-12-12 15:51:37.485876+00:00
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = 'c08f1d602e06'
down_revision: str | None = '5005c75f77e9'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('oidc_states',
    sa.Column('state', sa.String(length=64), nullable=False),
    sa.Column('tenant_slug', sa.String(length=80), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('expires_at', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('state')
    )
    op.create_table('notification_channels',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('name', sa.String(length=120), nullable=False),
    sa.Column('kind', sa.String(length=20), nullable=False),
    sa.Column('target', sa.String(length=500), nullable=False),
    sa.Column('secret', sa.String(length=500), nullable=True),
    sa.Column('events', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('enabled', sa.Boolean(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_notification_channels_tenant_id'), 'notification_channels', ['tenant_id'], unique=False)
    op.create_table('mfa_tickets',
    sa.Column('token_hash', sa.String(length=64), nullable=False),
    sa.Column('user_id', sa.UUID(), nullable=False),
    sa.Column('expires_at', sa.DateTime(timezone=True), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('token_hash')
    )
    op.create_index(op.f('ix_mfa_tickets_user_id'), 'mfa_tickets', ['user_id'], unique=False)
    op.create_table('user_totps',
    sa.Column('user_id', sa.UUID(), nullable=False),
    sa.Column('secret_encrypted', sa.Text(), nullable=False),
    sa.Column('enabled', sa.Boolean(), nullable=False),
    sa.Column('confirmed_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('user_id')
    )
    op.add_column('tenants', sa.Column('suspended_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('users', sa.Column('is_platform_admin', sa.Boolean(), server_default='false', nullable=False))
    # ### end Alembic commands ###


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('users', 'is_platform_admin')
    op.drop_column('tenants', 'suspended_at')
    op.drop_table('user_totps')
    op.drop_index(op.f('ix_mfa_tickets_user_id'), table_name='mfa_tickets')
    op.drop_table('mfa_tickets')
    op.drop_index(op.f('ix_notification_channels_tenant_id'), table_name='notification_channels')
    op.drop_table('notification_channels')
    op.drop_table('oidc_states')
    # ### end Alembic commands ###
```

## alembic/versions/c949f4f6de44_oidc_identity_and_pkce.py

```py
"""oidc_identity_and_pkce

Revision ID: c949f4f6de44
Revises: c08f1d602e06
Create Date: 2026-12-12 18:16:20.235813+00:00
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = 'c949f4f6de44'
down_revision: str | None = 'c08f1d602e06'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('oidc_states', sa.Column('code_verifier', sa.String(length=128), nullable=True))
    op.add_column('oidc_states', sa.Column('nonce', sa.String(length=64), nullable=True))
    op.add_column('users', sa.Column('oidc_issuer', sa.String(length=500), nullable=True))
    op.add_column('users', sa.Column('oidc_subject', sa.String(length=255), nullable=True))
    op.create_unique_constraint('uq_users_oidc_identity', 'users', ['oidc_issuer', 'oidc_subject'])
    # ### end Alembic commands ###


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_constraint('uq_users_oidc_identity', 'users', type_='unique')
    op.drop_column('users', 'oidc_subject')
    op.drop_column('users', 'oidc_issuer')
    op.drop_column('oidc_states', 'nonce')
    op.drop_column('oidc_states', 'code_verifier')
    # ### end Alembic commands ###
```

## alembic/versions/e6094dd17620_schedules_and_rate_limits.py

```py
"""schedules_and_rate_limits

Revision ID: e6094dd17620
Revises: 949b8cf7601c
Create Date: 2026-12-12 13:49:14.945425+00:00
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = 'e6094dd17620'
down_revision: str | None = '949b8cf7601c'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('rate_limit_buckets',
    sa.Column('bucket_key', sa.String(length=32), nullable=False),
    sa.Column('window_start', sa.DateTime(timezone=True), nullable=False),
    sa.Column('count', sa.Integer(), nullable=False),
    sa.PrimaryKeyConstraint('bucket_key', 'window_start')
    )
    op.create_table('schedules',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('workflow_id', sa.String(length=120), nullable=False),
    sa.Column('version', sa.Integer(), nullable=True),
    sa.Column('cron_expression', sa.String(length=120), nullable=False),
    sa.Column('input', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('enabled', sa.Boolean(), nullable=False),
    sa.Column('next_run_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('last_run_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('last_run_id', sa.UUID(), nullable=True),
    sa.Column('last_error', sa.Text(), nullable=True),
    sa.Column('created_by', sa.UUID(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_schedules_due', 'schedules', ['enabled', 'next_run_at'], unique=False)
    op.create_index(op.f('ix_schedules_enabled'), 'schedules', ['enabled'], unique=False)
    op.create_index(op.f('ix_schedules_next_run_at'), 'schedules', ['next_run_at'], unique=False)
    op.create_index(op.f('ix_schedules_tenant_id'), 'schedules', ['tenant_id'], unique=False)
    op.create_index(op.f('ix_schedules_workflow_id'), 'schedules', ['workflow_id'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_schedules_workflow_id'), table_name='schedules')
    op.drop_index(op.f('ix_schedules_tenant_id'), table_name='schedules')
    op.drop_index(op.f('ix_schedules_next_run_at'), table_name='schedules')
    op.drop_index(op.f('ix_schedules_enabled'), table_name='schedules')
    op.drop_index('ix_schedules_due', table_name='schedules')
    op.drop_table('schedules')
    op.drop_table('rate_limit_buckets')
    # ### end Alembic commands ###
```

## alembic.ini

```ini
[alembic]
script_location = alembic
prepend_sys_path = src
timezone = UTC

[post_write_hooks]

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatters]
keys = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S

[logger_root]
level = WARN
handlers = console
qualname =

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic
```

## ARCHITECTURE.md

```markdown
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
```

## CHANGELOG.md

```markdown
# Changelog

All notable changes to Latch are documented here. SemVer-ish versioning:
minor releases add features with backward-compatible APIs; the browser auth
transport change in 1.4.0 is the one deliberate contract change (see below).

## [1.4.0] — Identity & network hardening

### Security (breaking for browser clients only)
- Browser authentication is now **cookie-only**: login/bootstrap/MFA-verify
  set an HttpOnly `latch_session` cookie and return **no bearer token** in
  JSON. JWT-style token storage in `localStorage` is gone from the frontend.
- Machine clients (SDK/CLI) use the new explicit contract:
  `POST /api/v1/auth/token` returns a bearer `access_token` for API calls.
  Python and TypeScript SDK `login()` methods now use it.
- CSRF: cookie-authenticated mutations require the `X-CSRF-Token`
  double-submit header; Bearer-authenticated requests are exempt.
- Production startup **fails closed** on unsafe config (insecure cookie
  settings, wildcard CORS, non-HTTPS OIDC issuer).
- OIDC: PKCE S256, nonce, one-time state, JWKS RS256 ID-token verification
  (iss/aud/exp/nonce/azp), stable `(issuer, subject)` identity mapping,
  verified-email linking removed (no email-based account attachment).
- Outbound webhooks/notifications go through a pinned-IP connector
  (`latch/httpsec.py`): single resolution, validated IPs, TLS SNI/hostname
  verification preserved, no redirect following, bounded responses,
  metadata/link-local always blocked. Envelopes carry a stable event `id`
  + `timestamp` for receiver-side deduplication; signing secrets support
  comma-separated rotation (first secret signs).
- Fixed: 204 responses used `JSONResponse(content=None)` ("null" body),
  which made uvicorn abort mid-stream and silently roll back transactions
  after the client saw success. All 204s now use empty `Response`.

### Added
- TOTP MFA (enroll from Settings; Fernet-encrypted secrets), OIDC SSO,
  platform super-admin tenant management (create/suspend/quotas),
  approvals inbox, notification channels (webhook/Slack/email),
  per-tenant quotas, version compare/rollback, signal timeouts,
  Prometheus `/metrics`, OpenTelemetry OTLP exporters, clean-install
  verification script, systemd/Windows deployment packaging.

### Changed
- `api.py` refactored: serializers/schemas/OIDC/httpsec/TOTP extracted to
  modules; public API and SDK surface preserved except the browser auth
  transport described above.

## [1.3.0] — Enterprise design system release
Slate/Blue token redesign (light `#F8FAFC`/`#2563EB`, designed dark palette),
full-width layout, semantic status tints; canvas workflow editor introduced
in 1.2.0 line. See git history.

## [1.2.0] — Canvas editor & identity features
Visual DAG editor, approvals inbox, TypeScript SDK, OIDC+MFA (initial),
platform tenants, notifications, real provider clients in the example.

## [1.1.0] — Production feature set
Schedules, signals, signed webhook outbox, retention, DB-backed rate
limiting, Prometheus metrics, CI backup drill.

## [1.0.0] — Initial production release
Durable PostgreSQL workflow engine: leases/fencing, retries/dead-letter,
transactional outbox, tenant isolation, FastAPI + workers + React UI,
Python SDK + CLI, Alembic migrations, failure-injection/load/backup drills.
```

## DECISIONS/0001-postgres-only-state.md

```markdown
# ADR 0001: PostgreSQL is the only stateful dependency

Status: Accepted

## Context

Latch needs a durable queue, leases, run state, events, and transactional
outbox. Adding Redis/Kafka would add operational burden and a second source
of truth.

## Decision

Store everything in PostgreSQL. Claim work with
`SELECT … FOR UPDATE SKIP LOCKED`; use database time for leases/deadlines;
write events and outbox rows in the same transactions as state changes.

## Consequences

One backup/restore story, strong transactional guarantees, simple local dev.
PostgreSQL becomes the scaling bottleneck to monitor; if queue throughput
outgrows a single primary, revisit with measurements (see ARCHITECTURE.md).
```

## DECISIONS/0002-at-least-once-semantics.md

```markdown
# ADR 0002: At-least-once delivery; exactly-once state recording

Status: Accepted

## Context

A worker can die after performing an external side effect but before
recording completion. No engine can guarantee exactly-once external effects
without cooperation from the external system.

## Decision

Document and implement **at-least-once** task delivery. Latch guarantees
that in-database state transitions are recorded exactly once per successful
fencing-checked write. Handlers with external effects must be idempotent
(the SDK/docs state this plainly; idempotency keys on run creation prevent
duplicate *submissions*, not duplicate handler executions after crashes).

## Consequences

Honest semantics developers can build on; failure-injection tests model the
kill-after-effect window explicitly via leases/fencing.
```

## DECISIONS/0003-fencing-tokens.md

```markdown
# ADR 0003: Fencing tokens + DB-time leases protect against stale workers

Status: Accepted

## Context

With lease-based claiming, a paused worker (GC pause, partition, slow
handler) may resume after its lease expired and another worker claimed the
same activity. Without protection it could overwrite newer state.

## Decision

Every claim increments a per-activity `fencing_token`. Heartbeats,
completions, and failures must present (worker_id, fencing_token) matching
the current row **and** an unexpired lease, evaluated against PostgreSQL
`now()`. Manual retry also bumps the token.

## Consequences

Stale writes are rejected (`lease_lost`) even if the stale worker's clocks
are wrong. The cost is one integer column and guarded updates; verified by
`test_lease_expiry_and_fencing_reject_stale_worker`.
```

## deploy/install.sh

```bash
#!/usr/bin/env bash
# Latch Linux installer (Debian/Ubuntu-style, systemd).
# Usage (from the repository root, as root or with sudo):
#   sudo bash deploy/install.sh
# Environment overrides: APP_DIR (default /opt/latch), SERVICE_USER (default latch)
set -euo pipefail

APP_DIR="${APP_DIR:-/opt/latch}"
SERVICE_USER="${SERVICE_USER:-latch}"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ "$(id -u)" -ne 0 ]]; then
  echo "Please run with sudo/root." >&2
  exit 1
fi

command -v python3.12 >/dev/null 2>&1 || command -v python3 >/dev/null 2>&1 || {
  echo "Python 3.11+ is required but was not found." >&2
  exit 1
}
PYTHON_BIN="$(command -v python3.12 || command -v python3)"

if ! id -u "${SERVICE_USER}" >/dev/null 2>&1; then
  useradd --system --create-home --home-dir "${APP_DIR}" --shell /usr/sbin/nologin "${SERVICE_USER}"
fi

mkdir -p "${APP_DIR}"
cp -a "${SRC_DIR}/src" "${SRC_DIR}/alembic" "${SRC_DIR}/alembic.ini" \
      "${SRC_DIR}/pyproject.toml" "${SRC_DIR}/README.md" "${APP_DIR}/" 2>/dev/null || true
cp -a "${SRC_DIR}"/*.md "${APP_DIR}/" 2>/dev/null || true

if [[ ! -d "${APP_DIR}/.venv" ]]; then
  "${PYTHON_BIN}" -m venv "${APP_DIR}/.venv"
fi
"${APP_DIR}/.venv/bin/pip" install --upgrade pip
"${APP_DIR}/.venv/bin/pip" install "${APP_DIR}"

if [[ ! -f "${APP_DIR}/.env" ]]; then
  cp "${SRC_DIR}/.env.example" "${APP_DIR}/.env"
  echo "WARNING: created ${APP_DIR}/.env from the example — edit DATABASE_URL and secrets before starting." >&2
fi
chown -R "${SERVICE_USER}:${SERVICE_USER}" "${APP_DIR}"

set -a
# shellcheck disable=SC1090
source "${APP_DIR}/.env"
set +a
(cd "${APP_DIR}" && .venv/bin/alembic upgrade head)

if command -v systemctl >/dev/null 2>&1; then
  cp "${SRC_DIR}/deploy/systemd/latch-api.service" /etc/systemd/system/
  cp "${SRC_DIR}/deploy/systemd/latch-worker.service" /etc/systemd/system/
  systemctl daemon-reload
  systemctl enable --now latch-api latch-worker
  echo "Latch API and worker are enabled and running."
else
  echo "systemctl not found — start manually: ${APP_DIR}/.venv/bin/latch-server && ${APP_DIR}/.venv/bin/latch-worker"
fi

echo "Done. API: http://<host>:8000/health/ready  |  Web UI: build web/ and serve web/dist (see README)."
```

## deploy/systemd/latch-api.service

```service
[Unit]
Description=Latch API (durable workflow engine)
After=network-online.target postgresql.service
Wants=network-online.target

[Service]
Type=simple
User=latch
Group=latch
WorkingDirectory=/opt/latch
EnvironmentFile=/opt/latch/.env
ExecStart=/opt/latch/.venv/bin/latch-server
Restart=on-failure
RestartSec=3
NoNewPrivileges=true
ProtectSystem=full
ReadWritePaths=/opt/latch

[Install]
WantedBy=multi-user.target
```

## deploy/systemd/latch-worker.service

```service
[Unit]
Description=Latch Worker (durable workflow execution)
After=network-online.target postgresql.service latch-api.service
Wants=network-online.target

[Service]
Type=simple
User=latch
Group=latch
WorkingDirectory=/opt/latch
EnvironmentFile=/opt/latch/.env
ExecStart=/opt/latch/.venv/bin/latch-worker
Restart=on-failure
RestartSec=3
NoNewPrivileges=true
ProtectSystem=full
ReadWritePaths=/opt/latch

[Install]
WantedBy=multi-user.target
```

## deploy/windows/install-service.ps1

```powershell
#Requires -Version 5.1
<#
.SYNOPSIS
  Installs Latch API + worker as Windows scheduled tasks (run at startup).
.DESCRIPTION
  Uses Task Scheduler instead of a native service because the console
  entry points are not Win32 services. Tasks run whether or not a user
  is signed in when using -RunLevel Highest from an elevated shell.
.PARAMETER DatabaseUrl
  PostgreSQL connection URL for the API and worker.
.PARAMETER Port
  API port (default 8000).
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File deploy\windows\install-service.ps1 -DatabaseUrl "postgresql+psycopg://latch:pw@localhost:5432/latch"
#>
param(
  [Parameter(Mandatory = $true)][string]$DatabaseUrl,
  [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$ServerExe = Join-Path $Root ".venv\Scripts\latch-server.exe"
$WorkerExe = Join-Path $Root ".venv\Scripts\latch-worker.exe"

foreach ($exe in @($ServerExe, $WorkerExe)) {
  if (-not (Test-Path $exe)) {
    throw "Missing $exe - run: python -m venv .venv; .\.venv\Scripts\python -m pip install ."
  }
}

$envLine = "set DATABASE_URL=$DatabaseUrl&& set LATCH_PORT=$Port&& "
$apiCmd = "cmd.exe /c `"$envLine`"$ServerExe`""
$workerCmd = "cmd.exe /c `"$envLine`"$WorkerExe`""

schtasks.exe /Create /F /SC ONSTART /TN "LatchAPI" /TR $apiCmd /RL HIGHEST | Out-Null
schtasks.exe /Create /F /SC ONSTART /TN "LatchWorker" /TR $workerCmd /RL HIGHEST | Out-Null

schtasks.exe /Run /TN "LatchAPI" | Out-Null
schtasks.exe /Run /TN "LatchWorker" | Out-Null

Write-Host "Latch API and worker scheduled (LatchAPI, LatchWorker) and started."
Write-Host "Health check: http://localhost:$Port/health/ready"
Write-Host "Stop with: schtasks /End /TN LatchAPI; schtasks /End /TN LatchWorker"
```

## examples/demo.py

```py
"""End-to-end demo against a running API + worker.

Usage:
  1. Start API:   latch-server
  2. Start worker: python examples/sample_worker.py
  3. Run:         python examples/demo.py

Bootstraps a tenant if the server is empty, defines a workflow, starts a
run with an idempotency key, and polls until completion.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from latch_sdk import LatchClient, LatchError  # noqa: E402

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"


def main() -> int:
    client = LatchClient(BASE)
    try:
        health = client.health()
        print("health:", health)
        try:
            boot = client.bootstrap("Demo Corp", "demo-corp", "admin@demo.test", "demo-password-1")
            print("bootstrapped tenant:", boot["tenant"]["slug"])
            # Bootstrap is a browser-style flow (cookie); machine clients
            # obtain a bearer token explicitly via the token endpoint.
        except LatchError as exc:
            if exc.code != "BOOTSTRAP_CLOSED":
                raise
            print("logged in to existing tenant")
        login = client.login("demo-corp", "admin@demo.test", "demo-password-1")
        client.set_token(login["access_token"])

        definition = client.create_definition(
            "greet-and-shout",
            "Greet and shout",
            activities=[
                {"id": "greet", "type": "greet", "input": {"name": "latch"}},
                {"id": "shout", "type": "upper", "input": {"text": "done"}, "depends_on": ["greet"]},
                {"id": "pause", "type": "sleep", "input": {"seconds": 0.2}, "depends_on": ["shout"]},
            ],
        )
        print(f"definition v{definition['version']} created")

        run = client.start_run("greet-and-shout", idempotency_key="demo-run-1")
        print("run started:", run["id"], run["status"])
        again = client.start_run("greet-and-shout", idempotency_key="demo-run-1")
        assert again["id"] == run["id"], "idempotent duplicate must return same run"

        finished = client.wait_for_run(run["id"], timeout_seconds=120)
        print("run finished:", finished["status"])
        print("output:", finished["output"])
        print("events:", len(client.run_events(run["id"])))
        return 0 if finished["status"] == "COMPLETED" else 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
```

## examples/ecommerce_fulfilment.py

```py
"""Realistic company example: e-commerce order fulfilment on Latch.

Scenario — "Acme Store" (an online shop) processes order #1001:

    validate_order ──► reserve_inventory ──► charge_payment ──► pack_order
                                                              └─► schedule_shipment ──► send_confirmation

Activities run on a dedicated worker (this file's `--worker` mode) whose
handlers call *simulated* external systems (payment gateway, warehouse,
carrier). In a real deployment those handler bodies call Stripe/the WMS/
the carrier API — the Latch workflow definition, retries, leases and
idempotency stay exactly the same. Note `charge_payment`: it fails
transiently on attempt 1 (gateway timeout) and succeeds on attempt 2, and
it deduplicates by an idempotency key derived from the run — this is the
pattern that makes at-least-once delivery safe for payments.

Run it (API + PostgreSQL must be up; defaults match the dev services):
    python examples/ecommerce_fulfilment.py

Env: LATCH_URL (default http://127.0.0.1:8010), DATABASE_URL (worker),
     LATCH_TENANT_SLUG / LATCH_EMAIL / LATCH_PASSWORD (default: the local
     `mohamed` tenant created during development).

Worker-pool note: workers must register every activity type they might
claim (an unregistered type fails permanently as UNKNOWN_HANDLER). Run this
example with only its own worker claiming `shop.*` — e.g. stop other global
workers first, or scope this worker with LATCH_TENANT_ID (done for you here)
and keep other workers tenant-scoped to other tenants.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


# ---------------------------------------------------------------------------
# Worker mode: python examples/ecommerce_fulfilment.py --worker
# ---------------------------------------------------------------------------

if "--worker" in sys.argv:
    import asyncio

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from integrations import CarrierClient, StripePaymentClient, WarehouseClient

    from latch.domain import PermanentError, TransientError
    from latch.worker import build_default_worker

    _payment_ledger: dict[str, dict] = {}  # stands in for the gateway's idempotency store

    # Real provider clients when configured via env; otherwise simulated.
    _stripe = (
        StripePaymentClient(
            os.environ.get("STRIPE_API_URL", "https://api.stripe.com"),
            os.environ["STRIPE_SECRET_KEY"],
        )
        if os.environ.get("STRIPE_SECRET_KEY")
        else None
    )
    _warehouse = (
        WarehouseClient(os.environ["WAREHOUSE_API_URL"], os.environ["WAREHOUSE_API_KEY"])
        if os.environ.get("WAREHOUSE_API_URL") and os.environ.get("WAREHOUSE_API_KEY")
        else None
    )
    _carrier = (
        CarrierClient(os.environ["CARRIER_API_URL"], os.environ["CARRIER_API_KEY"])
        if os.environ.get("CARRIER_API_URL") and os.environ.get("CARRIER_API_KEY")
        else None
    )

    async def validate_order(input_data, ctx):
        order = input_data.get("_run_input", {})
        items = order.get("items") or []
        total = order.get("total_cents", 0)
        if not items or total <= 0:
            raise PermanentError("order has no items or a non-positive total")
        return {
            "order_id": order.get("order_id"),
            "customer_email": order.get("customer_email"),
            "item_count": len(items),
            "total_cents": total,
        }

    async def reserve_inventory(input_data, ctx):
        validated = input_data.get("_dependencies", {}).get("validate_order", {})
        items = input_data.get("_run_input", {}).get("items", [])
        if _warehouse is not None:
            for item in items:
                if not await _warehouse.check_stock(item.get("sku", "")):
                    raise PermanentError(f"sku {item.get('sku')} is out of stock")
            return await _warehouse.reserve(order_id=validated.get("order_id"), items=items)
        for item in items:  # simulated warehouse stock check
            if item.get("sku") == "OUT-OF-STOCK":
                raise PermanentError(f"sku {item['sku']} is out of stock")
        return {
            "reservation_id": f"RSV-{validated.get('order_id')}",
            "warehouse": "EU-CENTRAL-1",
            "order_id": validated.get("order_id"),
        }

    async def charge_payment(input_data, ctx):
        # Idempotency: the gateway keys charges on our key, so a redelivery
        # after a crash returns the original charge instead of double-charging.
        key = f"{ctx.run_id}:charge_payment"
        if _stripe is not None:
            return await _stripe.charge(
                amount_cents=int(input_data.get("amount_cents", 0)),
                currency="USD",
                idempotency_key=key,
                description=f"Acme Store order {input_data.get('_run_input', {}).get('order_id')}",
            )
        if key in _payment_ledger:
            return _payment_ledger[key]
        if ctx.attempt == 1:
            raise TransientError("payment gateway timeout (simulated)")
        charge = {
            "charge_id": f"ch_{ctx.run_id.hex[:12]}",
            "status": "paid",
            "amount_cents": input_data.get("amount_cents"),
            "currency": "USD",
        }
        _payment_ledger[key] = charge
        return charge

    async def pack_order(input_data, ctx):
        return {"parcel_id": f"PARCEL-{ctx.run_id.hex[:8]}", "weight_kg": 1.8}

    async def schedule_shipment(input_data, ctx):
        if _carrier is not None:
            deps = input_data.get("_dependencies", {})
            parcel_id = deps.get("pack_order", {}).get("parcel_id")
            order_id = input_data.get("_run_input", {}).get("order_id")
            return await _carrier.create_shipment(order_id=order_id, parcel_id=parcel_id)
        await asyncio.sleep(0.2)  # simulated carrier API latency
        return {"tracking_code": f"TRK-{ctx.run_id.hex[:10]}", "carrier": "DHL"}

    async def send_confirmation(input_data, ctx):
        order = input_data.get("_run_input", {})
        deps = input_data.get("_dependencies", {})
        return {
            "channel": "email",
            "to": order.get("customer_email"),
            "subject": f"Order {order.get('order_id')} shipped",
            "tracking_code": deps.get("schedule_shipment", {}).get("tracking_code"),
        }

    def _worker_main() -> None:
        worker = build_default_worker()
        for name, fn in {
            "shop.validate_order": validate_order,
            "shop.reserve_inventory": reserve_inventory,
            "shop.charge_payment": charge_payment,
            "shop.pack_order": pack_order,
            "shop.schedule_shipment": schedule_shipment,
            "shop.send_confirmation": send_confirmation,
        }.items():
            worker.registry.register(name, fn)
        asyncio.run(worker.run_forever())


# ---------------------------------------------------------------------------
# Client mode: define the workflow, start the order run, watch it complete
# ---------------------------------------------------------------------------

WORKFLOW = {
    "workflow_id": "order-fulfilment",
    "name": "Acme Store — order fulfilment",
    "timeout_seconds": 3600,
    "activities": [
        {"id": "validate_order", "type": "shop.validate_order"},
        {
            "id": "reserve_inventory",
            "type": "shop.reserve_inventory",
            "depends_on": ["validate_order"],
        },
        {
            "id": "charge_payment",
            "type": "shop.charge_payment",
            "depends_on": ["reserve_inventory"],
            "input": {"amount_cents": 25999},
            "max_attempts": 3,
            "retry": {"initial_delay_seconds": 0.5, "max_delay_seconds": 4, "multiplier": 2, "jitter": 0.1},
        },
        {"id": "pack_order", "type": "shop.pack_order", "depends_on": ["charge_payment"]},
        {
            "id": "schedule_shipment",
            "type": "shop.schedule_shipment",
            "depends_on": ["pack_order"],
        },
        {
            "id": "send_confirmation",
            "type": "shop.send_confirmation",
            "depends_on": ["schedule_shipment"],
        },
    ],
}

ORDER = {
    "order_id": "1001",
    "customer_email": "customer@example.com",
    "total_cents": 25999,
    "items": [
        {"sku": "KB-78", "qty": 1},
        {"sku": "MSE-42", "qty": 2},
    ],
}


def _client_main() -> int:
    from latch_sdk import LatchClient

    base = os.environ.get("LATCH_URL", "http://127.0.0.1:8010")
    slug = os.environ.get("LATCH_TENANT_SLUG", "mohamed")
    email = os.environ.get("LATCH_EMAIL", "crisxr40@gmail.com")
    password = os.environ.get("LATCH_PASSWORD", "LatchPass2026!")

    client = LatchClient(base)
    login = client.login(slug, email, password)
    tenant_id = login["tenant"]["id"]
    client.set_token(login["access_token"])
    print(f"signed in: tenant={login['tenant']['slug']} user={login['user']['email']}")

    env = {
        **os.environ,
        "DATABASE_URL": os.environ.get("DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"),
        "LATCH_TENANT_ID": tenant_id,
        "LATCH_LEASE_SECONDS": "10",
        "LATCH_HEARTBEAT_SECONDS": "3",
    }
    worker = subprocess.Popen(
        [sys.executable, str(Path(__file__).resolve()), "--worker"],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        time.sleep(3)  # worker registration/heartbeat
        definition = client.create_definition(**WORKFLOW)
        print(f"definition published: {definition['workflow_id']} v{definition['version']}")

        # Idempotent submission: re-running this script cannot double-charge.
        # (Override with LATCH_IDEMPOTENCY_KEY to submit a fresh order.)
        run = client.start_run(
            "order-fulfilment",
            version=definition["version"],
            input=ORDER,
            idempotency_key=os.environ.get("LATCH_IDEMPOTENCY_KEY", "acme-order-1001"),
        )
        print(f"run started: {run['id']} status={run['status']}")
        finished = client.wait_for_run(run["id"], timeout_seconds=180, poll_seconds=0.5)
        print(f"run finished: {finished['status']}")
        for activity_id, output in (finished["output"] or {}).items():
            print(f"  {activity_id}: {output}")
        events = client.run_events(run["id"])
        payment_attempts = [e for e in events if e["type"] == "activity.retry_scheduled"]
        print(f"timeline events: {len(events)} (payment retries scheduled: {len(payment_attempts)})")
        return 0 if finished["status"] == "COMPLETED" else 1
    finally:
        client.close()
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(worker.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        else:
            worker.kill()


if __name__ == "__main__":
    if "--worker" in sys.argv:
        _worker_main()
        raise SystemExit(0)
    raise SystemExit(_client_main())
```

## examples/integrations.py

```py
"""Real provider clients for the e-commerce example handlers.

These talk to actual HTTP APIs when configured via environment variables:

- Payments: Stripe-compatible ``POST /v1/charges`` with Bearer auth and an
  ``Idempotency-Key`` header (Stripe deduplicates retries on this key, which
  is what makes at-least-once worker delivery safe for charging cards).
  Set ``STRIPE_SECRET_KEY`` (and optionally ``STRIPE_API_URL``).
- Warehouse: ``POST /reservations`` + ``GET /stock/{sku}`` with a bearer API
  key. Set ``WAREHOUSE_API_URL`` + ``WAREHOUSE_API_KEY``.
- Carrier: ``POST /shipments`` with a bearer API key.
  Set ``CARRIER_API_URL`` + ``CARRIER_API_KEY``.

Without configuration the example handlers fall back to local simulated
behavior (same return shapes), so the example runs end-to-end anywhere.
Error mapping is deliberate: provider 4xx (except 429) = PermanentError,
429/5xx/network = TransientError (retry with backoff).
"""

from __future__ import annotations

from typing import Any

import httpx

from latch.domain import PermanentError, TransientError


def _map_status(action: str, resp: httpx.Response) -> None:
    if 200 <= resp.status_code < 300:
        return
    detail = resp.text[:300]
    if resp.status_code == 429 or resp.status_code >= 500:
        raise TransientError(f"{action} failed HTTP {resp.status_code}: {detail}")
    raise PermanentError(f"{action} rejected HTTP {resp.status_code}: {detail}")


class StripePaymentClient:
    """Minimal Stripe-compatible charges client (real API shape)."""

    def __init__(self, base_url: str, secret_key: str, transport: httpx.AsyncBaseTransport | None = None):
        self._base = base_url.rstrip("/")
        self._key = secret_key
        self._transport = transport

    async def charge(
        self, *, amount_cents: int, currency: str, idempotency_key: str, description: str = ""
    ) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.post(
                    "/v1/charges",
                    data={
                        "amount": amount_cents,
                        "currency": currency.lower(),
                        "description": description or "Latch order payment",
                    },
                    headers={
                        "Authorization": f"Bearer {self._key}",
                        "Idempotency-Key": idempotency_key,
                    },
                )
        except httpx.HTTPError as exc:
            raise TransientError(f"payment gateway unreachable: {exc}") from exc
        _map_status("charge", resp)
        payload = resp.json()
        return {
            "charge_id": payload.get("id"),
            "status": payload.get("status", "paid"),
            "amount_cents": amount_cents,
            "currency": currency.upper(),
        }


class WarehouseClient:
    def __init__(self, base_url: str, api_key: str, transport: httpx.AsyncBaseTransport | None = None):
        self._base = base_url.rstrip("/")
        self._key = api_key
        self._transport = transport

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._key}"}

    async def reserve(self, *, order_id: str, items: list[dict[str, Any]]) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.post(
                    "/reservations", json={"order_id": order_id, "items": items}, headers=self._headers()
                )
        except httpx.HTTPError as exc:
            raise TransientError(f"warehouse unreachable: {exc}") from exc
        _map_status("reserve", resp)
        payload = resp.json()
        return {
            "reservation_id": payload.get("reservation_id"),
            "warehouse": payload.get("warehouse", "EU-CENTRAL-1"),
            "order_id": order_id,
        }

    async def check_stock(self, sku: str) -> bool:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.get(f"/stock/{sku}", headers=self._headers())
        except httpx.HTTPError as exc:
            raise TransientError(f"warehouse unreachable: {exc}") from exc
        _map_status("check_stock", resp)
        return bool(resp.json().get("available"))


class CarrierClient:
    def __init__(self, base_url: str, api_key: str, transport: httpx.AsyncBaseTransport | None = None):
        self._base = base_url.rstrip("/")
        self._key = api_key
        self._transport = transport

    async def create_shipment(self, *, order_id: str, parcel_id: str) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.post(
                    "/shipments",
                    json={"order_id": order_id, "parcel_id": parcel_id},
                    headers={"Authorization": f"Bearer {self._key}"},
                )
        except httpx.HTTPError as exc:
            raise TransientError(f"carrier unreachable: {exc}") from exc
        _map_status("create_shipment", resp)
        payload = resp.json()
        return {
            "tracking_code": payload.get("tracking_code"),
            "carrier": payload.get("carrier", "DHL"),
        }
```

## examples/sample_worker.py

```py
"""Sample worker: built-in handlers plus a custom ``greet`` handler.

Run:  python examples/sample_worker.py
Env:  DATABASE_URL, LATCH_TENANT_ID (optional), LATCH_WORKER_CONCURRENCY.
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from latch.handlers import ActivityContext  # noqa: E402
from latch.worker import build_default_worker  # noqa: E402


async def greet(input_data, ctx: ActivityContext):
    name = input_data.get("name", "world")
    return {"greeting": f"hello, {name}"}


def main() -> None:
    worker = build_default_worker()
    worker.registry.register("greet", greet)
    asyncio.run(worker.run_forever())


if __name__ == "__main__":
    main()
```

## FINAL_AUDIT.md

```markdown
# Latch — Final Security & Architecture Audit

Date: 2026-12-12 · Baseline commit: `6ee7cf9` · Auditor role: independent principal security/distributed-systems review (pre-remediation snapshot; remediation tracked in `FINAL_RELEASE_REPORT.md`).

## Verified strengths (keep)

- Engine correctness core (`src/latch/engine.py`, `domain.py`): SKIP LOCKED claiming, DB-time leases, fencing tokens on every write, transactional outbox, idempotency unique constraints, reconciler recovery. Covered by integration tests incl. concurrent claiming, lease-expiry/fencing rejection, kill-and-recover subprocess test.
- Tenant isolation: every tenant-owned query scoped by principal `tenant_id`; cross-tenant IDs → 404; adversarial tests exist.
- Credential storage: PBKDF2-600k passwords, SHA-256 hashed sessions/API keys, redacted structured logs.
- Migrations: 4 revisions, up/down/up verified; new changes must add revisions, never edit applied ones.
- CI: backend (lint/type/migrations/tests/audit/backup drill) + frontend + TS SDK build — green at baseline.

## Confirmed defects (prioritized)

### CRITICAL — browser session token in localStorage + OIDC URL token
- `web/src/api.ts`: `getToken()/setToken()` persist the bearer session token in `localStorage` (`latch_token`); any XSS reads it. `web/src/auth.tsx`, `web/src/pages/Login.tsx` depend on it.
- `web/src/App.tsx` `AuthCallbackPage` + `src/latch/api.py` OIDC callback: session token transported in redirect **query string** (browser history, logs, Referer).
- No CSRF protection exists because auth is header-based.

### HIGH — OIDC flow incomplete
`src/latch/api.py` §OIDC (pre-fix): no PKCE, no `nonce`, no ID-token signature/issuer/audience/expiry validation (userinfo trusted blindly), account association by unverified email (account-takeover risk if the IdP asserts unverified emails), no stable `(issuer, sub)` mapping, discovery cached forever without rotation handling, no production HTTPS-issuer requirement.

### HIGH — production config guardrails missing
No startup refusal of unsafe production defaults (wildcard CORS origins, missing secrets only warned per-feature).

### MEDIUM — webhook/notification SSRF surface
Tenant admins can configure arbitrary webhook/Slack targets (`src/latch/api.py` notifications, global webhook env). A tenant admin could aim deliveries at link-local/cloud-metadata addresses. Needs private-IP blocking by default.

### MEDIUM — missing adversarial/contract coverage
No tests for: worker impersonation (forged worker_id completion), cross-tenant retry/schedule patch (partially covered), transaction rollback of claims, effect-once-after-crash handler pattern, SDK retry behavior, DB-backed rate-limit under real HTTP, cookie/CSRF behavior (feature did not exist).

### MEDIUM — oversized modules
`src/latch/api.py` (~1600 lines, all routers inline in one factory), `web/src/pages/Definitions.tsx` (~740 lines). Extraction candidates: serializers/schemas, OIDC service, canvas component.

### LOW — documentation inconsistencies
- `SECURITY.md` “known limitations” still described aspects superseded by DB-backed rate limiting (partially fixed previously).
- No `CHANGELOG.md`, no `LICENSE` file (pyproject declares MIT).
- Test counts in docs drift between files.

## Architectural risks (accepted, documented)

- At-least-once delivery: external side effects require handler idempotency (documented honestly in ARCHITECTURE/DECISIONS).
- Outbox webhook delivery holds row locks during HTTP calls (bounded timeout, documented).
- Rate limiter fails open on DB errors (availability over strictness, logged).
- Single PostgreSQL primary is the scaling ceiling (measured; documented).

## Production limitations at baseline

- Browser auth pattern (above) is the release blocker.
- No TLS termination in-repo (reverse proxy required, documented).
- Docker packaging intentionally absent (native only, per owner instruction) — Docker Compose verification is **BLOCKED** in this environment (no Docker available).

## Remediation plan (this release)

1. HttpOnly+Secure+SameSite session cookies; JS-readable CSRF double-submit cookie; Bearer auth retained for SDK/CLI. Remove all frontend token storage and URL-token callback. (§2)
2. OIDC hardening: PKCE S256, nonce, one-time expiring state, strict redirect URI (configured exact match), discovery validation, JWKS RS256 ID-token verification (iss/aud/exp/nonce/azp), `email_verified` gate, stable `(iss, sub)` mapping, viewer-only auto-provisioning. (§2)
3. Authorization adversarial tests: impersonation, cross-tenant retry/schedule/signal, revoked credentials, privilege escalation. (§3)
4. Correctness tests: rollback, effect-once handler pattern, existing kill/recovery suite re-run. (§4)
5. Migration 0005 (OIDC identity columns, PKCE/nonce state, signal fields already present); AB upgrade from previous release verified on scratch DBs. (§5)
6. Extract `serializers.py`/`schemas.py`/`oidc.py` from `api.py`; extract `WorkflowCanvas` from Definitions page. No public API changes. (§6)
7. SSRF guard for webhook/Slack targets, security headers incl. CSP on API, production config refusal (wildcard CORS), no-store on auth responses. (§7)
8. SDK retry (Python + TS) + live contract tests (Python SDK against a real uvicorn subprocess). (§8)
9. Metrics: queue-age fields; alerts already shipped, extended docs. (§9)
10. Clean-install verification script (fresh venv + fresh DB + live workflow); backup restore re-verified. (§10)
11. Docs: CHANGELOG, LICENSE, count fixes; FINAL_RELEASE_REPORT with per-gate VERIFIED/PARTIALLY/NOT/BLOCKED. (§12–14)

## Baseline evidence

- `pytest`: 75 passed, 1 skipped (pre-audit run, this machine, PostgreSQL 16.2)
- Browser E2E: 8/8 steps · Failure injection: recovered · Backup restore: PASS
- GitHub CI at `6ee7cf9`: success (backend + frontend)

---

# Addendum — Round 2 audit (identity/session/network closure)

Baseline: `5f74a2a`. Findings are pre-fix; remediation proof lives in the test files named per finding.

## Confirmed defects

1. **CRITICAL — bearer session token in browser JSON.** `_auth_response()` (`src/latch/api.py:447`) returns `access_token` in every browser login/bootstrap/MFA response. Fix: browser responses carry only tenant/user + cookie; machine clients use a distinct `POST /api/v1/auth/token` contract. Tests: `test_browser_auth.py` (no access_token key), SDK contract test (token endpoint).
2. **HIGH — production cookie config warns but continues.** `create_app()` logs `config.production_cookie_not_secure` and starts anyway. Fix: fail-closed `RuntimeError` at startup for insecure production cookie/CORS/OIDC-HTTPS config. Tests: startup-config tests in `test_browser_auth.py`.
3. **HIGH — OIDC email linking.** Callback links an external identity to an existing account when the (verified) email matches. Round-2 requirement: identity resolution is `(issuer, subject)` only, with provisioning for new subjects. Tests: unverified/verified email takeover attempts, wrong iss/aud/nonce, tampered signature, reused state, key rotation (in `test_browser_auth.py` + `test_identity_platform.py`).
4. **HIGH — DNS rebinding TOCTOU on webhooks.** `engine.url_block_reason()` validates resolution, then `httpx` re-resolves at connect time. Fix: connection-time pinned-IP connector (`latch/httpsec.py`) resolving once, validating every resolved IP, connecting to the validated IP with TLS SNI + hostname verification preserved, no redirect following, bounded responses, scheme/port policy. Tests: `test_httpsec.py` (rebind-counting resolver, metadata blocked, pinned TLS with local CA).
5. **MEDIUM — webhook replay/identity.** Envelopes lacked a stable event `id` and timestamp. Fix: envelope carries `id` (outbox row id, stable across retries) + `timestamp`; signing supports secret rotation (first secret signs). Test: notification delivery asserts stable id across attempts.
6. **MEDIUM — missing adversarial coverage.** Worker impersonation, claim rollback, effect-once-after-crash, expired-session rejection, concurrent-session logout isolation, and SDK-vs-live-server contract were untested. Added in `test_engine.py`, `test_browser_auth.py`, `test_sdk_contract.py`.

## Accepted risks (unchanged, documented)

- At-least-once delivery everywhere; receivers/handlers must deduplicate.
- Rate limiter fails open on DB outage (logged) — availability tradeoff.
- TLS terminates at the operator's proxy; `X-Forwarded-*` headers are never trusted by the app.

## Round-2 baseline evidence

- `pytest`: 90 passed, 1 skipped · Browser E2E 8/8 · CI green at `5f74a2a`
```

## FINAL_CLOSURE_AUDIT.md

```markdown
# Latch — Final Closure Audit (Round 3)

Baseline: `b6c53f4`. Method: direct code inspection before any modification this round. Each finding names the exact location and the test that must prove its correction.

## Confirmed defects

### C1 — Rate limiter fails open on database errors (HIGH)
`src/latch/api.py` `_db_rate_limited()` (~line 179): `except Exception: log...; return False` — a database outage silently disables **all** rate limiting including login/token/MFA/reset abuse protection, and the log line includes raw `str(exc)` (connection details). No failure metrics.
**Proof required:** auth-sensitive paths return 503 `RATE_LIMIT_UNAVAILABLE` when the limiter DB is unavailable; non-sensitive paths fail open with a counter; two app instances sharing the DB enforce one shared limit; concurrent increments are exact. Tests: `tests/integration/test_rate_limiting.py`.

### C2 — `/health/ready` leaks exception text (MEDIUM)
`src/latch/api.py:544`: readiness error response includes `"detail": str(exc)` — database hostnames/DSN fragments/SQL errors to unauthenticated callers.
**Fix:** controlled `{status, database}` body only; detail logged server-side with type-only classification. Test: broken-DB readiness returns 503 with no internal markers.

### C3 — MFA client-type reclassification (HIGH)
`src/latch/api.py:712` (mfa_verify): `machine = request.headers.get("X-Latch-Client") == "machine"` — anyone holding a *browser* MFA ticket can self-declare machine flow and receive a bearer token. The ticket is not bound to the flow that issued it.
**Fix:** `mfa_tickets.flow` column set at issuance (`browser` from /auth/login, `machine` from /auth/token); verify enforces the bound flow (browser tickets never yield tokens; machine tickets require the machine header). Tests: cross-flow attempts in `test_identity_platform.py`.

### C4 — No password-reset flow (MEDIUM, spec gap)
No reset endpoints exist; accounts with forgotten passwords require DB surgery. Spec §12 expects reset tests.
**Fix:** request (always generic 200) → single-use hashed token (30 min) delivered only via configured SMTP → confirm (revokes all sessions). Tests with captured SMTP.

### C5 — Outbound HTTP lacks an overall deadline and header bounds (MEDIUM)
`src/latch/httpsec.py` `safe_request`: per-operation timeout exists, but there is no monotonic overall deadline across DNS/connect/TLS/write/read, no header-size bound, and chunked framing is treated as raw body. A slow-drip server can hold a worker thread far beyond the configured timeout.
**Fix:** monotonic deadline shared by all phases, header block cap, bounded body (already), slow/oversized socket tests in `tests/unit/test_httpsec.py`.

### C6 — Version drift (MEDIUM)
`pyproject.toml` = 1.4.0, `src/latch/__init__.py` = 1.0.0, `src/latch_sdk/__init__.py` = 1.0.0, FastAPI title version hard-coded `1.0.0` (`api.py:159`), TS package = 1.4.0. `scripts/check_versions.py` + CI step will fail on drift; single source = importlib metadata from pyproject.

### C7 — Unauthenticated `/metrics` (LOW)
Prometheus exposition is aggregate-only but unauthenticated. Restrict to a configured metrics token (`LATCH_METRICS_TOKEN`) or any authenticated principal; document scraper auth.

### C8 — Production startup validation gaps (MEDIUM)
Refusal exists for cookie/CORS/OIDC-HTTPS, but not for: `memory` rate-limit backend in production, session TTL > 30 days in production, or invalid `LATCH_ENVIRONMENT`. Fix + startup tests.

## Already-verified areas (regression-guarded, no change planned)
Fencing on complete/fail/heartbeat/park writes; SKIP LOCKED claiming; lease expiry + reconciler; transactional outbox with stable event IDs; tenant isolation across all routers; OIDC PKCE/nonce/JWKS/iss-aud-exp-azp checks; SSRF pinned-IP connector (round 2); cookie+CSRF browser auth (round 2).

## Documentation inconsistencies found
- `FINAL_RELEASE_REPORT.md` gate table predates round-3 fixes (rewritten this round).
- `SECURITY.md` known-limitations mentioned limiter fail-open for all paths (now auth-sensitive fail-closed).
- No password-reset documentation existed (feature absent).

## Remediation order
Rate-limit policy + module extraction → health/metrics hardening → MFA flow binding (+migration) → password reset (+migration) → httpsec deadline/headers → version unification + CI drift check → production config refusal → tests → docs (`FINAL_RELEASE_REPORT.md`, `REMAINING_RISKS.md`) → full verification → release v1.5.0.
```

## FINAL_DEPLOYMENT_REPORT.md

````markdown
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
````

## FINAL_RELEASE_REPORT.md

````markdown
# Latch — Final Release Report (v1.5.0, identity/session/network closure)

Supersedes the previous round's report. Audit trail: `FINAL_CLOSURE_AUDIT.md`. Residual risks: `REMAINING_RISKS.md`. Statuses: **VERIFIED** · **PARTIALLY VERIFIED** · **NOT VERIFIED** · **BLOCKED**.

## Acceptance gates

| Gate | Status | Evidence |
|---|---|---|
| Browser responses contain no session bearer tokens | **VERIFIED** | Browser login/bootstrap/MFA-verify return tenant/user only (`include_token=False` default); tests assert `"access_token" not in` browser responses (`test_browser_auth.py`, `test_identity_platform.py`, `test_api.py`). Machine flow is a separate contract: `POST /api/v1/auth/token`. |
| No token in browser storage or URLs | **VERIFIED** | Frontend grep-clean for token storage (theme pref only); OIDC callback redirects to clean `frontend_url/` with HttpOnly cookie, no query token (asserted in tests). |
| Production cookie config fails closed | **VERIFIED** | Startup raises `RuntimeError` for insecure cookie/CORS/OIDC-HTTPS/session-TTL/memory-limiter configs; tests cover each refusal + one valid production config. |
| Sensitive rate limiting fails safely | **VERIFIED** | `latch/ratelimit.py`: auth-sensitive paths → 503 `RATE_LIMIT_UNAVAILABLE` when the store is down; other paths fail open with failure counters (`/metrics` exposes them). Tests: outage during login (503, no leak), non-sensitive route still answered, shared limit across two app instances, exact concurrent increments (16 threads → 10 allow / 6 limited). |
| Health endpoints disclose no internals | **VERIFIED** | `/health/ready` returns only `{status, database}` (test asserts no DSN/host/detail leakage with a broken factory); `/health/live` is limiter-exempt and returns `{status, version}`; `/metrics` requires metrics-token or authenticated principal (401 unauthenticated — tested). |
| MFA cannot be reclassified by headers | **VERIFIED** | Tickets bound to issuing flow (`mfa_tickets.flow`); browser ticket + machine header still yields cookie-only response; machine ticket without header → 403 `FLOW_MISMATCH` and survives for correct retry; concurrent verify consumes atomically (exactly one winner). Tests in `test_mfa_flow.py`. |
| Password reset secure | **VERIFIED** | Generic 200s (no enumeration), hashed single-use 30-min tokens, SMTP-only delivery, confirm revokes all sessions; full flow + replay + old-password-dead tested with captured SMTP. |
| OIDC identity mapping correct | **VERIFIED** (stub IdP) | (issuer, subject) only — email linking removed; tampered signature, wrong nonce, unverified-email takeover, state reuse all rejected; PKCE S256 + code_verifier asserted at the token endpoint. Hosted-provider interop: **NOT VERIFIED** (no external IdP credentials in this environment). |
| Webhook SSRF enforced at connection boundary | **VERIFIED** | `latch/httpsec.py` pinned-IP connector: single resolution (rebinding flip test counts exactly one `getaddrinfo`), metadata/link-local always blocked, redirect-to-metadata not followed, oversized headers rejected, overall monotonic deadline (slow-body test), bounded response bodies, pinned-TLS test with local CA proves SNI/hostname verification survives IP pinning. |
| Webhook delivery contract | **VERIFIED** | Envelope carries stable `id` + `timestamp`; HMAC signing with rotation list (first secret signs); retries→FAILED visible; delivery tests assert signature + stable id across attempts. |
| Fencing protects all writes | **VERIFIED** | Complete/fail/heartbeat/park all guarded by (worker, fencing, lease); impersonation test (forged worker/wrong token → `lease_lost` on complete *and* fail); stale-worker-after-reclaim test from earlier rounds still green. |
| Worker recovery under real PostgreSQL | **VERIFIED** | Failure-injection subprocess kill → lease expiry → replacement worker completes (attempt 2, fencing 2). Claim rollback test proves no phantom attempts. |
| Tenant isolation | **VERIFIED** | Adversarial cross-tenant tests across runs/definitions/schedules/signals/quotas/notifications/platform. |
| Migrations | **VERIFIED** | 0001→0006 additive; up/down/up on scratch DBs locally and in CI; previous-release DB upgraded in place locally with data preserved. |
| Version consistency | **VERIFIED** | Single source (pyproject) → runtime `__version__` via importlib.metadata, FastAPI metadata, health payload, CLI `--version`, Python SDK, TS package. `scripts/check_versions.py` + unit test + CI step fail on drift. |
| LICENSE present | **VERIFIED** | MIT text at repo root matching pyproject declaration. |
| Clean deployment & backup restoration | **VERIFIED** (native) | `scripts/clean_install_test.py`: fresh venv + fresh DB + migrations + live workflow COMPLETED. Backup drill (seed→dump→restore→row counts) passes locally and in CI. |
| Docker deployment | **BLOCKED** | No Docker in this environment; Compose/Dockerfiles were intentionally removed earlier per owner direction — native deployment is the supported path. |
| systemd / Windows installer execution | **PARTIALLY VERIFIED** | `bash -n` in CI + PowerShell parser locally; not executed on a systemd host or a fresh Windows logon session here. |
| Full CI | **VERIFIED** | Backend (version consistency, lint/format/mypy, migrations, 113 tests, seed+backup drill, pip-audit, bash -n) + frontend (typecheck/build, TS SDK build) green on the release commit after the repo was made public: https://github.com/mohamedatr1/latch/actions/runs/49048796081 (an earlier infra outage — runners failing at provisioning with BlobNotFound log storage — recovered; see git history). Deployment-verification round (2026-12-13, commit `7a87699`): run 49132954680 success, frontend + backend — see `FINAL_DEPLOYMENT_REPORT.md`. |

## Commands run (final pass)

```
pytest tests -q                                   → 113 passed, 1 skipped
ruff check/format, mypy src/latch src/latch_sdk   → clean
pip-audit --strict                                → no known vulnerabilities
scripts/check_versions.py                         → all surfaces agree (1.5.0)
python scripts/browser_e2e.py                     → 8/8 steps (canvas drag/connect incl.)
python scripts/failure_injection.py               → recovered, attempt 2, fencing 2
python scripts/clean_install_test.py              → passed=true (fresh venv+DB+workflow)
python scripts/backup_restore_test.py             → PASS (seeded, local + CI)
node sdk/typescript/examples/demo.mjs             → COMPLETED (live API, /auth/token flow)
```

## Bugs found by this round's live testing (all fixed + regression-tested)

1. **204 responses rolled back transactions under uvicorn** (`JSONResponse(content=None)` emits a `null` body; uvicorn aborts mid-stream through BaseHTTPMiddleware *after* headers reached the client, so the DB commit never ran — deletes silently didn't persist). All 204s now use empty `Response`. Caught by the live SDK contract test; TestClient could not see it.
2. **CORS preflight rejected `X-CSRF-Token`** (header missing from allow-list → every browser POST failed in real browsers while tests passed). Regression test added.
3. **Session commit race**: auth session row committed only in dependency cleanup, which can run after the response reaches the client — the next request could 401. `_auth_response` now commits explicitly.
4. **Rate-limiter session-factory resolution** happened outside the failure-policy try block; resolution now occurs inside `ratelimit.check` so outages classify and fail closed correctly.

## Release decision

**READY** for native production deployment (HTTPS proxy, managed PostgreSQL, secrets via environment, backups tested). Remaining PARTIALLY/BLOCKED/NOT VERIFIED items are environmental (live provider credentials, systemd host execution, Docker), listed in `REMAINING_RISKS.md` — not code defects.
````

## OPERATIONS.md

````markdown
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
````

## ops/prometheus/alerts.yml

```yaml
groups:
  - name: latch
    rules:
      - alert: LatchApiDown
        expr: up{job="latch"} == 0
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Latch API is unreachable (scrape failing for 2m)"
          description: "Prometheus cannot scrape /metrics; check the API process and /health/ready."

      - alert: LatchDeadLetterGrowth
        expr: latch_dead_letter > 0
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Dead-letter activities present in Latch"
          description: "{{ $value }} activit(ies) exhausted retries. Inspect the Dead letter page, fix the cause, retry the parent runs."

      - alert: LatchQueueStuck
        expr: latch_queue_ready > 20
        for: 15m
        labels:
          severity: warning
        annotations:
          summary: "Latch ready queue is building up"
          description: "{{ $value }} activities are ready but unclaimed — check worker capacity/health on the Workers page."

      - alert: LatchRetryStorm
        expr: rate(latch_queue_retrying[10m]) > 0.5
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "High retry activity in Latch"
          description: "Many activities are cycling through retries; check downstream dependencies and error details on recent failed runs."
```

## ops/prometheus/prometheus-scrape.example.yml

```yaml
# Example Prometheus scrape config for Latch (merge into your prometheus.yml).
# Latch exposes aggregate, tenant-free counts at GET /metrics.
scrape_configs:
  - job_name: "latch"
    metrics_path: /metrics
    scheme: http
    static_configs:
      - targets: ["localhost:8000"]  # your Latch API host:port
    # If you protect /metrics at your reverse proxy, add credentials here:
    # authorization:
    #   type: Bearer
    #   credentials: <token>
```

## PORTFOLIO_DEMO_GUIDE.md

````markdown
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
````

## PROJECT_PLAN.md

```markdown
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
```

## pyproject.toml

```toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "latch"
version = "1.5.0"
description = "PostgreSQL-backed durable workflow execution engine"
readme = "README.md"
requires-python = ">=3.11"
license = { text = "MIT" }
authors = [{ name = "Latch contributors" }]
dependencies = [
    "fastapi==0.168.0",
    "uvicorn[standard]==0.34.0",
    "sqlalchemy==2.0.36",
    "alembic==1.14.0",
    "psycopg[binary]==3.2.3",
    "pydantic==2.10.3",
    "httpx==0.28.1",
    "opentelemetry-api==1.46.1",
    "opentelemetry-sdk==1.46.1",
    "opentelemetry-exporter-otlp-proto-http==1.46.1",
    "cryptography==51.0.1",
]

[project.optional-dependencies]
dev = [
    "pytest==9.2.0",
    "pytest-asyncio==1.5.0",
    "hypothesis==6.123.2",
    "ruff==0.8.4",
    "mypy==1.14.0",
    "pip-audit==2.7.3",
    "playwright==1.66.0",
    "pgserver==0.1.4",
]

[project.scripts]
latch-server = "latch.main:main"
latch-worker = "latch.worker:main"
latch-migrate = "latch.main:migrate"
latch = "latch.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.ruff]
line-length = 110
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "SIM"]
# B008: FastAPI's Depends()/Query() in default arguments is the framework idiom.
ignore = ["B008"]

[tool.mypy]
python_version = "3.12"
strict = false
ignore_missing_imports = true
warn_unused_ignores = false

[tool.pytest.ini_options]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"
pythonpath = [".", "src"]
testpaths = ["tests"]
```

## README.md

````markdown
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
````

## REMAINING_RISKS.md

```markdown
# Latch — Remaining Risks & Known Limitations

Explicit residual risks after the v1.5.0 hardening pass. Anything here is a
known, documented tradeoff — not a surprise defect.

## Security

- **Live provider verification is environment-bound.** Stripe/warehouse/
  carrier clients and the OIDC flow are verified against protocol-faithful
  local stubs (signed JWTs, JWKS rotation, MockTransport). They have not
  been exercised against hosted provider accounts — that requires your
  credentials and is an operational step, not a code gap.
- **Rate limiter fails open for non-auth-sensitive routes** when its
  PostgreSQL store is unreachable (auth routes fail closed with 503).
  Counter increments are still bounded and failures are counted/logged;
  keep PostgreSQL highly available and enforce limits at the edge too.
- **Outbound webhook SSRF** is enforced at connection time via pinned-IP
  delivery, but defense in depth still recommends an egress proxy/firewall
  in production. In production, prefer allowing only ports 80/443
  (default policy); private targets need explicit opt-in.
- **Password-reset tokens travel in email links.** They are single-use,
  expire in 30 minutes, stored hashed, and scrubbed from the browser URL
  immediately on the reset page — but email transport security is only as
  strong as your SMTP/TLS configuration.
- **Browser XSS** in a third-party script would no longer reach a token
  (HttpOnly cookie), but could still perform actions with the session.
  Keep the UI dependency-light and patched.

## Distributed execution

- **At-least-once delivery is inherent.** Handlers with external side
  effects must be idempotent (provider idempotency keys or
  check-before-effect). Latch guarantees exactly-once *state recording* in
  PostgreSQL, never exactly-once external effects.
- **Database interruption** is handled by transactional state + reconciler
  recovery; a full PostgreSQL crash/restart drill was observed live during
  development (cluster crashed and recovered with data intact) but is not
  an automated suite test, because the suite shares the dev cluster.
- **Single PostgreSQL primary** is the scaling ceiling; measured load
  numbers in `PROJECT_PLAN.md` are from dev hardware.
- **Outbox webhook delivery** holds row locks during HTTP calls (bounded
  by timeouts/deadline); receivers must tolerate redelivery and may
  enforce a timestamp freshness window.

## Operations

- **systemd/Windows installers** are syntax-verified (`bash -n` in CI,
  PowerShell parser locally) but not executed on those platforms here.
- **Docker deployment is BLOCKED** in this environment (no Docker) and was
  intentionally removed from the product surface earlier — native
  installation is the supported path.
- **TLS** terminates at your reverse proxy; the app itself never trusts
  `X-Forwarded-*` headers and does not terminate TLS.
- **Metrics endpoint** requires a metrics token or an authenticated
  principal; configure your scraper accordingly (`ops/prometheus/`).

## Product gaps (by design, not defects)

- Workers are Python-only (handlers must be Python async functions or call
  out to sidecar services over HTTP/gRPC).
- No multi-region/active-active story: one PostgreSQL primary, workers and
  API replicas scale horizontally within it.
- Retention purge is delete-by-age only (no archival/tiering).

## Deployment verification round (2026-12-13)

Detail in `FINAL_DEPLOYMENT_REPORT.md`. Additions/changes this round:

- **Windows installer execution remains unverified.** The script parses
  cleanly (0 PowerShell parser errors); execution was attempted from this
  non-elevated shell and `schtasks /Create` returned "Access is denied"
  (ONLOGON variant too). Run it elevated on a Windows host to close this.
- **Executed locally this round (not production environments):** TLS was
  terminated with a local CA and the full HTTPS login flow verified;
  password reset ran over real SMTP against a local capture server; OIDC
  ran against a real self-hosted HTTP provider (PKCE/JWKS/auto-provision);
  a fresh SCRAM password-auth PostgreSQL cluster migrated/seeded/booted
  cleanly; systemd `ExecStart`+`EnvironmentFile` commands were executed
  directly. Public PKI, cloud-managed PG, hosted IdP/mailbox, systemd
  supervision, and live provider verification remain operator steps.
- **Demo seed script is destructive to one slug.** `seed_portfolio_demo.py`
  deletes tenant slug `demo` (cascade) before reseeding. That is the
  intended reset for the synthetic portfolio tenant — never point it at a
  database where slug `demo` holds real data.
- **`verify_demo_ui.py` is a manual tour aid, not a CI gate.** Browser
  automation on a heavily loaded host needs full Chromium + patient
  timeouts; treat a timeout there as environment sensitivity first and
  reproduce interactively before suspecting the product.
- **Workers page lists historical registrations.** Rows are never pruned
  automatically, so dev/test registrations accumulate; filter by last
  heartbeat recency when judging liveness.
- Everything else above stands: live IdP/SMTP/provider/TLS/managed-PG/Docker
  verification still requires an operator environment.
```

## scripts/backup_restore_test.py

```py
"""Backup/restore verification.

pg_dump the source database (default latch_test at 127.0.0.1:5433), restore
into a scratch database (latch_restore_test), and compare row counts for the
core tables. Tools are located via $PGBIN, PATH, or the `pgserver` pip
package bundled in the dev venv. Exit 77 = tools unavailable (not a pass).
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


def find_tools() -> dict[str, str] | None:
    candidates: list[Path] = []
    if os.environ.get("PGBIN"):
        candidates.append(Path(os.environ["PGBIN"]))
    found_path = shutil.which("pg_dump")
    if found_path:
        candidates.append(Path(found_path).parent)
    try:
        import pgserver

        candidates.append(Path(pgserver.__file__).parent / "pginstall" / "bin")
    except Exception:
        pass
    for cand in candidates:
        tools = {
            name: str(cand / f"{name}.exe") if Path(cand / f"{name}.exe").exists() else str(cand / name)
            for name in ("pg_dump", "pg_restore", "psql", "createdb", "dropdb")
        }
        if all(Path(p).exists() for p in tools.values()):
            return tools
    return None


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def count_rows(psql: str, db: str, host: str, port: str, user: str, table: str) -> int:
    out = run(
        [
            psql,
            "-h",
            host,
            "-p",
            port,
            "-U",
            user,
            "-d",
            db,
            "-t",
            "-A",
            "-c",
            f"SELECT count(*) FROM {table}",
        ]
    )
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip())
    return int(out.stdout.strip())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default="5433")
    parser.add_argument("--user", default="latch")
    parser.add_argument("--source", default="latch_test")
    parser.add_argument("--restore", default="latch_restore_test")
    args = parser.parse_args()

    tools = find_tools()
    if tools is None:
        print("SKIP: PostgreSQL client tools not found (set PGBIN, add to PATH, or install pgserver).")
        return 77

    tables = [
        "tenants",
        "users",
        "workflow_definitions",
        "workflow_runs",
        "activity_runs",
        "execution_events",
        "outbox_events",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        dump = str(Path(tmp) / "latch.dump")
        out = run(
            [
                tools["pg_dump"],
                "-h",
                args.host,
                "-p",
                args.port,
                "-U",
                args.user,
                "-Fc",
                "-f",
                dump,
                args.source,
            ]
        )
        if out.returncode != 0:
            print("pg_dump failed:", out.stderr)
            return 1
        run([tools["dropdb"], "-h", args.host, "-p", args.port, "-U", args.user, "--if-exists", args.restore])
        out = run([tools["createdb"], "-h", args.host, "-p", args.port, "-U", args.user, args.restore])
        if out.returncode != 0:
            print("createdb failed:", out.stderr)
            return 1
        out = run(
            [tools["pg_restore"], "-h", args.host, "-p", args.port, "-U", args.user, "-d", args.restore, dump]
        )
        if (
            out.returncode not in (0, 1)
            or "error" in out.stderr.lower()
            and "warning" not in out.stderr.lower()
        ):
            # pg_restore exits 1 on non-fatal issues; verify by counts below.
            print("pg_restore reported:", out.returncode, out.stderr[:500])
        result = {}
        ok = True
        for table in tables:
            src = count_rows(tools["psql"], args.source, args.host, args.port, args.user, table)
            dst = count_rows(tools["psql"], args.restore, args.host, args.port, args.user, table)
            result[table] = {"source": src, "restored": dst, "match": src == dst}
            ok = ok and src == dst
        print("backup/restore verification:", "PASS" if ok else "FAIL")
        for table, row in result.items():
            print(f"  {table}: source={row['source']} restored={row['restored']} match={row['match']}")
        return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/browser_e2e.py

```py
"""Real-browser end-to-end test of the Latch web UI.

Starts (as subprocesses): the API on :8011 against a scratch PostgreSQL
database, the sample worker, and the built web UI on :4173. Then drives a
headless Chromium via Playwright through: first-run bootstrap → create a
workflow definition in the UI → start a run in the UI → wait for COMPLETED
in the UI → workers page → logout. Asserts on rendered DOM text and saves a
screenshot to .local/browser-e2e.png.

Prerequisites: `npm run build` in web/ with VITE_API_URL=http://127.0.0.1:8011
(the script rebuilds it for you), a reachable PostgreSQL (BROWSER_E2E_PG
env, default latch@127.0.0.1:5433), and a Chromium binary (Playwright's
bundled download, or $BROWSER_E2E_CHROME).

Exit 0 = all browser assertions passed.
"""

from __future__ import annotations

import glob
import json
import os
import subprocess
import sys
import time
import urllib.request
from contextlib import suppress
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API_PORT = 8011
WEB_PORT = 4173
DB_NAME = "latch_browser_e2e"
PG = os.environ.get("BROWSER_E2E_PG", "host=127.0.0.1 port=5433 user=latch")
EVIDENCE: dict = {}


def log(msg: str) -> None:
    print(f"[browser-e2e] {msg}", flush=True)


def wait_http(url: str, timeout: float = 60, expect_json_status: bool = False) -> None:
    deadline = time.time() + timeout
    last: Exception | None = None
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=3) as resp:
                if resp.status == 200:
                    if expect_json_status:
                        body = resp.read().decode("utf-8", "replace")
                        if '"status"' not in body:
                            raise RuntimeError(f"unexpected body (wrong server?): {body[:80]}")
                    return
        except Exception as exc:  # noqa: BLE001 - retry loop
            last = exc
        time.sleep(0.5)
    raise RuntimeError(f"Timed out waiting for {url}: {last}")


def free_port(exclude: set[int]) -> int:
    import socket

    for _ in range(50):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        if port not in exclude:
            return port
    raise RuntimeError("could not find a free port")


def kill(proc: subprocess.Popen | None) -> None:
    if proc is None or proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        proc.kill()
    with suppress(Exception):
        proc.wait(timeout=15)


def ensure_port_free(port: int) -> None:
    """Kill any lingering listener on the port (stale E2E subprocess)."""
    import socket

    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", port))
            return
        except OSError:
            pass
    if os.name != "nt":
        return
    out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if f":{port}" in line and "LISTENING" in line:
            pid = line.split()[-1]
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", pid],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            log(f"killed stale listener pid={pid} on port {port}")


def find_chrome() -> str | None:
    env = os.environ.get("BROWSER_E2E_CHROME")
    if env and Path(env).exists():
        return env
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"
    candidates = sorted(
        glob.glob(str(base / "chromium-*" / "chrome-win64" / "chrome.exe"))
        + glob.glob(str(base / "chromium_headless_shell-*" / "**" / "*.exe"), recursive=True),
        reverse=True,
    )
    return candidates[0] if candidates else None


def main() -> int:
    import psycopg
    from playwright.sync_api import sync_playwright

    global API_PORT, WEB_PORT
    procs: list[subprocess.Popen] = []
    # Dynamic ports: fixed ports accumulate zombie listeners from earlier
    # runs on this machine and silently shadow the real servers.
    API_PORT = free_port({WEB_PORT})
    WEB_PORT = free_port({API_PORT})
    EVIDENCE["api_port"] = API_PORT
    EVIDENCE["web_port"] = WEB_PORT
    ensure_port_free(API_PORT)
    ensure_port_free(WEB_PORT)
    db_url = f"postgresql+psycopg://latch@127.0.0.1:5433/{DB_NAME}"
    try:
        # ---- scratch database -------------------------------------------
        with psycopg.connect(f"{PG} dbname=latch", autocommit=True) as conn:
            conn.execute(
                "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                f"WHERE datname='{DB_NAME}' AND pid <> pg_backend_pid()"
            )
            conn.execute(f'DROP DATABASE IF EXISTS "{DB_NAME}"')
            conn.execute(f'CREATE DATABASE "{DB_NAME}"')
        env = {**os.environ, "DATABASE_URL": db_url}
        subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=str(ROOT),
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )
        log(f"scratch database {DB_NAME} migrated")

        # ---- build UI pointed at the E2E API -----------------------------
        build_env = {**os.environ, "VITE_API_URL": f"http://127.0.0.1:{API_PORT}"}
        subprocess.run(
            ["npm.cmd" if os.name == "nt" else "npm", "run", "build"],
            cwd=str(ROOT / "web"),
            env=build_env,
            check=True,
            capture_output=True,
            text=True,
        )
        log("web UI built")

        # ---- services ------------------------------------------------------
        api_env = {
            **env,
            "LATCH_PORT": str(API_PORT),
            "LATCH_CORS_ORIGINS": f"http://127.0.0.1:{WEB_PORT},http://localhost:{WEB_PORT}",
        }
        api_log_path = ROOT / ".local" / "e2e-api.log"
        api_log_path.parent.mkdir(parents=True, exist_ok=True)
        api_log_file = open(api_log_path, "w", encoding="utf-8")  # noqa: SIM115 - kept open for the subprocess
        procs.append(
            subprocess.Popen(
                [
                    sys.executable,
                    "-u",
                    "-m",
                    "uvicorn",
                    "latch.main:app",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    str(API_PORT),
                ],
                cwd=str(ROOT),
                env=api_env,
                stdout=api_log_file,
                stderr=api_log_file,
            )
        )
        wait_http(f"http://127.0.0.1:{API_PORT}/health/ready", expect_json_status=True)

        procs.append(
            subprocess.Popen(
                [sys.executable, str(ROOT / "examples" / "sample_worker.py")],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        procs.append(
            subprocess.Popen(
                [
                    "npm.cmd" if os.name == "nt" else "npm",
                    "run",
                    "preview",
                    "--",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    str(WEB_PORT),
                    "--strictPort",
                ],
                cwd=str(ROOT / "web"),
                env=os.environ,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        wait_http(f"http://127.0.0.1:{WEB_PORT}/")
        log("API, worker, web UI up")

        chrome = find_chrome()
        EVIDENCE["chrome"] = chrome
        steps: list[str] = []

        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                headless=True,
                executable_path=chrome,
                args=["--no-sandbox"],
            )
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            errors: list[str] = []
            api_log: list[str] = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))

            def _on_resp(resp):
                if "/api/v1/" in resp.url:
                    api_log.append(f"{resp.status} {resp.request.method} {resp.url.split('/api/v1/')[-1]}")

            page.on("response", _on_resp)
            EVIDENCE["api_log"] = api_log

            # Chromium on this host flakes intermittently on first load; retry.
            loaded = False
            for _attempt in range(4):
                try:
                    page.goto(f"http://127.0.0.1:{WEB_PORT}/", wait_until="domcontentloaded", timeout=30_000)
                    page.get_by_role("tab", name="First-run setup").wait_for(timeout=15_000)
                    loaded = True
                    break
                except Exception:
                    with suppress(Exception):
                        EVIDENCE["first_dom"] = page.inner_text("body")[:1500]
                    page.reload(wait_until="domcontentloaded", timeout=30_000)
                    page.get_by_role("tab", name="First-run setup").wait_for(timeout=15_000)
                    loaded = True
                    break
            if not loaded:
                raise RuntimeError("login page never became ready after retries")
            page.get_by_role("tab", name="First-run setup").click()
            page.get_by_label("Tenant name").fill("Acme E2E")
            page.get_by_label("Tenant slug").fill("acme-e2e")
            page.get_by_label("Admin email").fill("admin@acme-e2e.test")
            page.get_by_label("Password").fill("browser-e2e-password-1")
            page.get_by_role("button", name="Create tenant & admin").click()
            page.get_by_role("heading", name="Overview").wait_for(timeout=30_000)
            steps.append("bootstrap via UI -> Overview")
            EVIDENCE["overview_tenant"] = "Acme E2E" in page.content()

            page.get_by_role("link", name="Workflow definitions").click()
            page.get_by_label("Workflow ID").fill("browser-wf")
            page.get_by_label("Name", exact=True).fill("Browser WF")
            # Visual builder: default template has 2 steps; add a third.
            page.get_by_role("button", name="+ Add step").click()
            page.get_by_label("Step name").last.fill("extra-e2e")
            # Drag the first node on the canvas.
            first_node = page.locator("[data-node-key]").first
            box = first_node.bounding_box()
            assert box is not None
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + 12)
            page.mouse.down()
            page.mouse.move(box["x"] + box["width"] / 2 + 36, box["y"] + 12 + 24, steps=8)
            page.mouse.up()
            moved = first_node.bounding_box()
            assert moved is not None and moved["x"] > box["x"] + 10
            # Connect first node's output port -> extra step's input port.
            out_box = page.locator('[data-testid^="port-out-"]').first.bounding_box()
            in_box = page.locator('[data-testid^="port-in-"]').last.bounding_box()
            assert out_box is not None and in_box is not None
            page.mouse.move(out_box["x"] + out_box["width"] / 2, out_box["y"] + out_box["height"] / 2)
            page.mouse.down()
            page.mouse.move(in_box["x"] + in_box["width"] / 2, in_box["y"] + in_box["height"] / 2, steps=10)
            page.mouse.up()
            # The new step is selected after adding; its "Runs after" greet
            # checkbox must now be checked from the canvas connection.
            page.locator("[data-node-key]").last.click()
            assert page.get_by_label("greet", exact=True).is_checked()
            page.get_by_role("button", name="Create definition version").click()
            try:
                page.get_by_text("Created browser-wf v1").wait_for(timeout=15_000)
            except Exception:
                EVIDENCE["dom_after_create"] = page.inner_text("body")[:3000]
                raise
            steps.append("definition created via UI")

            page.get_by_role("button", name="Start run").first.click()
            dialog = page.get_by_role("dialog")
            dialog.get_by_role("button", name="Start run").click()
            page.get_by_text("COMPLETED").first.wait_for(timeout=120_000)
            steps.append("run started in UI and COMPLETED in UI")

            page.get_by_role("link", name="Workers").click()
            page.get_by_text("online").first.wait_for(timeout=30_000)
            steps.append("workers page shows online worker")

            page.get_by_role("link", name="Runs").click()
            page.locator("table tbody").get_by_text("COMPLETED").first.wait_for(timeout=30_000)
            steps.append("runs page lists COMPLETED run")

            page.get_by_role("link", name="Schedules").click()
            page.get_by_label("Workflow ID").fill("browser-wf")
            page.get_by_label("Cron expression (minute hour day month weekday)").fill("*/5 * * * *")
            page.get_by_role("button", name="Create schedule").click()
            page.get_by_text("Schedule created for browser-wf").wait_for(timeout=30_000)
            steps.append("schedule created via UI")

            page.get_by_role("link", name="Settings").click()
            page.get_by_label("Current password").fill("browser-e2e-password-1")
            page.get_by_label("New password", exact=True).fill("browser-e2e-password-2")
            page.get_by_label("Confirm new password").fill("browser-e2e-password-2")
            page.get_by_role("button", name="Update password").click()
            page.get_by_text("Password updated.").wait_for(timeout=30_000)
            steps.append("password changed via UI")

            page.get_by_role("button", name="Sign out").click()
            page.get_by_role("tab", name="Sign in").wait_for(timeout=30_000)
            page.get_by_label("Tenant slug").fill("acme-e2e")
            page.get_by_label("Email").fill("admin@acme-e2e.test")
            page.get_by_label("Password").fill("browser-e2e-password-2")
            page.get_by_role("button", name="Sign in").click()
            page.get_by_role("heading", name="Overview").wait_for(timeout=30_000)
            steps.append("re-login with new password")

            shot = ROOT / ".local" / "browser-e2e.png"
            shot.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(shot))
            EVIDENCE["screenshot"] = str(shot)
            EVIDENCE["page_errors"] = errors
            browser.close()

        EVIDENCE["steps"] = steps
        EVIDENCE["passed"] = len(steps) == 8 and not EVIDENCE["page_errors"]
        if EVIDENCE["page_errors"]:
            EVIDENCE["passed"] = False
    except Exception as exc:  # noqa: BLE001 - report and exit nonzero
        import traceback

        traceback.print_exc()
        EVIDENCE["passed"] = False
        EVIDENCE["error"] = str(exc)
        with suppress(Exception):
            EVIDENCE["api_log_tail"] = (ROOT / ".local" / "e2e-api.log").read_text(
                encoding="utf-8", errors="replace"
            )[-2500:]
    finally:
        for proc in reversed(procs):
            kill(proc)
        # venv trampolines can leave uvicorn children behind; sweep by port.
        ensure_port_free(API_PORT)
        ensure_port_free(WEB_PORT)
    print(json.dumps(EVIDENCE, indent=2))
    return 0 if EVIDENCE.get("passed") else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/check_versions.py

```py
"""Fail if version metadata drifts across packaging/runtime/SDK surfaces.

Single source of truth: pyproject.toml [project].version. Runtime versions
come from importlib.metadata; the TypeScript package.json is checked here
and in CI. Exits non-zero on any mismatch.
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main() -> int:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    expected = pyproject["project"]["version"]

    from latch import __version__ as latch_version
    from latch_sdk import __version__ as sdk_version

    ts_version = json.loads((ROOT / "sdk" / "typescript" / "package.json").read_text(encoding="utf-8"))[
        "version"
    ]

    versions = {
        "pyproject.toml": expected,
        "latch.__version__": latch_version,
        "latch_sdk.__version__": sdk_version,
        "sdk/typescript/package.json": ts_version,
    }
    for name, value in versions.items():
        print(f"{name}: {value}")
    mismatched = {k: v for k, v in versions.items() if v != expected}
    if mismatched:
        print(f"VERSION DRIFT vs pyproject ({expected}): {mismatched}", file=sys.stderr)
        return 1
    print(f"all versions agree: {expected}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/clean_install_test.py

```py
"""Clean-install verification: fresh venv + fresh database + live workflow.

Steps (all via subprocesses from a brand-new virtualenv installed from the
local pyproject, NOT the developer venv):
  1. create .local/clean-install/venv with the current interpreter
  2. pip install <repo> into it (wheel build from pyproject)
  3. create a scratch database and run `alembic upgrade head` with it
  4. start `latch-server` + `latch-worker` from the clean venv
  5. bootstrap via HTTP, publish a definition, start a run, wait for COMPLETED
  6. tear everything down (processes killed, scratch DB dropped unless kept)

Usage: python scripts/clean_install_test.py [--keep]
Exit 0 = clean install works end-to-end.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PG_DSN = "host=127.0.0.1 port=5433 user=latch"
DB_NAME = "latch_clean_test"
PORT = 8021


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, text=True, capture_output=True, **kw)


def kill_tree(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        proc.kill()


def wait_http(url: str, timeout: float = 90) -> None:
    deadline = time.time() + timeout
    last: Exception | None = None
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=3) as resp:
                if resp.status == 200:
                    return
        except Exception as exc:  # noqa: BLE001
            last = exc
        time.sleep(0.75)
    raise RuntimeError(f"timed out waiting for {url}: {last}")


def http_json(method: str, url: str, body: dict | None = None, token: str | None = None) -> dict:
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, method=method)
    if data:
        req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode() or "{}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--keep", action="store_true", help="keep venv and database afterwards")
    args = parser.parse_args()

    import psycopg

    work = ROOT / ".local" / "clean-install"
    venv_python = work / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    evidence: dict = {}
    procs: list[subprocess.Popen] = []
    try:
        if not venv_python.exists():
            r = run([sys.executable, "-m", "venv", str(work / "venv")])
            assert r.returncode == 0, r.stderr[-2000:]
        r = run([str(venv_python), "-m", "pip", "install", "-q", str(ROOT)])
        assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]
        evidence["pip_install"] = "ok"

        with psycopg.connect(f"{PG_DSN} dbname=latch", autocommit=True) as conn:
            conn.execute(
                "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                f"WHERE datname='{DB_NAME}' AND pid <> pg_backend_pid()"
            )
            conn.execute(f'DROP DATABASE IF EXISTS "{DB_NAME}"')
            conn.execute(f'CREATE DATABASE "{DB_NAME}"')
        db_url = f"postgresql+psycopg://latch@127.0.0.1:5433/{DB_NAME}"
        env = {**os.environ, "DATABASE_URL": db_url, "LATCH_PORT": str(PORT)}

        alembic_exe = venv_python.parent / ("alembic.exe" if os.name == "nt" else "alembic")
        r = run([str(alembic_exe), "upgrade", "head"], cwd=str(ROOT), env=env)
        assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]
        evidence["migrations"] = "ok"

        server_exe = venv_python.parent / ("latch-server.exe" if os.name == "nt" else "latch-server")
        worker_exe = venv_python.parent / ("latch-worker.exe" if os.name == "nt" else "latch-worker")
        procs.append(
            subprocess.Popen(
                [str(server_exe)],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        wait_http(f"http://127.0.0.1:{PORT}/health/ready")
        procs.append(
            subprocess.Popen(
                [str(worker_exe)],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        )
        evidence["services_started"] = "ok"

        base = f"http://127.0.0.1:{PORT}"
        boot = http_json(
            "POST",
            f"{base}/api/v1/auth/bootstrap",
            {
                "tenant_name": "Clean Co",
                "tenant_slug": "clean-co",
                "admin_email": "admin@clean.test",
                "password": "clean-password-1",
            },
        )
        token = boot["access_token"]
        http_json(
            "POST",
            f"{base}/api/v1/workflow-definitions",
            {
                "workflow_id": "clean-wf",
                "name": "Clean",
                "activities": [{"id": "a", "type": "upper", "input": {"text": "clean install"}}],
            },
            token,
        )
        run_row = http_json(
            "POST", f"{base}/api/v1/runs", {"workflow_id": "clean-wf", "idempotency_key": "clean-1"}, token
        )
        run_id = run_row["id"]
        deadline = time.time() + 120
        final = None
        while time.time() < deadline:
            final = http_json("GET", f"{base}/api/v1/runs/{run_id}", None, token)
            if final["status"] in ("COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"):
                break
            time.sleep(1)
        evidence["run_status"] = final["status"] if final else None
        evidence["run_output"] = final.get("output") if final else None
        evidence["passed"] = bool(
            final
            and final["status"] == "COMPLETED"
            and (final.get("output") or {}).get("a") == {"text": "CLEAN INSTALL"}
        )
    except Exception as exc:  # noqa: BLE001
        evidence["passed"] = False
        evidence["error"] = str(exc)
    finally:
        for proc in reversed(procs):
            kill_tree(proc)
        if not args.keep:
            with psycopg.connect(f"{PG_DSN} dbname=latch", autocommit=True) as conn:
                conn.execute(
                    "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
                    f"WHERE datname='{DB_NAME}' AND pid <> pg_backend_pid()"
                )
                conn.execute(f'DROP DATABASE IF EXISTS "{DB_NAME}"')
    print(json.dumps(evidence, indent=2))
    return 0 if evidence.get("passed") else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/failure_injection.py

```py
"""Failure-injection test: kill a worker mid-activity, verify recovery.

Spawns the sample worker as a real subprocess executing a `sleep` activity,
kills it forcibly (taskkill /F on Windows, SIGKILL on POSIX), waits for the
lease to expire, starts a replacement worker, and verifies from the database
that the run completes on a later attempt with a higher fencing token.

Requires: DATABASE_URL pointing at a migrated database (run
`alembic upgrade head` first). Exit 0 = recovered, 1 = not recovered.
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402


def kill_hard(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        proc.send_signal(signal.SIGKILL)
    proc.wait(timeout=30)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()

    from latch import engine
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.models import ActivityRun, Tenant, User, WorkflowRun
    from latch.security import hash_password

    factory = get_session_factory()
    db = factory()
    try:
        tenant = db.execute(select(Tenant).where(Tenant.slug == "failinject")).scalar_one_or_none()
        if tenant is None:
            tenant = Tenant(name="Failure Injection", slug="failinject")
            db.add(tenant)
            db.flush()
            db.add(
                User(
                    tenant_id=tenant.id,
                    email="fi@failinject.test",
                    password_hash=hash_password("failure-injection-1"),
                    role="admin",
                )
            )
            db.commit()
        specs, _ = validate_definition(
            "sleeper",
            [
                {
                    "id": "sleep",
                    "type": "sleep",
                    "input": {"seconds": 6},
                    "timeout_seconds": 120,
                    "max_attempts": 3,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                }
            ],
        )
        definition = engine.create_definition(
            db,
            tenant_id=tenant.id,
            workflow_id="sleeper",
            name="Sleeper",
            description=None,
            timeout_seconds=None,
            specs=specs,
            created_by=None,
        )
        db.commit()
        run, _ = engine.start_run(
            db,
            tenant_id=tenant.id,
            definition=definition,
            run_input={},
            idempotency_key=f"fi-{int(time.time())}",
            actor="failure-injection",
        )
        db.commit()
        run_id = run.id
        tenant_id = tenant.id
    finally:
        db.close()

    env = {
        **os.environ,
        "LATCH_LEASE_SECONDS": "3",
        "LATCH_HEARTBEAT_SECONDS": "1",
        "LATCH_RECONCILE_SECONDS": "1",
        "LATCH_CLAIM_POLL_SECONDS": "0.2",
        "LATCH_TENANT_ID": str(tenant_id),
    }
    python = sys.executable
    worker1 = subprocess.Popen(
        [python, str(ROOT / "examples" / "sample_worker.py")],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    evidence: dict = {"run_id": str(run_id)}
    worker2: subprocess.Popen | None = None
    try:
        # Wait until the activity is actually RUNNING under worker1.
        deadline = time.time() + 60
        first_fencing = None
        while time.time() < deadline:
            db = factory()
            try:
                act = db.execute(select(ActivityRun).where(ActivityRun.run_id == run_id)).scalar_one()
                if act.status == "RUNNING" and act.worker_id:
                    first_fencing = act.fencing_token
                    evidence["first_worker"] = act.worker_id
                    evidence["first_fencing_token"] = first_fencing
                    evidence["first_attempt"] = act.attempt
                    break
            finally:
                db.close()
            time.sleep(0.25)
        if first_fencing is None:
            raise RuntimeError("activity never entered RUNNING")

        time.sleep(1.0)  # let it be firmly mid-activity
        kill_hard(worker1)
        evidence["killed_worker_pid"] = worker1.pid

        # Replacement worker: reconciles the expired lease and re-executes.
        worker2 = subprocess.Popen(
            [python, str(ROOT / "examples" / "sample_worker.py")],
            cwd=str(ROOT),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

        deadline = time.time() + args.timeout
        final_status = None
        final_attempt = None
        final_fencing = None
        while time.time() < deadline:
            db = factory()
            try:
                run_row = db.get(WorkflowRun, run_id)
                act = db.execute(select(ActivityRun).where(ActivityRun.run_id == run_id)).scalar_one()
                final_status = run_row.status
                final_attempt = act.attempt
                final_fencing = act.fencing_token
                if final_status in ("COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"):
                    break
            finally:
                db.close()
            time.sleep(0.5)
        evidence.update(
            {
                "final_status": final_status,
                "final_attempt": final_attempt,
                "final_fencing_token": final_fencing,
                "recovered": final_status == "COMPLETED"
                and (final_attempt or 0) >= 2
                and (final_fencing or 0) > (first_fencing or 0),
            }
        )
    finally:
        kill_hard(worker1)
        if worker2 is not None:
            kill_hard(worker2)
    print(json.dumps(evidence, indent=2))
    return 0 if evidence.get("recovered") else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/generate_all_project.py

```py
"""Generate a single-file snapshot of the whole project: all_project_latch.md.

Walks the repository and concatenates every documentation and source file
into one Markdown file (table of contents + fenced code blocks), so the
project can be shared/reviewed as a single artifact.

Excludes caches and temporary/build artifacts:
  directories: .git, .venv, .local, node_modules, dist, build, target,
               __pycache__, .pytest_cache, .mypy_cache, .ruff_cache,
               .tox, *.egg-info
  files:       the output file itself, *.pyc/*.pyo, *.tsbuildinfo, *.log,
               and generated lockfiles (package-lock.json, yarn.lock,
               pnpm-lock.yaml) unless --include-lockfiles is passed
  binaries:    any file that does not decode as UTF-8 text

Usage:
    python scripts/generate_all_project.py [--output PATH] [--root PATH]
                                           [--include-lockfiles]
"""

from __future__ import annotations

import argparse
import sys
from datetime import UTC, datetime
from pathlib import Path

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    ".local",
    "node_modules",
    "dist",
    "build",
    "target",
    ".next",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".tox",
}

TEXT_SUFFIXES = {
    ".py",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".mjs",
    ".cjs",
    ".json",
    ".md",
    ".yml",
    ".yaml",
    ".toml",
    ".ini",
    ".cfg",
    ".sh",
    ".ps1",
    ".css",
    ".html",
    ".sql",
    ".txt",
    ".service",
}

TEXT_FILENAMES = {".gitignore", ".env.example", ".dockerignore"}

LOCKFILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}

SKIP_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".tsbuildinfo",
    ".log",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".ico",
    ".woff",
    ".woff2",
}


def fence_for(content: str) -> str:
    """Pick a backtick fence longer than any run inside the content."""
    longest = 0
    run = 0
    for ch in content:
        run = run + 1 if ch == "`" else 0
        longest = max(longest, run)
    return "`" * max(3, longest + 1)


def language_for(path: Path) -> str:
    suffix = path.suffix.lstrip(".").lower()
    mapping = {"yml": "yaml", "ps1": "powershell", "sh": "bash", "md": "markdown"}
    return mapping.get(suffix, suffix)


def collect(root: Path, output: Path, include_lockfiles: bool) -> tuple[list[Path], int]:
    files: list[Path] = []
    skipped_binary = 0
    for path in sorted(root.rglob("*")):
        if any(part in EXCLUDED_DIRS or part.endswith(".egg-info") for part in path.relative_to(root).parts):
            continue
        if path.is_dir():
            continue
        if path.resolve() == output.resolve():
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        if path.name in LOCKFILES and not include_lockfiles:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in TEXT_FILENAMES:
            continue
        try:
            path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            skipped_binary += 1
            continue
        files.append(path)
    return files, skipped_binary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="repository root (default: parent of scripts/)")
    parser.add_argument("--output", default=None, help="output file (default: <root>/all_project_latch.md)")
    parser.add_argument("--include-lockfiles", action="store_true", help="include generated lockfiles")
    args = parser.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    output = Path(args.output).resolve() if args.output else root / "all_project_latch.md"

    files, skipped_binary = collect(root, output, args.include_lockfiles)

    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    lines: list[str] = [
        "# Latch — complete project snapshot",
        "",
        f"Generated: {generated_at} by `scripts/generate_all_project.py`.",
        "",
        "Excludes caches and temporary/build artifacts: `.git`, `.venv`, `.local`,",
        "`node_modules`, `dist`, `build`, `__pycache__`, `.pytest_cache`, `.mypy_cache`,",
        "`.ruff_cache`, `*.egg-info`, `*.pyc`, `*.tsbuildinfo`, `*.log`, binary files,",
        "and generated lockfiles (pass `--include-lockfiles` to include them).",
        "",
        f"Files included: **{len(files)}** (binary files skipped: {skipped_binary}).",
        "",
        "## Contents",
        "",
    ]
    for path in files:
        rel = path.relative_to(root).as_posix()
        lines.append(f"- [`{rel}`](#{rel})")
    lines.append("")

    total_lines = 0
    for path in files:
        rel = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        fence = fence_for(content)
        lines.append(f"## {rel}")
        lines.append("")
        lines.append(fence + language_for(path))
        lines.append(content.rstrip("\n"))
        lines.append(fence)
        lines.append("")
        total_lines += content.count("\n") + 1

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    size_mb = output.stat().st_size / (1024 * 1024)
    print(f"wrote {output} ({len(files)} files, {total_lines} content lines, {size_mb:.2f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## scripts/load_test.py

```py
"""Load test against a real database.

Creates N single-activity echo runs (or multi-activity workflows), drains
them with K in-process workers, and reports measured throughput/latency
derived from database timestamps. Hardware conditions are printed in the
report; numbers are measured, never invented.

Usage: python scripts/load_test.py --runs 200 --activities 3 --workers 4
Requires DATABASE_URL (migrated). Uses its own tenant slug `loadtest`.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import platform
import statistics
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402


async def main_async(args) -> dict:
    from latch import engine
    from latch.config import Settings
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.handlers import builtin_handlers
    from latch.models import Tenant, User, WorkflowRun
    from latch.security import hash_password
    from latch.worker import Worker

    factory = get_session_factory()
    db = factory()
    try:
        tenant = db.execute(select(Tenant).where(Tenant.slug == "loadtest")).scalar_one_or_none()
        if tenant is None:
            tenant = Tenant(name="Load Test", slug="loadtest")
            db.add(tenant)
            db.flush()
            db.add(
                User(
                    tenant_id=tenant.id,
                    email="load@loadtest.test",
                    password_hash=hash_password("load-test-password-1"),
                    role="admin",
                )
            )
            db.commit()
        activities = [
            {"id": f"a{i}", "type": "echo", "input": {"i": i}, **({"depends_on": [f"a{i-1}"]} if i else {})}
            for i in range(args.activities)
        ]
        specs, _ = validate_definition("load-wf", activities)
        definition = engine.create_definition(
            db,
            tenant_id=tenant.id,
            workflow_id="load-wf",
            name="Load WF",
            description=None,
            timeout_seconds=None,
            specs=specs,
            created_by=None,
        )
        db.commit()
        run_ids = []
        started = time.perf_counter()
        for n in range(args.runs):
            run, _ = engine.start_run(
                db,
                tenant_id=tenant.id,
                definition=definition,
                run_input={},
                idempotency_key=f"load-{args.mark}-{n}",
                actor="load-test",
            )
            run_ids.append(run.id)
        db.commit()
        created_at = time.perf_counter() - started
    finally:
        db.close()

    settings = Settings(
        worker_tenant_id=str(tenant.id),
        worker_concurrency=args.workers,
        lease_seconds=60,
        heartbeat_seconds=10,
        claim_poll_seconds=0.02,
        reconcile_seconds=5,
    )
    workers = [
        Worker(
            builtin_handlers(),
            settings=settings,
            worker_id=f"load-{i}-{uuid.uuid4().hex[:8]}",
        )
        for i in range(args.workers)
    ]
    for w in workers:
        await w.register()

    def all_terminal() -> bool:
        db = factory()
        try:
            for rid in run_ids:
                row = db.get(WorkflowRun, rid)
                if not row or row.status not in ("COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"):
                    return False
            return True
        finally:
            db.close()

    async def worker_loop(w):
        while not all_terminal():
            task = await w.claim_one()
            if task is None:
                await asyncio.sleep(0.05)
                continue
            await w._execute(task)

    t0 = time.perf_counter()
    await asyncio.wait_for(asyncio.gather(*(worker_loop(w) for w in workers)), timeout=args.timeout)
    elapsed = time.perf_counter() - t0

    db = factory()
    latencies_ms = []
    completed = 0
    try:
        for rid in run_ids:
            row = db.get(WorkflowRun, rid)
            if row.status == "COMPLETED" and row.started_at and row.finished_at:
                completed += 1
                latencies_ms.append((row.finished_at - row.created_at).total_seconds() * 1000)
    finally:
        db.close()

    def pct(p):
        if not latencies_ms:
            return None
        s = sorted(latencies_ms)
        return round(s[min(len(s) - 1, int(p * len(s)))], 3)

    return {
        "runs_requested": args.runs,
        "activities_per_run": args.activities,
        "workers": args.workers,
        "completed": completed,
        "creation_seconds": round(created_at, 3),
        "drain_seconds": round(elapsed, 3),
        "throughput_runs_per_second": round(completed / elapsed, 2) if elapsed else None,
        "latency_ms": {
            "min": round(min(latencies_ms), 3) if latencies_ms else None,
            "mean": round(statistics.mean(latencies_ms), 3) if latencies_ms else None,
            "p50": pct(0.50),
            "p95": pct(0.95),
            "max": round(max(latencies_ms), 3) if latencies_ms else None,
        },
        "platform": platform.platform(),
        "python": platform.python_version(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=100)
    parser.add_argument("--activities", type=int, default=1)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--mark", default=str(int(time.time())))
    args = parser.parse_args()
    report = asyncio.run(main_async(args))
    print(json.dumps(report, indent=2))
    return 0 if report["completed"] == report["runs_requested"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/seed_demo_data.py

```py
"""Seed a small demo tenant/workflow/run into DATABASE_URL (idempotent).

Used by CI before the backup/restore drill so verification runs on
non-empty tables, and handy for a first manual look at a fresh database.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402


def main() -> int:
    from latch import engine
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.models import Tenant, User
    from latch.security import hash_password

    db = get_session_factory()()
    try:
        tenant = db.execute(select(Tenant).where(Tenant.slug == "seedco")).scalar_one_or_none()
        if tenant is None:
            tenant = Tenant(name="Seed Co", slug="seedco")
            db.add(tenant)
            db.flush()
            db.add(
                User(
                    tenant_id=tenant.id,
                    email="admin@seedco.test",
                    password_hash=hash_password("seed-password-1"),
                    role="admin",
                )
            )
            db.commit()
        specs, _ = validate_definition("seed-wf", [{"id": "a", "type": "echo", "input": {"seed": True}}])
        definition = engine.create_definition(
            db,
            tenant_id=tenant.id,
            workflow_id="seed-wf",
            name="Seed workflow",
            description="Seeded by scripts/seed_demo_data.py",
            timeout_seconds=None,
            specs=specs,
            created_by=None,
        )
        run, created = engine.start_run(
            db,
            tenant_id=tenant.id,
            definition=definition,
            run_input={},
            idempotency_key="seed-run-1",
            actor="seed-script",
        )
        db.commit()
        print(f"seeded tenant=seedco run={run.id} created={created}")
        return 0
    finally:
        db.close()


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/seed_portfolio_demo.py

```py
"""Seed an isolated, clearly-labeled synthetic demo tenant via the real engine.

Tenant: slug ``demo`` (name "Latch Demo (synthetic)") — safe to reset at any
time; production tenants are untouched. Re-running deletes and recreates the
demo tenant deterministically (same definitions, users, and run shapes).

Users (demo only):
  demo-admin@latch.demo  / demo-admin-password-1   (admin)
  visitor@latch.demo     / visitor-password-1      (viewer, read-only)

Populates through the actual engine + a real in-process worker drain:
  - order-fulfilment definition + a COMPLETED run (with one payment retry)
  - approval-flow definition + a run parked on wait_signal (Approvals inbox)
  - failing-job definition + a DEAD_LETTER run (Dead letter page)
  - a cancelled run, a schedule-fired completed run (Schedules page)
  - a demo worker registration, a webhook notification channel, pending
    outbox events from the completions, quotas (100/day, 10 active)

Usage: python scripts/seed_portfolio_demo.py [--database-url URL]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


async def _drain(worker, max_rounds: int = 100) -> int:
    executed = 0
    for _ in range(max_rounds):
        task = await worker.claim_one()
        if task is None:
            return executed
        await worker._execute(task)
        executed += 1
    return executed


async def amain(database_url: str) -> dict:
    os.environ["DATABASE_URL"] = database_url
    from sqlalchemy import delete, select, update

    from latch import engine
    from latch.config import Settings
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.handlers import builtin_handlers
    from latch.models import (
        ActivityRun,
        ApiKey,
        NotificationChannel,
        Schedule,
        Tenant,
        User,
    )
    from latch.security import hash_password, new_api_key
    from latch.worker import Worker

    factory = get_session_factory()

    # --- reset demo tenant (cascades to all its data) ---------------------
    db = factory()
    try:
        db.execute(delete(Tenant).where(Tenant.slug == "demo"))
        db.commit()
        tenant = Tenant(
            name="Latch Demo (synthetic)",
            slug="demo",
            max_runs_per_day=100,
            max_active_runs=10,
        )
        db.add(tenant)
        db.flush()
        admin = User(
            tenant_id=tenant.id,
            email="demo-admin@latch.demo",
            password_hash=hash_password("demo-admin-password-1"),
            role="admin",
        )
        visitor = User(
            tenant_id=tenant.id,
            email="visitor@latch.demo",
            password_hash=hash_password("visitor-password-1"),
            role="viewer",
        )
        db.add_all([admin, visitor])
        db.commit()
        tenant_id = tenant.id
    finally:
        db.close()

    # --- definitions -------------------------------------------------------
    def define(workflow_id, name, activities, timeout=None):
        specs, _ = validate_definition(workflow_id, activities, timeout)
        s = factory()
        try:
            row = engine.create_definition(
                s,
                tenant_id=tenant_id,
                workflow_id=workflow_id,
                name=name,
                description=f"Demo workflow: {name}",
                timeout_seconds=timeout,
                specs=specs,
                created_by=None,
            )
            s.commit()
            return row
        finally:
            s.close()

    fast_retry = {"initial_delay_seconds": 0, "max_delay_seconds": 0, "multiplier": 1, "jitter": 0}
    order_def = define(
        "order-fulfilment",
        "Order fulfilment",
        [
            {"id": "validate", "type": "echo", "input": {"order": "1001"}},
            {
                "id": "charge",
                "type": "flaky",
                "input": {"fail_times": 1},
                "depends_on": ["validate"],
                "max_attempts": 3,
                "retry": fast_retry,
            },
            {"id": "ship", "type": "sleep", "input": {"seconds": 0.2}, "depends_on": ["charge"]},
        ],
    )
    approval_def = define(
        "approval-flow",
        "Approval flow",
        [
            {
                "id": "approve",
                "type": "wait_signal",
                "input": {
                    "signal": "approval",
                    "signal_timeout_seconds": 86400,
                    "on_signal_timeout": "continue",
                },
            },
            {"id": "done", "type": "upper", "input": {"text": "approved"}, "depends_on": ["approve"]},
        ],
    )
    report_def = define(
        "nightly-report",
        "Nightly report",
        [
            {"id": "collect", "type": "echo", "input": {"report": "sales"}},
            {"id": "summarize", "type": "upper", "input": {"text": "done"}, "depends_on": ["collect"]},
        ],
    )
    failing_def = define(
        "failing-job",
        "Failing job (demo)",
        [
            {
                "id": "flaky",
                "type": "flaky",
                "input": {"fail_times": 99},
                "max_attempts": 2,
                "retry": fast_retry,
            },
        ],
    )

    # --- worker -------------------------------------------------------------
    settings = Settings(
        database_url=database_url,
        worker_tenant_id=str(tenant_id),
        lease_seconds=30,
        heartbeat_seconds=5,
        claim_poll_seconds=0.05,
    )
    worker = Worker(
        builtin_handlers(),
        settings=settings,
        worker_id="demo-worker-01",
    )
    await worker.register()

    def start(definition, key, run_input=None):
        s = factory()
        try:
            run, _created = engine.start_run(
                s,
                tenant_id=tenant_id,
                definition=definition,
                run_input=run_input or {},
                idempotency_key=key,
                actor="seed:demo",
            )
            s.commit()
            return run.id
        finally:
            s.close()

    def run_status(run_id):
        s = factory()
        try:
            from latch.models import WorkflowRun

            row = s.get(WorkflowRun, run_id)
            return row.status if row else None
        finally:
            s.close()

    # R1: order-fulfilment completes (payment retries once, then succeeds)
    start(order_def, "demo-order-1001", {"order_id": "1001"})
    await _drain(worker)

    # R2: approval-flow parks on the signal
    start(approval_def, "demo-approval-1")
    await _drain(worker)

    # R3: failing-job exhausts attempts -> DEAD_LETTER
    failing_run = start(failing_def, "demo-failing-1")
    for _ in range(4):
        await _drain(worker)
        s = factory()
        try:
            act = s.execute(select(ActivityRun).where(ActivityRun.run_id == failing_run)).scalar_one()
            if act.status == "RETRYING":
                s.execute(
                    update(ActivityRun)
                    .where(ActivityRun.id == act.id)
                    .values(next_attempt_at=engine.db_now(s))
                )
                s.commit()
            else:
                break
        finally:
            s.close()

    # R4: a cancelled run
    cancelled_run = start(order_def, "demo-order-cancelled")
    s = factory()
    try:
        from latch.models import WorkflowRun

        row = s.get(WorkflowRun, cancelled_run)
        engine.cancel_run(s, row, actor="seed:demo")
        s.commit()
    finally:
        s.close()

    # R5: schedule-fired nightly report (due now -> fires -> completes)
    s = factory()
    try:
        schedule = Schedule(
            tenant_id=tenant_id,
            workflow_id="nightly-report",
            version=None,
            cron_expression="0 2 * * *",
            input={},
            enabled=True,
            next_run_at=engine.db_now(s),
        )
        s.add(schedule)
        s.commit()
        schedule_id = schedule.id
        engine.process_schedules(s)
        s.commit()
    finally:
        s.close()
    await _drain(worker)

    # --- notification channel + demo API key --------------------------------
    db = factory()
    try:
        db.add(
            NotificationChannel(
                tenant_id=tenant_id,
                name="Demo webhook (example.com)",
                kind="webhook",
                target="https://example.com/latch-demo-hook",
                secret="demo-webhook-secret",
                events=["run.completed", "run.failed"],
            )
        )
        plaintext, prefix, key_hash = new_api_key()
        db.add(
            ApiKey(
                tenant_id=tenant_id,
                name="demo-scripting",
                key_hash=key_hash,
                prefix=prefix,
                role="operator",
            )
        )
        db.commit()
    finally:
        db.close()

    # --- summary via the same queries the UI uses ---------------------------
    db = factory()
    try:
        from latch.models import WorkflowRun

        runs = db.execute(
            select(WorkflowRun.id, WorkflowRun.workflow_id, WorkflowRun.status)
            .where(WorkflowRun.tenant_id == tenant_id)
            .order_by(WorkflowRun.created_at)
        ).all()
        sched = db.get(Schedule, schedule_id)
        summary = {
            "tenant_slug": "demo",
            "tenant_name": "Latch Demo (synthetic)",
            "admin": {"email": "demo-admin@latch.demo", "password": "demo-admin-password-1"},
            "visitor": {
                "email": "visitor@latch.demo",
                "password": "visitor-password-1",
                "role": "viewer (read-only)",
            },
            "demo_api_key_plaintext_shown_once": plaintext,
            "definitions": {
                "order-fulfilment": str(order_def.id),
                "approval-flow": str(approval_def.id),
                "nightly-report": str(report_def.id),
                "failing-job": str(failing_def.id),
            },
            "runs": [{"id": str(rid), "workflow_id": wf, "status": st} for rid, wf, st in runs],
            "schedule": {
                "id": str(schedule_id),
                "cron": sched.cron_expression if sched else None,
                "next_run_at": sched.next_run_at.isoformat() if sched and sched.next_run_at else None,
                "last_run_id": str(sched.last_run_id) if sched and sched.last_run_id else None,
            },
            "quotas": {"max_runs_per_day": 100, "max_active_runs": 10},
            "worker": "demo-worker-01 (registered at seed time; heartbeat ages in the UI)",
        }
        return summary
    finally:
        db.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database-url",
        default=os.environ.get("DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"),
    )
    args = parser.parse_args()
    summary = asyncio.run(amain(args.database_url))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## scripts/verify_demo_ui.py

```py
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
```

## sdk/typescript/examples/demo.mjs

```mjs
// TypeScript/JavaScript SDK demo against a running Latch API.
//   node sdk/typescript/examples/demo.mjs
// Env: LATCH_URL, LATCH_TENANT_SLUG, LATCH_EMAIL, LATCH_PASSWORD
import { LatchClient } from "../dist/index.js";

const client = new LatchClient(process.env.LATCH_URL ?? "http://127.0.0.1:8010");
const login = await client.login(
  process.env.LATCH_TENANT_SLUG ?? "mohamed",
  process.env.LATCH_EMAIL ?? "crisxr40@gmail.com",
  process.env.LATCH_PASSWORD ?? "LatchPass2026!",
);
client.setToken(login.access_token);
console.log("signed in:", login.user.email);

const workflowId = `ts-hello-${Date.now()}`;
const def = await client.createDefinition(workflowId, "TS Hello", [
  { id: "shout", type: "upper", input: { text: "hello from typescript" } },
]);
console.log(`definition published: ${def.workflow_id} v${def.version}`);

const run = await client.startRun(workflowId, { idempotencyKey: `ts-${Date.now()}` });
console.log(`run started: ${run.id} (${run.status})`);
const finished = await client.waitForRun(run.id, 120_000);
console.log(`run finished: ${finished.status}`, JSON.stringify(finished.output));
process.exit(finished.status === "COMPLETED" ? 0 : 1);
```

## sdk/typescript/package.json

```json
{
  "name": "latch-sdk",
  "version": "1.5.0",
  "description": "TypeScript client for the Latch durable workflow engine",
  "license": "MIT",
  "type": "module",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "default": "./dist/index.js"
    }
  },
  "files": [
    "dist"
  ],
  "scripts": {
    "build": "tsc",
    "typecheck": "tsc --noEmit"
  },
  "devDependencies": {
    "typescript": "5.7.2"
  },
  "engines": {
    "node": ">=18"
  }
}
```

## sdk/typescript/README.md

````markdown
# latch-sdk (TypeScript/JavaScript)

Zero-dependency client for the Latch durable workflow engine (Node 18+ / browsers).

```bash
npm install
npm run build
```

```ts
import { LatchClient } from "latch-sdk";

const client = new LatchClient("http://localhost:8000", { apiKey: "latch_..." });
const run = await client.startRun("order-fulfilment", {
  input: { order_id: "1001" },
  idempotencyKey: "order-1001", // safe to retry: never creates a duplicate run
});
const finished = await client.waitForRun(run.id);
console.log(finished.status, finished.output);
```

See `examples/demo.mjs` for a runnable end-to-end demo. API surface mirrors
the Python SDK (`src/latch_sdk`): definitions, runs, schedules, signals,
approvals inbox, notifications, quotas, platform tenants, MFA, and health.
````

## sdk/typescript/src/client.ts

````ts
/**
 * TypeScript client for the Latch durable workflow engine.
 *
 * Zero dependencies — uses global `fetch` (Node 18+ / browsers).
 *
 * ```ts
 * import { LatchClient } from "latch-sdk";
 * const client = new LatchClient("http://localhost:8000", { apiKey: "..." });
 * const run = await client.startRun("hello", { idempotencyKey: "order-1" });
 * const finished = await client.waitForRun(run.id);
 * ```
 */

export interface Page<T> {
  items: T[];
  total: number;
  limit: number;
  offset: number;
}

export interface Run {
  id: string;
  workflow_id: string;
  version: number;
  status: string;
  input: Record<string, unknown>;
  output: Record<string, unknown> | null;
  error: string | null;
  idempotency_key: string | null;
  [key: string]: unknown;
}

export interface Definition {
  id: string;
  workflow_id: string;
  version: number;
  name: string;
  [key: string]: unknown;
}

export class LatchError extends Error {
  readonly status: number;
  readonly code: string;
  readonly details: unknown;
  constructor(status: number, code: string, message: string, details?: unknown) {
    super(`${status} ${code}: ${message}`);
    this.name = "LatchError";
    this.status = status;
    this.code = code;
    this.details = details ?? null;
  }
}

export interface ActivitySpec {
  id: string;
  type: string;
  depends_on?: string[];
  input?: Record<string, unknown>;
  timeout_seconds?: number;
  max_attempts?: number;
  retry?: Record<string, unknown>;
}

const TERMINAL = new Set(["COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"]);

export class LatchClient {
  private readonly baseUrl: string;
  private token: string | null;
  private readonly maxRetries: number;
  private readonly retryBackoffMs: number;

  constructor(
    baseUrl = "http://localhost:8000",
    opts: { apiKey?: string; token?: string; maxRetries?: number; retryBackoffMs?: number } = {},
  ) {
    this.baseUrl = baseUrl.replace(/\/$/, "");
    this.token = opts.apiKey ?? opts.token ?? null;
    this.maxRetries = Math.max(0, opts.maxRetries ?? 2);
    this.retryBackoffMs = opts.retryBackoffMs ?? 200;
  }

  setToken(token: string): void {
    this.token = token;
  }

  private async request<T>(
    method: string,
    path: string,
    body?: unknown,
    extraHeaders: Record<string, string> = {},
  ): Promise<T> {
    const headers: Record<string, string> = { ...extraHeaders };
    if (this.token) headers["Authorization"] = `Bearer ${this.token}`;
    if (body !== undefined) headers["Content-Type"] = "application/json";
    // Retry transient failures (network errors, 5xx) with backoff; never 4xx.
    let resp: Response | undefined;
    let lastError: unknown;
    for (let attempt = 0; attempt <= this.maxRetries; attempt++) {
      try {
        resp = await fetch(`${this.baseUrl}${path}`, {
          method,
          headers,
          body: body === undefined ? undefined : JSON.stringify(body),
        });
      } catch (err) {
        lastError = err;
        if (attempt >= this.maxRetries) throw err;
        await new Promise((r) => setTimeout(r, this.retryBackoffMs * 2 ** attempt));
        continue;
      }
      if (resp.status >= 500 && attempt < this.maxRetries) {
        await new Promise((r) => setTimeout(r, this.retryBackoffMs * 2 ** attempt));
        continue;
      }
      break;
    }
    if (!resp) throw lastError instanceof Error ? lastError : new Error("request failed");
    if (resp.status === 204) return undefined as T;
    const data: unknown = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      const err = (data as { error?: { code?: string; message?: string; details?: unknown } }).error;
      throw new LatchError(resp.status, err?.code ?? "HTTP_ERROR", err?.message ?? resp.statusText, err?.details);
    }
    return data as T;
  }

  private async paged<T>(path: string, params: Record<string, string> = {}): Promise<T[]> {
    const out: T[] = [];
    let offset = 0;
    const limit = 200;
    for (;;) {
      const q = new URLSearchParams({ ...params, limit: String(limit), offset: String(offset) });
      const page = await this.request<Page<T>>("GET", `${path}?${q}`);
      out.push(...page.items);
      if (out.length >= page.total || page.items.length < limit) return out;
      offset += limit;
    }
  }

  // Auth -----------------------------------------------------------------
  health(): Promise<{ status: string }> {
    return this.request("GET", "/health/live");
  }
  ready(): Promise<{ status: string; database?: string }> {
    return this.request("GET", "/health/ready");
  }
  bootstrap(b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/auth/bootstrap", b);
  }
  async login(tenantSlug: string, email: string, password: string) {
    // Machine-client flow: POST /auth/token returns a bearer token.
    // Browsers use /auth/login and receive a cookie instead (separate contract).
    const resp = await this.request<Record<string, unknown>>("POST", "/api/v1/auth/token", {
      tenant_slug: tenantSlug,
      email,
      password,
    });
    if (resp["mfa_required"]) {
      throw new LatchError(401, "MFA_REQUIRED", "MFA verification required", {
        mfa_ticket: resp["mfa_ticket"] as string,
      });
    }
    return resp;
  }
  mfaSetup() {
    return this.request<{ secret: string; otpauth_uri: string }>("POST", "/api/v1/auth/mfa/setup");
  }
  mfaConfirm(code: string) {
    return this.request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/confirm", { code });
  }
  mfaVerify(ticket: string, code: string) {
    return this.request<Record<string, unknown>>(
      "POST",
      "/api/v1/auth/mfa/verify",
      { ticket, code },
      { "X-Latch-Client": "machine" },
    );
  }
  mfaDisable(password: string) {
    return this.request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/disable", { password });
  }
  requestPasswordReset(tenantSlug: string, email: string) {
    return this.request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/request", {
      tenant_slug: tenantSlug,
      email,
    });
  }
  confirmPasswordReset(token: string, newPassword: string) {
    return this.request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/confirm", {
      token,
      new_password: newPassword,
    });
  }
  logout(): Promise<void> {
    return this.request("POST", "/api/v1/auth/logout");
  }
  me(): Promise<Record<string, unknown>> {
    return this.request("GET", "/api/v1/me");
  }
  changePassword(currentPassword: string, newPassword: string) {
    return this.request<{ ok: boolean }>("POST", "/api/v1/auth/change-password", {
      current_password: currentPassword,
      new_password: newPassword,
    });
  }
  oidcConfigured(): Promise<{ enabled: boolean }> {
    return this.request("GET", "/api/v1/auth/oidc/configured");
  }
  oidcLoginUrl(tenantSlug: string): string {
    return `${this.baseUrl}/api/v1/auth/oidc/login?tenant_slug=${encodeURIComponent(tenantSlug)}`;
  }

  // Users & API keys ------------------------------------------------------
  createUser(email: string, password: string, role: string = "viewer") {
    return this.request<Record<string, unknown>>("POST", "/api/v1/users", { email, password, role });
  }
  listUsers() {
    return this.paged<Record<string, unknown>>("/api/v1/users");
  }
  createApiKey(name: string, role = "operator", expiresDays?: number) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/api-keys", {
      name,
      role,
      ...(expiresDays ? { expires_days: expiresDays } : {}),
    });
  }
  listApiKeys() {
    return this.paged<Record<string, unknown>>("/api/v1/api-keys");
  }
  revokeApiKey(id: string): Promise<void> {
    return this.request("DELETE", `/api/v1/api-keys/${id}`);
  }

  // Definitions ----------------------------------------------------------
  createDefinition(
    workflowId: string,
    name: string,
    activities: ActivitySpec[],
    opts: { description?: string; timeoutSeconds?: number } = {},
  ) {
    return this.request<Definition>("POST", "/api/v1/workflow-definitions", {
      workflow_id: workflowId,
      name,
      activities,
      ...(opts.description ? { description: opts.description } : {}),
      ...(opts.timeoutSeconds ? { timeout_seconds: opts.timeoutSeconds } : {}),
    });
  }
  listDefinitions(workflowId?: string) {
    return this.paged<Definition>("/api/v1/workflow-definitions", workflowId ? { workflow_id: workflowId } : {});
  }
  getDefinition(id: string) {
    return this.request<Definition>("GET", `/api/v1/workflow-definitions/${id}`);
  }
  listVersions(workflowId: string) {
    return this.paged<Definition>(`/api/v1/workflows/${workflowId}/versions`);
  }
  getWorkflow(workflowId: string) {
    return this.request<Definition>("GET", `/api/v1/workflows/${workflowId}`);
  }
  rollbackWorkflow(workflowId: string, version: number) {
    return this.request<Definition>("POST", `/api/v1/workflows/${workflowId}/rollback`, { version });
  }

  // Runs -------------------------------------------------------------------
  startRun(
    workflowId: string,
    opts: { input?: Record<string, unknown>; version?: number; idempotencyKey?: string } = {},
  ) {
    return this.request<Run>("POST", "/api/v1/runs", {
      workflow_id: workflowId,
      input: opts.input ?? {},
      ...(opts.version !== undefined ? { version: opts.version } : {}),
      ...(opts.idempotencyKey ? { idempotency_key: opts.idempotencyKey } : {}),
    });
  }
  getRun(id: string) {
    return this.request<Run>("GET", `/api/v1/runs/${id}`);
  }
  listRuns(opts: { status?: string; workflowId?: string } = {}) {
    const params: Record<string, string> = {};
    if (opts.status) params["status"] = opts.status;
    if (opts.workflowId) params["workflow_id"] = opts.workflowId;
    return this.paged<Run>("/api/v1/runs", params);
  }
  cancelRun(id: string) {
    return this.request<Run>("POST", `/api/v1/runs/${id}/cancel`);
  }
  retryRun(id: string) {
    return this.request<Run>("POST", `/api/v1/runs/${id}/retry`);
  }
  signalRun(id: string, payload: Record<string, unknown> = {}, signal?: string) {
    return this.request<Run>("POST", `/api/v1/runs/${id}/signal`, {
      payload,
      ...(signal ? { signal } : {}),
    });
  }
  runEvents(id: string) {
    return this.paged<Record<string, unknown>>(`/api/v1/runs/${id}/events`);
  }
  async waitForRun(id: string, timeoutMs = 300_000, pollMs = 500): Promise<Run> {
    const deadline = Date.now() + timeoutMs;
    for (;;) {
      const run = await this.getRun(id);
      if (TERMINAL.has(run.status)) return run;
      if (Date.now() > deadline) throw new Error(`run ${id} did not finish within ${timeoutMs}ms (status=${run.status})`);
      await new Promise((r) => setTimeout(r, pollMs));
    }
  }

  // Schedules / signals -----------------------------------------------------
  createSchedule(workflowId: string, cron: string, opts: { input?: Record<string, unknown>; version?: number } = {}) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/schedules", {
      workflow_id: workflowId,
      cron,
      input: opts.input ?? {},
      ...(opts.version !== undefined ? { version: opts.version } : {}),
    });
  }
  listSchedules() {
    return this.paged<Record<string, unknown>>("/api/v1/schedules");
  }
  setScheduleEnabled(id: string, enabled: boolean) {
    return this.request<Record<string, unknown>>("PATCH", `/api/v1/schedules/${id}`, { enabled });
  }
  deleteSchedule(id: string): Promise<void> {
    return this.request("DELETE", `/api/v1/schedules/${id}`);
  }
  pendingSignals() {
    return this.paged<Record<string, unknown>>("/api/v1/signals/pending");
  }
  deliverSignal(activityPk: string, payload: Record<string, unknown> = {}) {
    return this.request<Run>("POST", `/api/v1/signals/activities/${activityPk}/deliver`, { payload });
  }

  // Operations ---------------------------------------------------------------
  listWorkers() {
    return this.paged<Record<string, unknown>>("/api/v1/workers");
  }
  queueHealth() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/queue/health");
  }
  deadLetter() {
    return this.paged<Record<string, unknown>>("/api/v1/queue/dead-letter");
  }
  usage() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/tenants/me/usage");
  }
  setQuotas(b: { max_runs_per_day?: number; max_active_runs?: number }) {
    return this.request<Record<string, unknown>>("PATCH", "/api/v1/tenants/me/quotas", b);
  }
  outbox(status?: string) {
    return this.paged<Record<string, unknown>>("/api/v1/outbox", status ? { status } : {});
  }
  listNotifications() {
    return this.paged<Record<string, unknown>>("/api/v1/notifications");
  }
  createNotification(b: { name: string; kind: string; target: string; secret?: string; events?: string[] }) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/notifications", b);
  }
  deleteNotification(id: string): Promise<void> {
    return this.request("DELETE", `/api/v1/notifications/${id}`);
  }
  runRetention(days: number) {
    return this.request<{ deleted_runs: number; retention_days: number }>("POST", "/api/v1/admin/retention/run", { days });
  }
  listPlatformTenants() {
    return this.request<Page<Record<string, unknown>>>("GET", "/api/v1/platform/tenants");
  }
  createPlatformTenant(b: { name: string; slug: string; admin_email: string; admin_password: string }) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/platform/tenants", b);
  }
  setTenantSuspended(id: string, suspended: boolean) {
    return this.request<Record<string, unknown>>("PATCH", `/api/v1/platform/tenants/${id}`, { suspended });
  }
  settings() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/settings");
  }
  metrics() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/metrics");
  }
}
````

## sdk/typescript/src/index.ts

```ts
export { LatchClient, LatchError } from "./client.js";
export type { ActivitySpec, Definition, Page, Run } from "./client.js";
```

## sdk/typescript/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM"],
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "declaration": true,
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src"]
}
```

## SECURITY.md

```markdown
# Latch Security

## Authentication contracts (browser ≠ machine)

Latch deliberately separates browser authentication from machine authentication:

- **Browser (web UI):** password/OIDC login creates a server-side session and
  sets it as an **HttpOnly cookie** (`latch_session`, `SameSite=Lax` by
  default, `Secure` in production, explicit `Path=/` and expiry). Browser
  login/bootstrap/MFA responses contain **no bearer token** — only tenant/user
  data. The frontend stores no tokens in `localStorage`/`sessionStorage` and
  never receives tokens in URLs. Cookie-authenticated mutations require the
  double-submit `X-CSRF-Token` header (the readable `latch_csrf` cookie).
- **Machine clients (SDK/CLI):** `POST /api/v1/auth/token` returns a bearer
  `access_token` for `Authorization` headers, or use API keys. Bearer flows
  are exempt from CSRF (no ambient credentials). The two flows never mix:
  a browser session token obtained via the token endpoint is still a session
  row server-side, but browsers are never handed one.

## Authentication details

- **Passwords:** PBKDF2-HMAC-SHA256, 600k iterations, per-password salt
  (`latch.security`), constant-time verification.
- **Sessions:** opaque tokens, only SHA-256 hashes stored, expiry
  (`LATCH_SESSION_TTL_DAYS`, default 7) and revocation on logout/password
  change. Changing a password revokes the user's other sessions.
- **API keys:** `latch_<prefix>_<secret>`; only the SHA-256 hash is stored.
  Plaintext is returned **once** at creation. Keys support roles, expiry, and
  immediate revocation; revoked/expired keys are rejected everywhere.
- **Bootstrap:** the first tenant/admin (also platform admin) may be created
  only while no tenant exists (`BOOTSTRAP_CLOSED` afterwards).

## MFA and SSO

- **TOTP MFA** is opt-in per user (Settings). Secrets are Fernet-encrypted
  at rest with `LATCH_TOTP_ENCRYPTION_KEY`; enrollment refuses to run
  without a configured key. Password login for MFA users returns a
  short-lived ticket; a session is issued only after a valid code.
  Changing/disabling MFA requires the account password.
- **OIDC SSO** (when configured) uses the authorization-code flow with
  PKCE (S256), `nonce`, and a one-time, expiring state row.
  ID tokens are verified against the issuer's JWKS (RS256: signature,
  issuer, audience, expiry, nonce, authorized party). Identity resolution
  is by **stable `(issuer, subject)` pair only** — email strings are never
  used to attach an external identity to an existing account. New subjects
  are provisioned (when `OIDC_AUTO_PROVISION=true`) as least-privilege
  **viewer** users. In production the issuer must be HTTPS; startup refuses
  an insecure issuer.
- **Platform admins** (`is_platform_admin`, granted to the first bootstrap
  admin) administer all tenants (create/suspend/quotas). Suspended tenants
  are rejected at authentication for both sessions and API keys.

## Authorization

Roles per tenant: `admin` (users + API keys + operations), `operator`
(definitions, runs, cancel/retry, signals), `viewer` (read-only). Enforced
server-side on every endpoint; the web UI hiding controls is cosmetic only
(403 `FORBIDDEN`). CSRF is enforced server-side for cookie mutations.

## Tenant isolation

Every tenant-owned query filters by the principal's `tenant_id`. Foreign IDs
return 404 (no existence leak). Adversarial cross-tenant tests cover runs,
definitions, events, cancel/retry, schedules, signals, quotas, notifications,
and platform endpoints (`tests/integration/`).

## Input & data protection

- Pydantic validation on all request bodies; definition graphs are validated
  for cycles, unknown/duplicate dependencies, bounds, and payload size caps.
- SQLAlchemy parameterized queries everywhere (no string SQL with user data).
- Activity inputs/outputs are size-capped (`LATCH_MAX_PAYLOAD_BYTES`).
- Logs and stored event payloads redact keys named
  password/secret/token/api_key/authorization/access_token. Auth responses
  are `Cache-Control: no-store`.
- Security headers: `nosniff`, frame deny, referrer policy,
  `Content-Security-Policy: default-src 'none'` on API responses. CORS is an
  explicit allowlist (`LATCH_CORS_ORIGINS`); wildcard origins are refused at
  startup in production.
- Per-IP rate limiting (`LATCH_RATE_LIMIT_PER_MINUTE`) backed by PostgreSQL
  fixed-window counters (`LATCH_RATE_LIMIT_BACKEND=database`, the default),
  shared correctly across API replicas; `memory` remains available for
  single-process deployments. The limiter fails open (logged) if its table
  is unreachable.
- **Outbound SSRF guard:** webhook/Slack targets are validated at connection
  time by a pinned-IP connector (`latch/httpsec.py`): one resolution,
  every resolved IP checked, connection made to the validated IP with TLS
  SNI + hostname verification intact, redirects never followed, response
  bodies bounded. Link-local/reserved/metadata ranges are always blocked;
  private/loopback require `LATCH_WEBHOOK_ALLOW_PRIVATE=true` (development).
  Webhook payloads are HMAC-SHA256 signed when a secret is configured
  (comma-separated lists support rotation: the first secret signs).

## Production startup refusal

With `LATCH_ENVIRONMENT=production` the API refuses to start when: cookie
`Secure` is off, cookie `SameSite` is not `lax`/`strict`, CORS contains a
wildcard, or a configured OIDC issuer is not HTTPS. Missing MFA/webhook
secrets log loud warnings. Local development (`development`) keeps the
relaxed defaults (plain-HTTP cookies) without weakening production.

## Secrets management

Never commit `.env`. Use `.env.example` as the template; inject real secrets
via your platform's secret manager. The database password lives only inside
`DATABASE_URL`.

## Known limitations

- TLS must be terminated at your reverse proxy in production; Latch serves
  plain HTTP itself and never trusts `X-Forwarded-*` headers.
- Rate limiting **fails closed for authentication-sensitive operations**
  (login, token issuance, MFA, password reset/change, bootstrap): if the
  limiter store is unavailable they return 503 instead of proceeding
  uncounted; other routes fail open (logged + counted). Keep PostgreSQL
  highly available and also enforce limits at the edge.
- Bearer tokens (API keys / token-endpoint sessions) must be protected in
  transit (TLS) and at rest by clients; XSS in a *different* origin cannot
  read the HttpOnly cookie, but remains a reason to keep the UI patched.
- Workflow inputs may contain sensitive business data: restrict DB access,
  back up securely, and apply retention policies (see OPERATIONS.md).

## Reporting

Report vulnerabilities privately to the maintainers; do not open public
issues with exploit details for unpatched flaws.
```

## src/latch/__init__.py

```py
"""Latch — PostgreSQL-backed durable workflow execution engine."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version


def _detect_version() -> str:
    try:
        return version("latch")
    except PackageNotFoundError:  # pragma: no cover - source tree without install
        return "0.0.0-dev"


__version__ = _detect_version()
```

## src/latch/api.py

```py
"""HTTP API: authenticated, tenant-scoped, consistent error envelope."""

from __future__ import annotations

import asyncio
import secrets
import uuid
from datetime import UTC, datetime, timedelta
from typing import Any

from fastapi import Depends, FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse, RedirectResponse, Response
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

from latch import ratelimit
from latch.cron import CronSchedule
from latch.httpsec import url_block_reason

try:  # OpenTelemetry is optional; no-op tracer when not configured.
    from opentelemetry import trace as _otel_trace  # type: ignore

    tracer = _otel_trace.get_tracer("latch")
except Exception:  # pragma: no cover
    tracer = None  # type: ignore

from latch import engine
from latch.config import Settings, get_settings
from latch.db import get_engine, get_session_factory
from latch.domain import (
    InvalidTransition,
    ValidationFailed,
    validate_definition,
)
from latch.models import (
    ActivityRun,
    ApiKey,
    ExecutionEvent,
    MfaTicket,
    NotificationChannel,
    OidcState,
    OutboxEvent,
    PasswordReset,
    Schedule,
    Tenant,
    User,
    UserTotp,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)
from latch.models import (
    Session as DbSession,
)
from latch.observability import (
    configure_logging,
    configure_tracing,
    correlation_id_var,
    get_logger,
    log_event,
    new_correlation_id,
)
from latch.schemas import (
    ApiKeyIn,
    BootstrapIn,
    ChangePasswordIn,
    DefinitionIn,
    LoginIn,
    MfaCodeIn,
    MfaDisableIn,
    MfaVerifyIn,
    NotificationIn,
    PasswordResetConfirmIn,
    PasswordResetRequestIn,
    PlatformPatchIn,
    PlatformTenantIn,
    QuotasIn,
    RetentionIn,
    RollbackIn,
    ScheduleIn,
    SchedulePatchIn,
    SignalDeliverIn,
    SignalIn,
    StartRunIn,
    UserIn,
)
from latch.security import (
    Principal,
    hash_password,
    hash_secret,
    new_api_key,
    new_session_token,
    verify_password,
)
from latch.serializers import (
    _iso,
    activity_out,
    definition_out,
    event_out,
    key_out,
    outbox_out,
    paginate,
    run_out,
    schedule_out,
    tenant_out,
    user_out,
    worker_out,
)
from latch.totp import decrypt_secret, encrypt_secret, generate_secret, otpauth_uri
from latch.totp import verify as totp_verify

logger = get_logger("api")
ROLES = ("admin", "operator", "viewer")


class ApiError(Exception):
    def __init__(self, status: int, code: str, message: str, details: Any = None):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.details = details


def _err(status: int, code: str, message: str, details: Any = None) -> ApiError:
    return ApiError(status, code, message, details)


# ---------------------------------------------------------------------------
# Serializers
# ---------------------------------------------------------------------------


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    configure_logging(settings.log_level)
    configure_tracing("latch-api")
    if settings.environment == "production":
        # Fail closed: refuse to start with unsafe production auth config.
        problems: list[str] = []
        if "*" in settings.cors_origins:
            problems.append("wildcard CORS origins (LATCH_CORS_ORIGINS)")
        if not settings.cookie_secure:
            problems.append("session cookie not Secure (LATCH_COOKIE_SECURE)")
        if settings.cookie_samesite not in ("lax", "strict"):
            problems.append(f"cookie SameSite must be lax/strict (got {settings.cookie_samesite!r})")
        if settings.oidc_issuer_url and not settings.oidc_issuer_url.startswith("https://"):
            problems.append("OIDC issuer must use HTTPS in production")
        if settings.rate_limit_backend != "database":
            problems.append(
                "rate limiting must use the database backend in production (memory is single-process)"
            )
        if not (1 <= settings.session_ttl_days <= 30):
            problems.append(f"session TTL must be 1..30 days in production (got {settings.session_ttl_days})")
        if settings.webhook_allow_private:
            problems.append(
                "LATCH_WEBHOOK_ALLOW_PRIVATE grants blanket private access; "
                "use LATCH_WEBHOOK_ALLOW_HOSTS with exact internal hosts instead"
            )
        if problems:
            raise RuntimeError(
                "refusing to start with unsafe production configuration: " + "; ".join(problems)
            )
        if not settings.totp_encryption_configured:
            log_event(logger, 30, "config.production_mfa_not_configured")
        if settings.webhook_url and not settings.webhook_secret:
            log_event(logger, 30, "config.production_webhook_unsigned")
    from latch import __version__ as _version

    app = FastAPI(title="Latch", version=_version, description="Durable workflow execution engine")
    app.state.settings = settings

    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(settings.cors_origins),
        allow_credentials=True,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=[
            "Authorization",
            "Content-Type",
            "Idempotency-Key",
            "X-Correlation-ID",
            "X-CSRF-Token",
        ],
    )

    # -- middleware ------------------------------------------------------
    @app.middleware("http")
    async def observe(request: Request, call_next):
        cid = request.headers.get("X-Correlation-ID") or new_correlation_id()
        correlation_id_var.set(cid)
        # Per-IP fixed-window rate limiting via latch.ratelimit. Auth-sensitive
        # paths fail CLOSED (503) when the limiter store is unavailable;
        # other paths fail open. See latch/ratelimit.py for the full policy.
        bucket_key = request.client.host if request.client else "unknown"
        check_result = await asyncio.to_thread(
            ratelimit.check,
            backend=settings.rate_limit_backend,
            bucket_key=bucket_key,
            path=request.url.path,
            limit=settings.rate_limit_per_minute,
            session_factory=get_session_factory,
        )
        if check_result == "unavailable":
            resp = JSONResponse(
                status_code=503,
                content={
                    "error": {
                        "code": "RATE_LIMIT_UNAVAILABLE",
                        "message": "authentication temporarily unavailable; retry shortly",
                        "details": None,
                        "correlation_id": cid,
                    }
                },
            )
            resp.headers["X-Correlation-ID"] = cid
            return resp
        if check_result == "limited":
            resp = JSONResponse(
                status_code=429,
                content={
                    "error": {
                        "code": "RATE_LIMITED",
                        "message": "too many requests",
                        "details": None,
                        "correlation_id": cid,
                    }
                },
            )
            resp.headers["X-Correlation-ID"] = cid
            return resp
        span_cm = tracer.start_as_current_span("http.request") if tracer else None
        if span_cm is not None:
            with span_cm:
                response = await call_next(request)
        else:
            response = await call_next(request)
        response.headers["X-Correlation-ID"] = cid
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        if request.url.path.startswith("/api/v1/auth") or request.url.path == "/api/v1/me":
            response.headers["Cache-Control"] = "no-store"
        return response

    # -- error handling ----------------------------------------------------
    def error_body(code: str, message: str, details: Any = None) -> dict:
        return {
            "error": {
                "code": code,
                "message": message,
                "details": details,
                "correlation_id": correlation_id_var.get(),
            }
        }

    @app.exception_handler(ApiError)
    async def handle_api_error(_req: Request, exc: ApiError) -> JSONResponse:
        return JSONResponse(status_code=exc.status, content=error_body(exc.code, exc.message, exc.details))

    @app.exception_handler(ValidationFailed)
    async def handle_validation(_req: Request, exc: ValidationFailed) -> JSONResponse:
        return JSONResponse(status_code=422, content=error_body("VALIDATION_ERROR", str(exc), exc.details))

    @app.exception_handler(RequestValidationError)
    async def handle_pydantic(_req: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=422, content=error_body("VALIDATION_ERROR", "request validation failed", exc.errors())
        )

    @app.exception_handler(InvalidTransition)
    async def handle_transition(_req: Request, exc: InvalidTransition) -> JSONResponse:
        return JSONResponse(status_code=409, content=error_body("INVALID_TRANSITION", str(exc)))

    @app.exception_handler(StarletteHTTPException)
    async def handle_starlette(_req: Request, exc: StarletteHTTPException) -> JSONResponse:
        code = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}.get(exc.status_code, "HTTP_ERROR")
        return JSONResponse(status_code=exc.status_code, content=error_body(code, str(exc.detail)))

    @app.exception_handler(Exception)
    async def handle_unexpected(_req: Request, exc: Exception) -> JSONResponse:
        log_event(logger, 40, "api.unhandled_error", error=str(exc))
        return JSONResponse(status_code=500, content=error_body("INTERNAL_ERROR", "internal server error"))

    # -- dependencies --------------------------------------------------------
    def get_db():
        session = get_session_factory()()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    _CSRF_EXEMPT_PATHS = {
        "/api/v1/auth/login",
        "/api/v1/auth/bootstrap",
        "/api/v1/auth/mfa/verify",
    }

    def _session_principal(db: Session, token: str) -> Principal:
        token_hash = hash_secret(token)
        session_row = db.execute(
            select(DbSession).where(DbSession.token_hash == token_hash)
        ).scalar_one_or_none()
        if session_row is None or session_row.revoked_at is not None:
            raise _err(401, "UNAUTHENTICATED", "invalid or revoked session")
        if session_row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "session expired")
        user = db.get(User, session_row.user_id)
        tenant = db.get(Tenant, session_row.tenant_id)
        if user is None or tenant is None or not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        if tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "tenant is suspended")
        return Principal(
            tenant_id=user.tenant_id,
            tenant_slug=tenant.slug,
            role=user.role,
            user_id=user.id,
            user_email=user.email,
            session_id=session_row.id,
            is_platform_admin=bool(getattr(user, "is_platform_admin", False)),
        )

    def principal(request: Request, db: Session = Depends(get_db)) -> Principal:
        auth = request.headers.get("Authorization", "")
        cookie_token = request.cookies.get("latch_session")
        via_cookie = False
        if auth.lower().startswith("bearer "):
            token = auth[7:].strip()
            if not token:
                raise _err(401, "UNAUTHENTICATED", "empty bearer token")
        elif cookie_token:
            token = cookie_token
            via_cookie = True
        else:
            raise _err(401, "UNAUTHENTICATED", "missing credentials")
        token_hash = hash_secret(token)
        if token.startswith("latch_") and not token.startswith("latch_sess_"):
            key = db.execute(select(ApiKey).where(ApiKey.key_hash == token_hash)).scalar_one_or_none()
            if key is None or key.revoked_at is not None:
                raise _err(401, "UNAUTHENTICATED", "invalid or revoked API key")
            if key.expires_at is not None and key.expires_at <= datetime.now(UTC):
                raise _err(401, "UNAUTHENTICATED", "API key expired")
            tenant = db.get(Tenant, key.tenant_id)
            if tenant is None:
                raise _err(401, "UNAUTHENTICATED", "tenant not found")
            if tenant.suspended_at is not None:
                raise _err(401, "UNAUTHENTICATED", "tenant is suspended")
            key.last_used_at = datetime.now(UTC)
            db.flush()
            return Principal(
                tenant_id=key.tenant_id, tenant_slug=tenant.slug, role=key.role, api_key_id=key.id
            )
        # Session token (Bearer for SDK/API clients, cookie for browsers).
        if via_cookie:
            _enforce_csrf(request, token)
        return _session_principal(db, token)

    def _enforce_csrf(request: Request, session_token: str) -> None:
        """Double-submit CSRF check for cookie-authenticated mutations.

        Bearer-authenticated requests are exempt (no ambient credentials):
        an attacker cannot attach them cross-site. Pre-session endpoints
        (login/bootstrap/MFA-verify) are exempt by path.
        """
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return
        if request.url.path in _CSRF_EXEMPT_PATHS:
            return
        expected = _csrf_for(session_token)
        provided = request.headers.get("X-CSRF-Token", "")
        import secrets as _secrets

        if not provided or not _secrets.compare_digest(provided, expected):
            raise _err(403, "CSRF_FAILED", "missing or invalid CSRF token")

    def require_platform(p: Principal = Depends(principal)) -> Principal:
        if not p.is_platform_admin:
            raise _err(403, "FORBIDDEN", "platform admin role required")
        return p

    def require_operator(p: Principal = Depends(principal)) -> Principal:
        if not p.can_operate:
            raise _err(403, "FORBIDDEN", "role does not permit this operation")
        return p

    def require_admin(p: Principal = Depends(principal)) -> Principal:
        if not p.is_admin:
            raise _err(403, "FORBIDDEN", "admin role required")
        return p

    SESSION_COOKIE = "latch_session"
    CSRF_COOKIE = "latch_csrf"

    def _csrf_for(session_token: str) -> str:
        return hash_secret(f"csrf:{session_token}")

    def _set_session_cookies(resp: Any, token: str) -> Any:
        max_age = settings.session_ttl_days * 86400
        resp.set_cookie(
            SESSION_COOKIE,
            token,
            httponly=True,
            secure=settings.cookie_secure,
            samesite=settings.cookie_samesite,
            path="/",
            max_age=max_age,
        )
        resp.set_cookie(
            CSRF_COOKIE,
            _csrf_for(token),
            httponly=False,  # JS must read it to send the double-submit header
            secure=settings.cookie_secure,
            samesite=settings.cookie_samesite,
            path="/",
            max_age=max_age,
        )
        resp.headers["Cache-Control"] = "no-store"
        return resp

    def _clear_session_cookies(resp: Any) -> Any:
        for name in (SESSION_COOKIE, CSRF_COOKIE):
            resp.set_cookie(
                name,
                "",
                httponly=name == SESSION_COOKIE,
                secure=settings.cookie_secure,
                samesite=settings.cookie_samesite,
                path="/",
                max_age=0,
            )
        return resp

    def _auth_response(
        db: Session, tenant: Tenant, user: User, status_code: int = 200, include_token: bool = False
    ) -> JSONResponse:
        """Browser auth payload PLUS HttpOnly cookie.

        The bearer token is NEVER returned to browsers (include_token
        defaults to False). Machine clients use POST /api/v1/auth/token,
        which explicitly opts into receiving a bearer token for API calls
        — a distinct contract from the browser cookie session.
        """
        token = _new_session(db, tenant.id, user.id)
        # Commit now: with BaseHTTPMiddleware the get_db dependency cleanup
        # (which commits) can run after the response reaches the client, and
        # the very next request must already see this session row.
        db.commit()
        payload: dict[str, Any] = {"tenant": tenant_out(tenant), "user": user_out(user)}
        if include_token:
            payload["access_token"] = token
            payload["token_type"] = "bearer"
        resp = JSONResponse(payload, status_code=status_code)
        return _set_session_cookies(resp, token)

    def _password_login(db: Session, tenant_slug: str, email: str, password: str, flow: str = "browser"):
        """Shared credential check for browser login and the token endpoint.

        Returns ("ok", (tenant, user)) or ("mfa", ticket). Raises ApiError
        for bad credentials / suspended tenants.
        """
        tenant = db.execute(select(Tenant).where(Tenant.slug == tenant_slug)).scalar_one_or_none()
        user = None
        if tenant is not None:
            user = db.execute(
                select(User).where(User.tenant_id == tenant.id, User.email == email)
            ).scalar_one_or_none()
        if user is None or not user.is_active or not verify_password(password, user.password_hash):
            raise _err(401, "UNAUTHENTICATED", "invalid credentials")
        assert tenant is not None and user is not None
        if tenant.suspended_at is not None:
            raise _err(403, "TENANT_SUSPENDED", "this tenant is suspended; contact your administrator")
        totp_row = db.get(UserTotp, user.id)
        if totp_row is not None and totp_row.enabled:
            ticket = secrets.token_urlsafe(32)
            db.add(
                MfaTicket(
                    token_hash=hash_secret(ticket),
                    user_id=user.id,
                    flow=flow,
                    expires_at=datetime.now(UTC) + timedelta(minutes=5),
                )
            )
            db.flush()
            return ("mfa", ticket)
        return ("ok", (tenant, user))

    def _new_session(db: Session, tenant_id: uuid.UUID, user_id: uuid.UUID) -> str:
        token = new_session_token()
        db.add(
            DbSession(
                tenant_id=tenant_id,
                user_id=user_id,
                token_hash=hash_secret(token),
                expires_at=datetime.now(UTC) + timedelta(days=settings.session_ttl_days),
            )
        )
        return token

    def _get_tenant_run(db: Session, p: Principal, run_id: str) -> WorkflowRun:
        try:
            rid = uuid.UUID(run_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "run not found") from None
        run = db.get(WorkflowRun, rid)
        if run is None or run.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "run not found")
        return run

    def _activities_for(db: Session, run_id: uuid.UUID) -> list[ActivityRun]:
        return list(
            db.execute(
                select(ActivityRun).where(ActivityRun.run_id == run_id).order_by(ActivityRun.created_at)
            ).scalars()
        )

    # -- health ---------------------------------------------------------------
    @app.get("/health/live")
    def live():
        from latch import __version__ as _v

        return {"status": "ok", "version": _v}

    @app.get("/health/ready")
    def ready():
        try:
            session = get_session_factory()()
            try:
                session.execute(select(func.now())).scalar_one()
            finally:
                session.close()
            return {"status": "ok", "database": "ok"}
        except Exception as exc:
            # Controlled response: never leak DSNs/hosts/SQL/internal paths.
            log_event(logger, 30, "health.ready_failed", error_class=type(exc).__name__)
            return JSONResponse(status_code=503, content={"status": "not_ready", "database": "error"})

    # -- auth -------------------------------------------------------------------
    @app.post("/api/v1/auth/bootstrap", status_code=201)
    def bootstrap(body: BootstrapIn, db: Session = Depends(get_db)):
        existing = db.execute(select(func.count()).select_from(Tenant)).scalar_one()
        if existing:
            raise _err(409, "BOOTSTRAP_CLOSED", "bootstrap is closed: a tenant already exists")
        if "@" not in body.admin_email:
            raise _err(422, "VALIDATION_ERROR", "admin_email must be an email address")
        tenant = Tenant(name=body.tenant_name, slug=body.tenant_slug)
        db.add(tenant)
        db.flush()
        user = User(
            tenant_id=tenant.id,
            email=body.admin_email,
            password_hash=hash_password(body.password),
            role="admin",
            is_platform_admin=True,  # first admin administers the platform
        )
        db.add(user)
        db.flush()
        return _auth_response(db, tenant, user, status_code=201)

    @app.post("/api/v1/auth/login")
    def login(body: LoginIn, db: Session = Depends(get_db)):
        """Browser login: sets the HttpOnly session cookie; the JSON body
        intentionally contains NO bearer token."""
        kind, value = _password_login(db, body.tenant_slug, body.email, body.password)
        if kind == "mfa":
            return {"mfa_required": True, "mfa_ticket": value}
        tenant, user = value
        return _auth_response(db, tenant, user)

    @app.post("/api/v1/auth/token")
    def token_login(body: LoginIn, db: Session = Depends(get_db)):
        """Machine-client login (SDK/CLI): returns a bearer access_token in
        JSON for API calls. This is the ONLY password flow that returns a
        token; browsers must use /auth/login (cookie). MFA-protected users
        receive the same mfa_required ticket shape and must complete
        /auth/mfa/verify (which returns a cookie-only browser response —
        machine clients should then re-call /auth/token is NOT supported;
        instead call /auth/mfa/verify with header to receive the token:
        see `include_token` handling in mfa_verify via `X-Latch-Client: machine`).
        """
        kind, value = _password_login(db, body.tenant_slug, body.email, body.password, flow="machine")
        if kind == "mfa":
            return {"mfa_required": True, "mfa_ticket": value}
        tenant, user = value
        return _auth_response(db, tenant, user, include_token=True)

    @app.post("/api/v1/auth/logout", status_code=204)
    def logout(request: Request, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.session_id is not None:
            row = db.get(DbSession, p.session_id)
            if row is not None:
                row.revoked_at = datetime.now(UTC)
                db.flush()
        return _clear_session_cookies(Response(status_code=204))

    @app.post("/api/v1/auth/change-password")
    def change_password(
        body: ChangePasswordIn, p: Principal = Depends(principal), db: Session = Depends(get_db)
    ):
        """Change the caller's password (session users only; API keys have none).
        Other sessions of this user are revoked so a leaked token dies with the change."""
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "password change requires a user session, not an API key")
        user = db.get(User, p.user_id)
        if user is None or not verify_password(body.current_password, user.password_hash):
            raise _err(401, "UNAUTHENTICATED", "current password is incorrect")
        user.password_hash = hash_password(body.new_password)
        db.flush()
        others = list(
            db.execute(
                select(DbSession).where(
                    DbSession.user_id == user.id,
                    DbSession.id != p.session_id,
                    DbSession.revoked_at.is_(None),
                )
            ).scalars()
        )
        for row in others:
            row.revoked_at = datetime.now(UTC)
        db.flush()
        return {"ok": True}

    @app.post("/api/v1/auth/password-reset/request")
    def password_reset_request(body: PasswordResetRequestIn, db: Session = Depends(get_db)):
        """Request a reset email. Always returns the same generic success
        shape (no account enumeration). The token is emailed only when SMTP
        is configured; the response never contains the token."""
        tenant = db.execute(select(Tenant).where(Tenant.slug == body.tenant_slug)).scalar_one_or_none()
        user = None
        if tenant is not None and tenant.suspended_at is None:
            user = db.execute(
                select(User).where(
                    User.tenant_id == tenant.id, User.email == body.email, User.is_active.is_(True)
                )
            ).scalar_one_or_none()
        if user is not None:
            token = secrets.token_urlsafe(32)
            db.execute(
                delete(PasswordReset).where(PasswordReset.user_id == user.id, PasswordReset.used_at.is_(None))
            )
            db.add(
                PasswordReset(
                    token_hash=hash_secret(token),
                    user_id=user.id,
                    expires_at=datetime.now(UTC) + timedelta(minutes=30),
                )
            )
            db.flush()
            if settings.smtp_host:
                import smtplib

                link = f"{settings.frontend_url}/reset-password?token={token}"
                message = (
                    f"Subject: [Latch] Reset your password\r\n"
                    f"From: {settings.smtp_from}\r\nTo: {user.email}\r\n\r\n"
                    f"Reset your Latch password (valid 30 minutes, single use):\n{link}\n"
                )
                try:
                    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10) as smtp:
                        if settings.smtp_use_tls:
                            smtp.starttls()
                        if settings.smtp_username:
                            smtp.login(settings.smtp_username, settings.smtp_password or "")
                        smtp.sendmail(settings.smtp_from, [user.email], message)
                except Exception as exc:
                    log_event(logger, 30, "password_reset_email_failed", error_class=type(exc).__name__)
            else:
                log_event(logger, 30, "password_reset_email_skipped_smtp_unconfigured")
        return {"ok": True}

    @app.post("/api/v1/auth/password-reset/confirm")
    def password_reset_confirm(body: PasswordResetConfirmIn, db: Session = Depends(get_db)):
        row = db.get(PasswordReset, hash_secret(body.token))
        if row is None or row.used_at is not None or row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "invalid or expired reset token")
        user = db.get(User, row.user_id)
        if user is None or not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        row.used_at = datetime.now(UTC)
        user.password_hash = hash_password(body.new_password)
        sessions = list(
            db.execute(
                select(DbSession).where(DbSession.user_id == user.id, DbSession.revoked_at.is_(None))
            ).scalars()
        )
        for s in sessions:
            s.revoked_at = datetime.now(UTC)
        db.flush()
        return {"ok": True}

    # -- MFA (TOTP) ---------------------------------------------------------
    def _require_mfa_configured() -> None:
        from latch.totp import encryption_key

        if encryption_key() is None:
            raise _err(503, "MFA_NOT_CONFIGURED", "set LATCH_TOTP_ENCRYPTION_KEY to enable MFA")

    @app.post("/api/v1/auth/mfa/setup")
    def mfa_setup(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        """Start MFA enrollment: returns the shared secret + otpauth URI.
        MFA becomes active only after /mfa/confirm succeeds."""
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "MFA requires a user session")
        _require_mfa_configured()
        secret = generate_secret()
        row = db.get(UserTotp, p.user_id)
        if row is None:
            row = UserTotp(user_id=p.user_id, secret_encrypted=encrypt_secret(secret), enabled=False)
            db.add(row)
        else:
            row.secret_encrypted = encrypt_secret(secret)
            row.enabled = False
            row.confirmed_at = None
        db.flush()
        return {
            "secret": secret,
            "otpauth_uri": otpauth_uri(secret, p.user_email or str(p.user_id)),
        }

    @app.post("/api/v1/auth/mfa/confirm")
    def mfa_confirm(body: MfaCodeIn, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "MFA requires a user session")
        _require_mfa_configured()
        row = db.get(UserTotp, p.user_id)
        if row is None:
            raise _err(409, "MFA_NOT_SETUP", "call /auth/mfa/setup first")
        if not totp_verify(decrypt_secret(row.secret_encrypted), body.code):
            raise _err(401, "UNAUTHENTICATED", "invalid verification code")
        row.enabled = True
        row.confirmed_at = datetime.now(UTC)
        db.flush()
        return {"ok": True, "enabled": True}

    @app.post("/api/v1/auth/mfa/disable")
    def mfa_disable(body: MfaDisableIn, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "MFA requires a user session")
        user = db.get(User, p.user_id)
        if user is None or not verify_password(body.password, user.password_hash):
            raise _err(401, "UNAUTHENTICATED", "password is incorrect")
        row = db.get(UserTotp, p.user_id)
        if row is not None:
            db.delete(row)
            db.flush()
        return {"ok": True, "enabled": False}

    @app.post("/api/v1/auth/mfa/verify")
    def mfa_verify(request: Request, body: MfaVerifyIn, db: Session = Depends(get_db)):
        """Second factor: exchange a login ticket + TOTP code for a session."""
        ticket_row = db.get(MfaTicket, hash_secret(body.ticket))
        if ticket_row is None or ticket_row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "invalid or expired MFA ticket")
        totp_row = db.get(UserTotp, ticket_row.user_id)
        if totp_row is None or not totp_row.enabled:
            raise _err(401, "UNAUTHENTICATED", "MFA is not enabled for this user")
        from latch.totp import encryption_key

        if encryption_key() is None:
            raise _err(503, "MFA_NOT_CONFIGURED", "set LATCH_TOTP_ENCRYPTION_KEY to enable MFA")
        if not totp_verify(decrypt_secret(totp_row.secret_encrypted), body.code):
            raise _err(401, "UNAUTHENTICATED", "invalid verification code")
        ticket_flow = getattr(ticket_row, "flow", "browser") or "browser"
        # Atomically consume the ticket: under concurrency exactly one
        # verifier deletes the row; the other sees rowcount=0 and fails.
        consumed = db.execute(delete(MfaTicket).where(MfaTicket.token_hash == ticket_row.token_hash))
        if consumed.rowcount == 0:
            raise _err(401, "UNAUTHENTICATED", "invalid or expired MFA ticket")
        user = db.get(User, ticket_row.user_id)
        tenant = db.get(Tenant, user.tenant_id) if user else None
        if user is None or tenant is None or not user.is_active or tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        db.flush()
        # Flow is bound to the ticket at issuance (captured above, before
        # deletion), never reclassified by a caller-supplied header.
        machine_header = request.headers.get("X-Latch-Client") == "machine"
        if ticket_flow == "machine" and not machine_header:
            raise _err(
                403,
                "FLOW_MISMATCH",
                "this MFA ticket was issued to a machine client; send X-Latch-Client: machine",
            )
        include_token = ticket_flow == "machine" and machine_header
        return _auth_response(db, tenant, user, include_token=include_token)

    # -- OIDC SSO -------------------------------------------------------------
    def _oidc_configured() -> bool:
        return bool(settings.oidc_issuer_url and settings.oidc_client_id and settings.oidc_redirect_uri)

    def _oidc_discovery() -> dict[str, Any]:
        from latch.oidc import fetch_discovery

        return fetch_discovery(settings.oidc_issuer_url or "")

    @app.get("/api/v1/auth/oidc/configured")
    def oidc_configured():
        return {"enabled": _oidc_configured()}

    @app.get("/api/v1/auth/oidc/login")
    def oidc_login(tenant_slug: str = Query(...)):
        if not _oidc_configured():
            raise _err(503, "OIDC_NOT_CONFIGURED", "SSO is not configured on this deployment")
        if settings.environment == "production" and not (settings.oidc_issuer_url or "").startswith(
            "https://"
        ):
            raise _err(503, "OIDC_INSECURE_ISSUER", "OIDC issuer must use HTTPS in production")
        from latch.oidc import generate_pkce

        discovery = _oidc_discovery()
        state = secrets.token_urlsafe(24)
        nonce = secrets.token_urlsafe(24)
        code_verifier, code_challenge = generate_pkce()
        # get_db-style manual session: this handler has no db dependency by design.
        session = get_session_factory()()
        try:
            session.add(
                OidcState(
                    state=state,
                    tenant_slug=tenant_slug,
                    code_verifier=code_verifier,
                    nonce=nonce,
                    expires_at=datetime.now(UTC) + timedelta(minutes=10),
                )
            )
            session.commit()
        finally:
            session.close()
        from urllib.parse import urlencode

        params = urlencode(
            {
                "response_type": "code",
                "client_id": settings.oidc_client_id,
                "redirect_uri": settings.oidc_redirect_uri,
                "scope": "openid email profile",
                "state": state,
                "nonce": nonce,
                "code_challenge": code_challenge,
                "code_challenge_method": "S256",
            }
        )
        return RedirectResponse(f"{discovery['authorization_endpoint']}?{params}", status_code=302)

    @app.get("/api/v1/auth/oidc/callback")
    def oidc_callback(code: str = Query(...), state: str = Query(...), db: Session = Depends(get_db)):
        if not _oidc_configured():
            raise _err(503, "OIDC_NOT_CONFIGURED", "SSO is not configured on this deployment")
        state_row = db.get(OidcState, state)
        if state_row is None or state_row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "invalid or expired SSO state")
        tenant_slug = state_row.tenant_slug
        code_verifier = state_row.code_verifier
        expected_nonce = state_row.nonce
        db.delete(state_row)  # one-time use, whatever happens next
        db.flush()
        import httpx as _httpx

        from latch.oidc import OidcError, verify_id_token

        discovery = _oidc_discovery()
        token_data: dict[str, str] = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": settings.oidc_redirect_uri or "",
            "client_id": settings.oidc_client_id or "",
            "client_secret": settings.oidc_client_secret or "",
        }
        if code_verifier:
            token_data["code_verifier"] = code_verifier
        try:
            token_resp = _httpx.post(discovery["token_endpoint"], data=token_data, timeout=15)
            token_resp.raise_for_status()
            token_payload = token_resp.json()
        except Exception as exc:
            raise _err(401, "UNAUTHENTICATED", "token exchange failed") from exc
        id_token = token_payload.get("id_token")
        if not id_token:
            raise _err(401, "UNAUTHENTICATED", "identity provider returned no ID token")
        try:
            claims = verify_id_token(
                id_token,
                issuer=settings.oidc_issuer_url or "",
                client_id=settings.oidc_client_id or "",
                nonce=expected_nonce,
            )
        except OidcError as exc:
            raise _err(401, "UNAUTHENTICATED", f"ID token verification failed: {exc}") from exc
        issuer = claims.get("iss") or (settings.oidc_issuer_url or "")
        subject = claims.get("sub")
        email = claims.get("email")
        email_verified = claims.get("email_verified") is True

        tenant = db.execute(select(Tenant).where(Tenant.slug == tenant_slug)).scalar_one_or_none()
        if tenant is None or tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "tenant not found or suspended")

        # Identity resolution is (issuer, subject) ONLY. Email strings from
        # an IdP are never used to attach an external identity to an
        # existing account (account-takeover vector); a collision with an
        # existing tenant email during provisioning is rejected below.
        _ = email_verified  # retained for audit logging; not used for linking
        user = db.execute(
            select(User).where(User.oidc_issuer == issuer, User.oidc_subject == subject)
        ).scalar_one_or_none()
        if user is not None and user.tenant_id != tenant.id:
            raise _err(401, "UNAUTHENTICATED", "identity belongs to a different tenant")
        if user is None:
            if not settings.oidc_auto_provision:
                raise _err(403, "FORBIDDEN", "no local user for this identity; ask an admin to create one")
            if not email:
                raise _err(401, "UNAUTHENTICATED", "identity provider returned no email")
            user = User(
                tenant_id=tenant.id,
                email=email,
                password_hash=hash_password(secrets.token_urlsafe(32)),
                role="viewer",  # provisioning never grants privilege
                oidc_issuer=issuer,
                oidc_subject=subject,
            )
            db.add(user)
            try:
                db.flush()
            except Exception as exc:
                db.rollback()
                raise _err(403, "FORBIDDEN", "could not provision user for this identity") from exc
        if not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        token = _new_session(db, tenant.id, user.id)
        db.commit()  # session must exist before the browser follows the redirect
        # Clean redirect: session rides in the HttpOnly cookie, never the URL.
        resp = RedirectResponse(f"{settings.frontend_url}/", status_code=302)
        return _set_session_cookies(resp, token)

    @app.get("/api/v1/me")
    def me(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        tenant = db.get(Tenant, p.tenant_id)
        user = db.get(User, p.user_id) if p.user_id else None
        return {
            "tenant": tenant_out(tenant) if tenant else None,
            "user": user_out(user)
            if user
            else {"id": None, "email": None, "role": p.role, "tenant_id": str(p.tenant_id)},
            "via": "api_key" if p.api_key_id else "session",
        }

    @app.post("/api/v1/users", status_code=201)
    def create_user(body: UserIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        if body.role not in ROLES:
            raise _err(422, "VALIDATION_ERROR", f"role must be one of {ROLES}")
        if "@" not in body.email:
            raise _err(422, "VALIDATION_ERROR", "email must be an email address")
        dup = db.execute(select(User).where(User.tenant_id == p.tenant_id, User.email == body.email)).first()
        if dup:
            raise _err(409, "CONFLICT", "user already exists in tenant")
        user = User(
            tenant_id=p.tenant_id,
            email=body.email,
            password_hash=hash_password(body.password),
            role=body.role,
        )
        db.add(user)
        db.flush()
        return user_out(user)

    @app.get("/api/v1/users")
    def list_users(
        p: Principal = Depends(require_admin),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        total = db.execute(
            select(func.count()).select_from(User).where(User.tenant_id == p.tenant_id)
        ).scalar_one()
        rows = list(
            db.execute(
                select(User)
                .where(User.tenant_id == p.tenant_id)
                .order_by(User.created_at)
                .limit(limit)
                .offset(offset)
            ).scalars()
        )
        return paginate([user_out(u) for u in rows], total, limit, offset)

    @app.post("/api/v1/api-keys", status_code=201)
    def create_key(body: ApiKeyIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        if body.role not in ROLES:
            raise _err(422, "VALIDATION_ERROR", f"role must be one of {ROLES}")
        plaintext, prefix, key_hash = new_api_key()
        expires = None
        if body.expires_days:
            expires = datetime.now(UTC) + timedelta(days=body.expires_days)
        row = ApiKey(
            tenant_id=p.tenant_id,
            name=body.name,
            key_hash=key_hash,
            prefix=prefix,
            role=body.role,
            created_by=p.user_id,
            expires_at=expires,
        )
        db.add(row)
        db.flush()
        return {**key_out(row), "api_key": plaintext}

    @app.get("/api/v1/api-keys")
    def list_keys(
        p: Principal = Depends(require_admin),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        total = db.execute(
            select(func.count()).select_from(ApiKey).where(ApiKey.tenant_id == p.tenant_id)
        ).scalar_one()
        rows = list(
            db.execute(
                select(ApiKey)
                .where(ApiKey.tenant_id == p.tenant_id)
                .order_by(ApiKey.created_at.desc())
                .limit(limit)
                .offset(offset)
            ).scalars()
        )
        return paginate([key_out(k) for k in rows], total, limit, offset)

    @app.delete("/api/v1/api-keys/{key_id}", status_code=204)
    def revoke_key(key_id: str, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        try:
            kid = uuid.UUID(key_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "api key not found") from None
        row = db.get(ApiKey, kid)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "api key not found")
        if row.revoked_at is None:
            row.revoked_at = datetime.now(UTC)
            db.flush()
        return Response(status_code=204)

    # -- workflow definitions -----------------------------------------------------
    @app.post("/api/v1/workflow-definitions", status_code=201)
    def create_definition(
        body: DefinitionIn, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        specs, timeout = validate_definition(
            body.workflow_id,
            [a.model_dump() for a in body.activities],
            body.timeout_seconds,
            settings.max_payload_bytes,
        )
        row = engine.create_definition(
            db,
            tenant_id=p.tenant_id,
            workflow_id=body.workflow_id,
            name=body.name,
            description=body.description,
            timeout_seconds=timeout,
            specs=specs,
            created_by=p.user_id,
        )
        db.flush()
        return definition_out(row)

    @app.get("/api/v1/workflow-definitions")
    def list_definitions(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        workflow_id: str | None = None,
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(WorkflowDefinition).where(WorkflowDefinition.tenant_id == p.tenant_id)
        if workflow_id:
            stmt = stmt.where(WorkflowDefinition.workflow_id == workflow_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(
                stmt.order_by(WorkflowDefinition.workflow_id, WorkflowDefinition.version.desc())
                .limit(limit)
                .offset(offset)
            ).scalars()
        )
        return paginate([definition_out(d) for d in rows], total, limit, offset)

    @app.get("/api/v1/workflow-definitions/{definition_id}")
    def get_definition(definition_id: str, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        try:
            did = uuid.UUID(definition_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "definition not found") from None
        row = db.get(WorkflowDefinition, did)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "definition not found")
        return definition_out(row)

    @app.get("/api/v1/workflows/{workflow_id}/versions")
    def list_versions(
        workflow_id: str,
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(WorkflowDefinition).where(
            WorkflowDefinition.tenant_id == p.tenant_id, WorkflowDefinition.workflow_id == workflow_id
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(WorkflowDefinition.version.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([definition_out(d) for d in rows], total, limit, offset)

    @app.get("/api/v1/workflows/{workflow_id}")
    def latest_workflow(workflow_id: str, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        row = db.execute(
            select(WorkflowDefinition)
            .where(WorkflowDefinition.tenant_id == p.tenant_id, WorkflowDefinition.workflow_id == workflow_id)
            .order_by(WorkflowDefinition.version.desc())
            .limit(1)
        ).scalar_one_or_none()
        if row is None:
            raise _err(404, "NOT_FOUND", "workflow not found")
        return definition_out(row)

    @app.post("/api/v1/workflows/{workflow_id}/rollback", status_code=201)
    def rollback_workflow(
        workflow_id: str,
        body: RollbackIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        """Publish a new latest version identical to an older version.

        History stays immutable: rollback creates a new version (vN+1) whose
        definition copies the target version, so existing runs are untouched.
        """
        source = db.execute(
            select(WorkflowDefinition).where(
                WorkflowDefinition.tenant_id == p.tenant_id,
                WorkflowDefinition.workflow_id == workflow_id,
                WorkflowDefinition.version == body.version,
            )
        ).scalar_one_or_none()
        if source is None:
            raise _err(404, "NOT_FOUND", "workflow version not found")
        specs, timeout = validate_definition(
            workflow_id,
            source.definition.get("activities", []),
            source.timeout_seconds,
            settings.max_payload_bytes,
        )
        row = engine.create_definition(
            db,
            tenant_id=p.tenant_id,
            workflow_id=workflow_id,
            name=source.name,
            description=source.description,
            timeout_seconds=timeout,
            specs=specs,
            created_by=p.user_id,
        )
        db.flush()
        return definition_out(row)

    # -- runs -----------------------------------------------------------------------
    @app.post("/api/v1/runs", status_code=201)
    def start_run_route(
        request: Request,
        body: StartRunIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        idem = body.idempotency_key or request.headers.get("Idempotency-Key")
        stmt = select(WorkflowDefinition).where(
            WorkflowDefinition.tenant_id == p.tenant_id, WorkflowDefinition.workflow_id == body.workflow_id
        )
        if body.version is not None:
            stmt = stmt.where(WorkflowDefinition.version == body.version)
        definition = db.execute(
            stmt.order_by(WorkflowDefinition.version.desc()).limit(1)
        ).scalar_one_or_none()
        if definition is None:
            raise _err(404, "NOT_FOUND", "workflow definition not found")
        # Tenant quotas (idempotent replays of an existing run are exempt).
        tenant_row = db.get(Tenant, p.tenant_id)
        existing = engine.find_run_by_idempotency(db, p.tenant_id, idem) if idem else None
        if tenant_row is not None and existing is None:
            if tenant_row.max_active_runs and tenant_row.max_active_runs > 0:
                active = db.execute(
                    select(func.count())
                    .select_from(WorkflowRun)
                    .where(
                        WorkflowRun.tenant_id == p.tenant_id,
                        WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
                    )
                ).scalar_one()
                if int(active) >= tenant_row.max_active_runs:
                    raise _err(
                        429,
                        "QUOTA_EXCEEDED",
                        f"active-run quota reached ({tenant_row.max_active_runs})",
                        {
                            "limit": tenant_row.max_active_runs,
                            "current": int(active),
                            "quota": "max_active_runs",
                        },
                    )
            if tenant_row.max_runs_per_day and tenant_row.max_runs_per_day > 0:
                day_start = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
                today = db.execute(
                    select(func.count())
                    .select_from(WorkflowRun)
                    .where(WorkflowRun.tenant_id == p.tenant_id, WorkflowRun.created_at >= day_start)
                ).scalar_one()
                if int(today) >= tenant_row.max_runs_per_day:
                    raise _err(
                        429,
                        "QUOTA_EXCEEDED",
                        f"daily-run quota reached ({tenant_row.max_runs_per_day})",
                        {
                            "limit": tenant_row.max_runs_per_day,
                            "current": int(today),
                            "quota": "max_runs_per_day",
                        },
                    )
        run, created = engine.start_run(
            db,
            tenant_id=p.tenant_id,
            definition=definition,
            run_input=body.input or {},
            idempotency_key=idem,
            actor=p.actor,
        )
        if not created:
            return JSONResponse(status_code=200, content=run_out(run, _activities_for(db, run.id)))
        return run_out(run, _activities_for(db, run.id))

    @app.get("/api/v1/runs")
    def list_runs(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        status_filter: str | None = Query(default=None, alias="status"),
        workflow_id: str | None = None,
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(WorkflowRun).where(WorkflowRun.tenant_id == p.tenant_id)
        if status_filter:
            stmt = stmt.where(WorkflowRun.status == status_filter)
        if workflow_id:
            stmt = stmt.where(WorkflowRun.workflow_id == workflow_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(WorkflowRun.created_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([run_out(r) for r in rows], total, limit, offset)

    @app.get("/api/v1/runs/{run_id}")
    def get_run(run_id: str, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        run = _get_tenant_run(db, p, run_id)
        return run_out(run, _activities_for(db, run.id))

    @app.get("/api/v1/runs/{run_id}/events")
    def run_events(
        run_id: str,
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        run = _get_tenant_run(db, p, run_id)
        stmt = select(ExecutionEvent).where(
            ExecutionEvent.tenant_id == p.tenant_id, ExecutionEvent.run_id == run.id
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(db.execute(stmt.order_by(ExecutionEvent.id).limit(limit).offset(offset)).scalars())
        return paginate([event_out(e) for e in rows], total, limit, offset)

    @app.post("/api/v1/runs/{run_id}/cancel")
    def cancel_run_route(
        run_id: str, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        run = _get_tenant_run(db, p, run_id)
        run = engine.cancel_run(db, run, actor=p.actor)
        return run_out(run, _activities_for(db, run.id))

    @app.post("/api/v1/runs/{run_id}/retry")
    def retry_run_route(run_id: str, p: Principal = Depends(require_operator), db: Session = Depends(get_db)):
        run = _get_tenant_run(db, p, run_id)
        try:
            run = engine.retry_run(db, run, actor=p.actor)
        except InvalidTransition as exc:
            raise _err(409, "INVALID_TRANSITION", str(exc)) from None
        return run_out(run, _activities_for(db, run.id))

    @app.post("/api/v1/runs/{run_id}/signal")
    def signal_run_route(
        run_id: str, body: SignalIn, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        """Deliver a signal to a run parked on a wait_signal activity."""
        run = _get_tenant_run(db, p, run_id)
        act = engine.signal_activity(db, run, signal_name=body.signal, payload=body.payload, actor=p.actor)
        if act is None:
            raise _err(409, "NO_WAITING_ACTIVITY", "no activity in this run is waiting for a signal")
        return run_out(run, _activities_for(db, run.id))

    # -- schedules -------------------------------------------------------------------
    @app.post("/api/v1/schedules", status_code=201)
    def create_schedule(
        body: ScheduleIn, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        cron = CronSchedule(body.cron)  # raises ValidationFailed -> 422
        exists = db.execute(
            select(WorkflowDefinition).where(
                WorkflowDefinition.tenant_id == p.tenant_id,
                WorkflowDefinition.workflow_id == body.workflow_id,
            )
        ).first()
        if exists is None:
            raise _err(404, "NOT_FOUND", "workflow definition not found")
        now = datetime.now(UTC)
        row = Schedule(
            tenant_id=p.tenant_id,
            workflow_id=body.workflow_id,
            version=body.version,
            cron_expression=cron.expression,
            input=body.input or {},
            enabled=True,
            next_run_at=cron.next_after(now),
            created_by=p.user_id,
        )
        db.add(row)
        db.flush()
        return schedule_out(row)

    @app.get("/api/v1/schedules")
    def list_schedules(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(Schedule).where(Schedule.tenant_id == p.tenant_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(Schedule.created_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([schedule_out(s) for s in rows], total, limit, offset)

    def _get_tenant_schedule(db: Session, p: Principal, schedule_id: str) -> Schedule:
        try:
            sid = uuid.UUID(schedule_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "schedule not found") from None
        row = db.get(Schedule, sid)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "schedule not found")
        return row

    @app.patch("/api/v1/schedules/{schedule_id}")
    def patch_schedule(
        schedule_id: str,
        body: SchedulePatchIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        row = _get_tenant_schedule(db, p, schedule_id)
        row.enabled = body.enabled
        if body.enabled and row.next_run_at is None:
            row.next_run_at = CronSchedule(row.cron_expression).next_after(datetime.now(UTC))
        db.flush()
        return schedule_out(row)

    @app.delete("/api/v1/schedules/{schedule_id}", status_code=204)
    def delete_schedule(
        schedule_id: str, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        row = _get_tenant_schedule(db, p, schedule_id)
        db.delete(row)
        db.flush()
        return Response(status_code=204)

    # -- operations -------------------------------------------------------------------
    @app.get("/api/v1/workers")
    def list_workers(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        # Workers are shared infrastructure, but a principal only ever sees
        # its own tenant's workers plus global (tenantless) workers.
        stmt = select(Worker).where((Worker.tenant_id == p.tenant_id) | (Worker.tenant_id.is_(None)))
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(Worker.last_heartbeat_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([worker_out(w, settings.worker_stale_seconds) for w in rows], total, limit, offset)

    @app.get("/api/v1/queue/health")
    def queue_health(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        return engine.queue_counts(db, p.tenant_id)

    @app.get("/api/v1/queue/dead-letter")
    def dead_letter(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(ActivityRun).where(
            ActivityRun.status == "DEAD_LETTER", ActivityRun.tenant_id == p.tenant_id
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(ActivityRun.updated_at.desc()).limit(limit).offset(offset)).scalars()
        )
        items = []
        for a in rows:
            item = activity_out(a)
            item["run_id"] = str(a.run_id)
            run = db.get(WorkflowRun, a.run_id)
            item["workflow_id"] = run.workflow_id if run else None
            items.append(item)
        return paginate(items, total, limit, offset)

    @app.get("/api/v1/tenants/me/usage")
    def usage(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        tenant = db.get(Tenant, p.tenant_id)
        runs_by_status = {
            str(k): int(v)
            for k, v in db.execute(
                select(WorkflowRun.status, func.count())
                .where(WorkflowRun.tenant_id == p.tenant_id)
                .group_by(WorkflowRun.status)
            ).all()
        }
        definitions = db.execute(
            select(func.count())
            .select_from(WorkflowDefinition)
            .where(WorkflowDefinition.tenant_id == p.tenant_id)
        ).scalar_one()
        workers_active = db.execute(
            select(func.count())
            .select_from(Worker)
            .where((Worker.tenant_id == p.tenant_id) | (Worker.tenant_id.is_(None)))
        ).scalar_one()
        keys_active = db.execute(
            select(func.count())
            .select_from(ApiKey)
            .where(ApiKey.tenant_id == p.tenant_id, ApiKey.revoked_at.is_(None))
        ).scalar_one()
        dead = db.execute(
            select(func.count())
            .select_from(ActivityRun)
            .where(ActivityRun.tenant_id == p.tenant_id, ActivityRun.status == "DEAD_LETTER")
        ).scalar_one()
        day_start = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
        runs_today = db.execute(
            select(func.count())
            .select_from(WorkflowRun)
            .where(WorkflowRun.tenant_id == p.tenant_id, WorkflowRun.created_at >= day_start)
        ).scalar_one()
        active_runs = db.execute(
            select(func.count())
            .select_from(WorkflowRun)
            .where(
                WorkflowRun.tenant_id == p.tenant_id,
                WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
            )
        ).scalar_one()
        return {
            "tenant": tenant_out(tenant) if tenant else None,
            "definitions": int(definitions),
            "runs_by_status": runs_by_status,
            "workers_active": int(workers_active),
            "api_keys_active": int(keys_active),
            "dead_letter": int(dead),
            "quotas": {
                "max_runs_per_day": int(tenant.max_runs_per_day or 0) if tenant else 0,
                "max_active_runs": int(tenant.max_active_runs or 0) if tenant else 0,
                "runs_today": int(runs_today),
                "active_runs": int(active_runs),
            },
        }

    @app.patch("/api/v1/tenants/me/quotas")
    def patch_quotas(body: QuotasIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        tenant = db.get(Tenant, p.tenant_id)
        if tenant is None:
            raise _err(404, "NOT_FOUND", "tenant not found")
        if body.max_runs_per_day is not None:
            tenant.max_runs_per_day = body.max_runs_per_day
        if body.max_active_runs is not None:
            tenant.max_active_runs = body.max_active_runs
        db.flush()
        return {
            "tenant_slug": tenant.slug,
            "max_runs_per_day": int(tenant.max_runs_per_day or 0),
            "max_active_runs": int(tenant.max_active_runs or 0),
        }

    # -- platform admin (cross-tenant) ------------------------------------------
    def _platform_tenant_out(db: Session, t: Tenant) -> dict:
        users = db.execute(select(func.count()).select_from(User).where(User.tenant_id == t.id)).scalar_one()
        runs = db.execute(
            select(func.count()).select_from(WorkflowRun).where(WorkflowRun.tenant_id == t.id)
        ).scalar_one()
        return {
            **tenant_out(t),
            "suspended": t.suspended_at is not None,
            "suspended_at": _iso(t.suspended_at),
            "max_runs_per_day": int(t.max_runs_per_day or 0),
            "max_active_runs": int(t.max_active_runs or 0),
            "user_count": int(users),
            "run_count": int(runs),
        }

    @app.get("/api/v1/platform/tenants")
    def platform_list_tenants(p: Principal = Depends(require_platform), db: Session = Depends(get_db)):
        rows = list(db.execute(select(Tenant).order_by(Tenant.created_at)).scalars())
        return paginate([_platform_tenant_out(db, t) for t in rows], len(rows), len(rows) or 1, 0)

    @app.post("/api/v1/platform/tenants", status_code=201)
    def platform_create_tenant(
        body: PlatformTenantIn, p: Principal = Depends(require_platform), db: Session = Depends(get_db)
    ):
        if "@" not in body.admin_email:
            raise _err(422, "VALIDATION_ERROR", "admin_email must be an email address")
        dup = db.execute(select(Tenant).where(Tenant.slug == body.slug)).first()
        if dup:
            raise _err(409, "CONFLICT", "tenant slug already exists")
        tenant = Tenant(name=body.name, slug=body.slug)
        db.add(tenant)
        db.flush()
        db.add(
            User(
                tenant_id=tenant.id,
                email=body.admin_email,
                password_hash=hash_password(body.admin_password),
                role="admin",
            )
        )
        db.flush()
        return _platform_tenant_out(db, tenant)

    @app.patch("/api/v1/platform/tenants/{tenant_id}")
    def platform_patch_tenant(
        tenant_id: str,
        body: PlatformPatchIn,
        p: Principal = Depends(require_platform),
        db: Session = Depends(get_db),
    ):
        try:
            tid = uuid.UUID(tenant_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "tenant not found") from None
        tenant = db.get(Tenant, tid)
        if tenant is None:
            raise _err(404, "NOT_FOUND", "tenant not found")
        tenant.suspended_at = datetime.now(UTC) if body.suspended else None
        db.flush()
        return _platform_tenant_out(db, tenant)

    @app.patch("/api/v1/platform/tenants/{tenant_id}/quotas")
    def platform_patch_quotas(
        tenant_id: str,
        body: QuotasIn,
        p: Principal = Depends(require_platform),
        db: Session = Depends(get_db),
    ):
        try:
            tid = uuid.UUID(tenant_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "tenant not found") from None
        tenant = db.get(Tenant, tid)
        if tenant is None:
            raise _err(404, "NOT_FOUND", "tenant not found")
        if body.max_runs_per_day is not None:
            tenant.max_runs_per_day = body.max_runs_per_day
        if body.max_active_runs is not None:
            tenant.max_active_runs = body.max_active_runs
        db.flush()
        return _platform_tenant_out(db, tenant)

    # -- notifications ------------------------------------------------------------
    def _notification_out(c: NotificationChannel) -> dict:
        return {
            "id": str(c.id),
            "tenant_id": str(c.tenant_id),
            "name": c.name,
            "kind": c.kind,
            "target": c.target,
            "events": c.events or [],
            "enabled": c.enabled,
            "has_secret": bool(c.secret),
            "created_at": _iso(c.created_at),
        }

    @app.post("/api/v1/notifications", status_code=201)
    def create_notification(
        body: NotificationIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)
    ):
        if body.kind == "email" and not settings.smtp_host:
            raise _err(
                422, "VALIDATION_ERROR", "email notifications require LATCH_SMTP_HOST to be configured"
            )
        if body.kind in ("webhook", "slack"):
            allow_private = settings.webhook_allow_private and settings.environment != "production"
            reason = url_block_reason(
                body.target,
                allow_private=allow_private or settings.environment != "production",
                allow_hosts=settings.webhook_allow_hosts,
            )
            if reason:
                raise _err(422, "VALIDATION_ERROR", f"notification target blocked: {reason}")
        row = NotificationChannel(
            tenant_id=p.tenant_id,
            name=body.name,
            kind=body.kind,
            target=body.target,
            secret=body.secret,
            events=body.events or [],
        )
        db.add(row)
        db.flush()
        return _notification_out(row)

    @app.get("/api/v1/notifications")
    def list_notifications(
        p: Principal = Depends(require_admin),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(NotificationChannel).where(NotificationChannel.tenant_id == p.tenant_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(NotificationChannel.created_at).limit(limit).offset(offset)).scalars()
        )
        return paginate([_notification_out(c) for c in rows], total, limit, offset)

    @app.delete("/api/v1/notifications/{channel_id}", status_code=204)
    def delete_notification(
        channel_id: str, p: Principal = Depends(require_admin), db: Session = Depends(get_db)
    ):
        try:
            cid = uuid.UUID(channel_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "notification channel not found") from None
        row = db.get(NotificationChannel, cid)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "notification channel not found")
        db.delete(row)
        db.flush()
        return Response(status_code=204)

    # -- approvals inbox ------------------------------------------------------------
    @app.get("/api/v1/signals/pending")
    def pending_signals(
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(ActivityRun).where(
            ActivityRun.tenant_id == p.tenant_id, ActivityRun.status == "WAITING_SIGNAL"
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(db.execute(stmt.order_by(ActivityRun.updated_at).limit(limit).offset(offset)).scalars())
        items = []
        for a in rows:
            item = activity_out(a)
            item["run_id"] = str(a.run_id)
            run = db.get(WorkflowRun, a.run_id)
            item["workflow_id"] = run.workflow_id if run else None
            item["signal"] = (a.input or {}).get("signal")
            item["signal_deadline_at"] = _iso(a.signal_deadline_at)
            items.append(item)
        return paginate(items, total, limit, offset)

    @app.post("/api/v1/signals/activities/{activity_pk}/deliver")
    def deliver_signal_by_activity(
        activity_pk: str,
        body: SignalDeliverIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        try:
            apk = uuid.UUID(activity_pk)
        except ValueError:
            raise _err(404, "NOT_FOUND", "waiting activity not found") from None
        act = engine.signal_activity_by_pk(
            db, apk, tenant_id=p.tenant_id, payload=body.payload, actor=p.actor
        )
        if act is None:
            raise _err(404, "NOT_FOUND", "waiting activity not found")
        run = db.get(WorkflowRun, act.run_id)
        return run_out(run, _activities_for(db, run.id)) if run else {}

    @app.get("/api/v1/outbox")
    def list_outbox(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        status: str | None = None,
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(OutboxEvent).where(OutboxEvent.tenant_id == p.tenant_id)
        if status:
            stmt = stmt.where(OutboxEvent.status == status)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(OutboxEvent.created_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([outbox_out(o) for o in rows], total, limit, offset)

    @app.get("/api/v1/settings")
    def get_public_settings(p: Principal = Depends(principal)):
        return settings.as_public_dict()

    @app.get("/api/v1/metrics")
    def metrics(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        data = engine.queue_counts(db, p.tenant_id)
        return {
            "queue": data["counts"],
            "dead_letter": data["dead_letter"],
            "retrying": data["retrying"],
            "running": data["running"],
            "ready": data["ready"],
        }

    @app.post("/api/v1/admin/retention/run")
    def run_retention(
        body: RetentionIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)
    ):
        """Delete this tenant's terminal runs older than ``days`` (admin-only)."""
        deleted = engine.purge_retention(db, retention_days=body.days, tenant_id=p.tenant_id)
        db.flush()
        return {"deleted_runs": deleted, "retention_days": body.days}

    @app.get("/metrics", response_class=PlainTextResponse)
    def prometheus_metrics(request: Request, db: Session = Depends(get_db)):
        """Prometheus text exposition (aggregate counts only, no tenant data).

        Authenticated: either the configured metrics token
        (``LATCH_METRICS_TOKEN`` as a Bearer credential) or any valid API
        principal (session cookie, bearer token, or API key).
        """
        authorized = False
        auth_header = request.headers.get("Authorization", "")
        if settings.metrics_token and auth_header.lower().startswith("bearer "):
            presented = auth_header[7:].strip()
            import secrets as _secrets

            authorized = _secrets.compare_digest(presented, settings.metrics_token)
        if not authorized:
            try:
                principal(request, db)
                authorized = True
            except Exception:
                authorized = False
        if not authorized:
            raise _err(401, "UNAUTHENTICATED", "metrics require authentication")
        data = engine.queue_counts(db, None)
        counters = ratelimit.failure_counters()
        lines = [
            "# HELP latch_activities Activities by status",
            "# TYPE latch_activities gauge",
        ]
        for status, count in sorted(data["counts"].items()):
            lines.append(f'latch_activities{{status="{status}"}} {count}')
        lines += [
            "# HELP latch_dead_letter Dead-letter activities",
            "# TYPE latch_dead_letter gauge",
            f"latch_dead_letter {data['dead_letter']}",
            "# HELP latch_queue_ready Activities ready to claim",
            "# TYPE latch_queue_ready gauge",
            f"latch_queue_ready {data['ready']}",
            "# HELP latch_queue_running Activities running",
            "# TYPE latch_queue_running gauge",
            f"latch_queue_running {data['running']}",
            "# HELP latch_queue_retrying Activities scheduled for retry",
            "# TYPE latch_queue_retrying gauge",
            f"latch_queue_retrying {data['retrying']}",
            "# HELP latch_rate_limiter_failures_total Rate limiter store failures by policy outcome",
            "# TYPE latch_rate_limiter_failures_total counter",
            f"latch_rate_limiter_failures_total {counters.get('failures_total', 0)}",
            "# HELP latch_rate_limiter_failures_closed_total Auth requests rejected (limiter down)",
            "# TYPE latch_rate_limiter_failures_closed_total counter",
            f"latch_rate_limiter_failures_closed_total {counters.get('failures_closed_total', 0)}",
            "# HELP latch_rate_limited_total Requests rejected by rate limiting",
            "# TYPE latch_rate_limited_total counter",
            f"latch_rate_limited_total {counters.get('limited_total', 0)}",
        ]
        return "\n".join(lines) + "\n"

    return app


def check_db() -> bool:
    try:
        session = get_session_factory()()
        try:
            session.execute(select(func.now())).scalar_one()
            return True
        finally:
            session.close()
    except Exception:
        return False


__all__ = ["create_app", "get_engine"]
```

## src/latch/cli.py

```py
"""Latch command-line interface.

Examples:
    latch --api-key latch_... health --json
    latch --api-key latch_... workflows list
    latch --api-key latch_... runs start my-workflow --input '{"text":"hi"}'
    latch --api-key latch_... runs get <run-id>
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from latch_sdk import LatchClient, LatchError


def _print(data: Any, as_json: bool) -> None:
    if as_json:
        print(json.dumps(data, indent=2, default=str))
        return
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, dict | list):
                print(f"{key}: {json.dumps(value, default=str)[:300]}")
            else:
                print(f"{key}: {value}")
    elif isinstance(data, list):
        if not data:
            print("(empty)")
        for row in data:
            if isinstance(row, dict):
                ident = row.get("id") or row.get("worker_id") or row.get("workflow_id") or ""
                label = (
                    row.get("status") or row.get("name") or row.get("email") or row.get("event_type") or ""
                )
                print(f"{ident}  {label}".strip())
            else:
                print(row)
    else:
        print(data)


def build_parser() -> argparse.ArgumentParser:
    from latch import __version__

    parser = argparse.ArgumentParser(prog="latch", description="Latch durable workflow CLI")
    parser.add_argument("--version", action="version", version=f"latch {__version__}")
    parser.add_argument("--base-url", default=os.environ.get("LATCH_URL", "http://localhost:8000"))
    parser.add_argument("--api-key", default=os.environ.get("LATCH_API_KEY"))
    parser.add_argument("--token", default=os.environ.get("LATCH_TOKEN"))
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("health")
    sub.add_parser("me")
    sub.add_parser("diagnostics")

    wf = sub.add_parser("workflows")
    wf_sub = wf.add_subparsers(dest="wf_command", required=True)
    wf_sub.add_parser("list")
    create = wf_sub.add_parser("create")
    create.add_argument("--file", required=True, help="JSON file with a definition payload")
    get = wf_sub.add_parser("get")
    get.add_argument("workflow_id")

    runs = sub.add_parser("runs")
    runs_sub = runs.add_subparsers(dest="run_command", required=True)
    rlist = runs_sub.add_parser("list")
    rlist.add_argument("--status")
    rlist.add_argument("--workflow")
    rget = runs_sub.add_parser("get")
    rget.add_argument("run_id")
    rstart = runs_sub.add_parser("start")
    rstart.add_argument("workflow_id")
    rstart.add_argument("--input", default="{}", help="JSON object")
    rstart.add_argument("--version", type=int)
    rstart.add_argument("--idempotency-key")
    rcancel = runs_sub.add_parser("cancel")
    rcancel.add_argument("run_id")
    rretry = runs_sub.add_parser("retry")
    rretry.add_argument("run_id")
    revents = runs_sub.add_parser("events")
    revents.add_argument("run_id")

    sub.add_parser("workers")

    queue = sub.add_parser("queue")
    queue.add_argument("--dead-letter", action="store_true")

    sub.add_parser("usage")

    keys = sub.add_parser("keys")
    keys_sub = keys.add_subparsers(dest="key_command", required=True)
    keys_sub.add_parser("list")
    kcreate = keys_sub.add_parser("create")
    kcreate.add_argument("--name", required=True)
    kcreate.add_argument("--role", default="operator")
    knevoke = keys_sub.add_parser("revoke")
    knevoke.add_argument("key_id")
    return parser


def main(argv: list[str] | None = None) -> int:
    # Accept --json anywhere on the command line (before or after subcommands).
    raw = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in raw
    raw = [a for a in raw if a != "--json"]
    args = build_parser().parse_args(raw)
    args.json = as_json or args.json
    client = LatchClient(args.base_url, api_key=args.api_key, token=args.token)
    try:
        if args.command == "health":
            _print(client.health(), args.json)
        elif args.command == "me":
            _print(client.me(), args.json)
        elif args.command == "diagnostics":
            report = {
                "live": client.health(),
                "queue": client.queue_health(),
                "usage": client.usage(),
                "workers": client.list_workers(),
            }
            _print(report, args.json)
        elif args.command == "workflows":
            if args.wf_command == "list":
                _print(client.list_definitions(), args.json)
            elif args.wf_command == "create":
                with open(args.file, encoding="utf-8") as fh:
                    payload = json.load(fh)
                _print(client.create_definition(**payload), args.json)
            elif args.wf_command == "get":
                _print(client.get_workflow(args.workflow_id), args.json)
        elif args.command == "runs":
            if args.run_command == "list":
                _print(client.list_runs(status=args.status, workflow_id=args.workflow), args.json)
            elif args.run_command == "get":
                _print(client.get_run(args.run_id), args.json)
            elif args.run_command == "start":
                _print(
                    client.start_run(
                        args.workflow_id,
                        input=json.loads(args.input),
                        version=args.version,
                        idempotency_key=args.idempotency_key,
                    ),
                    args.json,
                )
            elif args.run_command == "cancel":
                _print(client.cancel_run(args.run_id), args.json)
            elif args.run_command == "retry":
                _print(client.retry_run(args.run_id), args.json)
            elif args.run_command == "events":
                _print(client.run_events(args.run_id), args.json)
        elif args.command == "workers":
            _print(client.list_workers(), args.json)
        elif args.command == "queue":
            _print(client.dead_letter() if args.dead_letter else client.queue_health(), args.json)
        elif args.command == "usage":
            _print(client.usage(), args.json)
        elif args.command == "keys":
            if args.key_command == "list":
                _print(client.list_api_keys(), args.json)
            elif args.key_command == "create":
                _print(client.create_api_key(args.name, role=args.role), args.json)
            elif args.key_command == "revoke":
                client.revoke_api_key(args.key_id)
                _print({"revoked": args.key_id}, args.json)
        return 0
    except LatchError as exc:
        print(
            json.dumps({"error": {"status": exc.status, "code": exc.code, "message": exc.message}}),
            file=sys.stderr,
        )
        return 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
```

## src/latch/config.py

```py
"""Runtime configuration, read from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass, field


def _int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    return int(raw) if raw else default


def _float(name: str, default: float) -> float:
    raw = os.environ.get(name)
    return float(raw) if raw else default


@dataclass(frozen=True)
class Settings:
    database_url: str = field(
        default_factory=lambda: os.environ.get(
            "DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"
        )
    )
    environment: str = field(default_factory=lambda: os.environ.get("LATCH_ENVIRONMENT", "development"))
    host: str = field(default_factory=lambda: os.environ.get("LATCH_HOST", "0.0.0.0"))
    port: int = field(default_factory=lambda: _int("LATCH_PORT", 8000))
    log_level: str = field(default_factory=lambda: os.environ.get("LATCH_LOG_LEVEL", "INFO"))
    cors_origins: tuple[str, ...] = field(
        default_factory=lambda: tuple(
            o.strip()
            for o in os.environ.get("LATCH_CORS_ORIGINS", "http://localhost:5173").split(",")
            if o.strip()
        )
    )
    # Worker / queue
    worker_concurrency: int = field(default_factory=lambda: _int("LATCH_WORKER_CONCURRENCY", 4))
    worker_tenant_id: str | None = field(default_factory=lambda: os.environ.get("LATCH_TENANT_ID") or None)
    lease_seconds: int = field(default_factory=lambda: _int("LATCH_LEASE_SECONDS", 30))
    heartbeat_seconds: float = field(default_factory=lambda: _float("LATCH_HEARTBEAT_SECONDS", 10.0))
    claim_poll_seconds: float = field(default_factory=lambda: _float("LATCH_CLAIM_POLL_SECONDS", 0.5))
    reconcile_seconds: float = field(default_factory=lambda: _float("LATCH_RECONCILE_SECONDS", 5.0))
    per_tenant_concurrency: int = field(default_factory=lambda: _int("LATCH_PER_TENANT_CONCURRENCY", 0))
    # Security / limits
    session_ttl_days: int = field(default_factory=lambda: _int("LATCH_SESSION_TTL_DAYS", 7))
    rate_limit_per_minute: int = field(default_factory=lambda: _int("LATCH_RATE_LIMIT_PER_MINUTE", 1000))
    rate_limit_backend: str = field(
        default_factory=lambda: os.environ.get("LATCH_RATE_LIMIT_BACKEND", "database")
    )
    max_payload_bytes: int = field(default_factory=lambda: _int("LATCH_MAX_PAYLOAD_BYTES", 1_000_000))
    worker_stale_seconds: int = field(default_factory=lambda: _int("LATCH_WORKER_STALE_SECONDS", 60))
    # Outbox webhook delivery (empty URL = DB-record-only publishing)
    webhook_url: str | None = field(default_factory=lambda: os.environ.get("LATCH_WEBHOOK_URL") or None)
    webhook_secret: str | None = field(default_factory=lambda: os.environ.get("LATCH_WEBHOOK_SECRET") or None)
    webhook_max_attempts: int = field(default_factory=lambda: _int("LATCH_WEBHOOK_MAX_ATTEMPTS", 5))
    webhook_timeout_seconds: float = field(
        default_factory=lambda: _float("LATCH_WEBHOOK_TIMEOUT_SECONDS", 5.0)
    )
    # Retention: terminal runs older than this are purged by the reconciler (0 = disabled)
    retention_days: int = field(default_factory=lambda: _int("LATCH_RETENTION_DAYS", 0))
    # OIDC SSO (all unset = disabled)
    oidc_issuer_url: str | None = field(default_factory=lambda: os.environ.get("OIDC_ISSUER_URL") or None)
    oidc_client_id: str | None = field(default_factory=lambda: os.environ.get("OIDC_CLIENT_ID") or None)
    oidc_client_secret: str | None = field(
        default_factory=lambda: os.environ.get("OIDC_CLIENT_SECRET") or None
    )
    oidc_redirect_uri: str | None = field(default_factory=lambda: os.environ.get("OIDC_REDIRECT_URI") or None)
    oidc_auto_provision: bool = field(
        default_factory=lambda: os.environ.get("OIDC_AUTO_PROVISION", "").lower() in ("1", "true", "yes")
    )
    frontend_url: str = field(
        default_factory=lambda: os.environ.get("LATCH_FRONTEND_URL", "http://localhost:4173")
    )
    # Browser cookie hardening. Secure defaults to True in production,
    # False for plain-HTTP local development unless explicitly set.
    cookie_secure: bool = field(
        default_factory=lambda: (
            os.environ.get("LATCH_COOKIE_SECURE", "").lower() in ("1", "true", "yes")
            if os.environ.get("LATCH_COOKIE_SECURE")
            else os.environ.get("LATCH_ENVIRONMENT", "development") == "production"
        )
    )
    cookie_samesite: str = field(
        default_factory=lambda: os.environ.get("LATCH_COOKIE_SAMESITE", "lax").lower()
    )
    webhook_allow_private: bool = field(
        default_factory=lambda: os.environ.get("LATCH_WEBHOOK_ALLOW_PRIVATE", "").lower()
        in ("1", "true", "yes")
    )
    # Precise per-host allowlist for private/loopback webhook destinations
    # (exact hostnames or IPs). Preferred over the blanket private opt-in,
    # which production startup refuses.
    webhook_allow_hosts: frozenset[str] = field(
        default_factory=lambda: frozenset(
            h.strip().lower() for h in os.environ.get("LATCH_WEBHOOK_ALLOW_HOSTS", "").split(",") if h.strip()
        )
    )
    # MFA (TOTP) secret encryption key (Fernet key). Unset = MFA setup disabled.
    totp_encryption_configured: bool = field(
        default_factory=lambda: bool(os.environ.get("LATCH_TOTP_ENCRYPTION_KEY"))
    )
    # Email notifications via SMTP (all unset = email channel disabled)
    smtp_host: str | None = field(default_factory=lambda: os.environ.get("LATCH_SMTP_HOST") or None)
    smtp_port: int = field(default_factory=lambda: _int("LATCH_SMTP_PORT", 587))
    smtp_username: str | None = field(default_factory=lambda: os.environ.get("LATCH_SMTP_USERNAME") or None)
    smtp_password: str | None = field(default_factory=lambda: os.environ.get("LATCH_SMTP_PASSWORD") or None)
    smtp_from: str = field(default_factory=lambda: os.environ.get("LATCH_SMTP_FROM", "latch@localhost"))
    smtp_use_tls: bool = field(
        default_factory=lambda: os.environ.get("LATCH_SMTP_USE_TLS", "true").lower() in ("1", "true", "yes")
    )
    metrics_token: str | None = field(default_factory=lambda: os.environ.get("LATCH_METRICS_TOKEN") or None)

    def as_public_dict(self) -> dict:
        return {
            "environment": self.environment,
            "lease_seconds": self.lease_seconds,
            "heartbeat_seconds": self.heartbeat_seconds,
            "claim_poll_seconds": self.claim_poll_seconds,
            "worker_concurrency": self.worker_concurrency,
            "per_tenant_concurrency": self.per_tenant_concurrency,
            "max_payload_bytes": self.max_payload_bytes,
            "rate_limit_backend": self.rate_limit_backend,
            "retention_days": self.retention_days,
            "webhook_configured": bool(self.webhook_url),
            "webhook_allow_hosts_count": len(self.webhook_allow_hosts),
            "oidc_configured": bool(self.oidc_issuer_url and self.oidc_client_id),
            "mfa_configured": self.totp_encryption_configured,
            "smtp_configured": bool(self.smtp_host),
        }


def get_settings() -> Settings:
    return Settings()
```

## src/latch/cron.py

```py
"""Minimal 5-field cron parser (minute hour day-of-month month day-of-week).

Supports ``*``, ``*/n``, ``a-b``, ``a-b/n`` and comma lists. Day-of-week:
0-7 where both 0 and 7 mean Sunday (standard cron). When both
day-of-month and day-of-week are restricted, a day matches when either
matches (classic Vixie cron rule). Pure stdlib; all times UTC.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from latch.domain import ValidationFailed

_RANGES = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 7)]


def _parse_field(expr: str, lo: int, hi: int) -> set[int]:
    values: set[int] = set()
    for part in expr.split(","):
        part = part.strip()
        if not part:
            raise ValidationFailed(f"empty cron field component in {expr!r}")
        step = 1
        range_part = part
        if "/" in part:
            range_part, step_part = part.split("/", 1)
            try:
                step = int(step_part)
            except ValueError:
                raise ValidationFailed(f"invalid cron step {step_part!r}") from None
            if step < 1:
                raise ValidationFailed("cron step must be >= 1")
        if range_part == "*":
            start, end = lo, hi
        elif "-" in range_part:
            a, b = range_part.split("-", 1)
            try:
                start, end = int(a), int(b)
            except ValueError:
                raise ValidationFailed(f"invalid cron range {range_part!r}") from None
        else:
            try:
                start = end = int(range_part)
            except ValueError:
                raise ValidationFailed(f"invalid cron value {range_part!r}") from None
        if start < lo or end > hi or start > end:
            raise ValidationFailed(f"cron value {part!r} outside allowed range {lo}-{hi}")
        values.update(range(start, end + 1, step))
    return values


class CronSchedule:
    def __init__(self, expression: str):
        fields = expression.split()
        if len(fields) != 5:
            raise ValidationFailed("cron expression must have 5 fields: minute hour dom month dow")
        self.expression = " ".join(fields)
        self.minutes, self.hours, self.dom, self.months, dow_raw = (
            _parse_field(f, lo, hi) for f, (lo, hi) in zip(fields, _RANGES, strict=False)
        )
        self.dow = {0 if d == 7 else d for d in dow_raw}
        self._dom_restricted = fields[2] != "*"
        self._dow_restricted = fields[4] != "*"

    def _day_matches(self, dt: datetime) -> bool:
        dom_ok = dt.day in self.dom
        cron_dow = (dt.weekday() + 1) % 7  # Sunday=0
        dow_ok = cron_dow in self.dow
        if self._dom_restricted and self._dow_restricted:
            return dom_ok or dow_ok
        return dom_ok and dow_ok

    def matches(self, dt: datetime) -> bool:
        return (
            dt.minute in self.minutes
            and dt.hour in self.hours
            and dt.month in self.months
            and self._day_matches(dt)
        )

    def next_after(self, dt: datetime) -> datetime:
        """First minute boundary strictly after ``dt`` that matches."""
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=UTC)
        candidate = dt.replace(second=0, microsecond=0) + timedelta(minutes=1)
        deadline = candidate + timedelta(days=366 * 5)
        while candidate <= deadline:
            if candidate.month not in self.months:
                # Jump to the first day of the next month.
                if candidate.month == 12:
                    candidate = candidate.replace(year=candidate.year + 1, month=1, day=1, hour=0, minute=0)
                else:
                    candidate = candidate.replace(month=candidate.month + 1, day=1, hour=0, minute=0)
                continue
            if not self._day_matches(candidate):
                candidate = (candidate + timedelta(days=1)).replace(hour=0, minute=0)
                continue
            if candidate.hour not in self.hours:
                candidate = (candidate + timedelta(hours=1)).replace(minute=0)
                continue
            if candidate.minute not in self.minutes:
                candidate += timedelta(minutes=1)
                continue
            return candidate
        raise ValidationFailed(f"cron expression {self.expression!r} has no occurrence within 5 years")
```

## src/latch/db.py

```py
"""Database engine/session management (PostgreSQL via psycopg)."""

from __future__ import annotations

from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from latch.config import get_settings

_engine = None
_session_factory: sessionmaker[Session] | None = None


def get_engine():
    global _engine, _session_factory
    if _engine is None:
        url = get_settings().database_url
        _engine = create_engine(
            url,
            pool_size=10,
            max_overflow=10,
            pool_pre_ping=True,
            future=True,
        )
        _session_factory = sessionmaker(bind=_engine, expire_on_commit=False)
    return _engine


def get_session_factory() -> sessionmaker[Session]:
    get_engine()
    assert _session_factory is not None
    return _session_factory


def session_scope() -> Iterator[Session]:
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
```

## src/latch/domain.py

```py
"""Domain rules: state machines, retry policy, definition validation.

This module is pure (no DB access) so the rules can be unit/property tested.
"""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from typing import Any

# --------------------------------------------------------------------------
# States and valid transitions
# --------------------------------------------------------------------------

RUN_TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}
RUN_TRANSITIONS: dict[str, set[str]] = {
    "PENDING": {"RUNNING", "WAITING", "CANCELLED", "TIMED_OUT"},
    "RUNNING": {"WAITING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"},
    "WAITING": {"RUNNING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"},
    # Manual retry is the only exit from FAILED / TIMED_OUT, via an explicit
    # reopen in the engine (recorded as an event), never silently.
    "FAILED": {"RUNNING"},
    "TIMED_OUT": {"RUNNING"},
    "COMPLETED": set(),
    "CANCELLED": set(),
}

ACTIVITY_TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT", "DEAD_LETTER"}
ACTIVITY_TRANSITIONS: dict[str, set[str]] = {
    "PENDING": {"READY", "CANCELLED"},
    "READY": {"RUNNING", "CANCELLED"},
    "RUNNING": {"COMPLETED", "RETRYING", "FAILED", "CANCELLED", "TIMED_OUT", "DEAD_LETTER", "WAITING_SIGNAL"},
    "WAITING_SIGNAL": {"READY", "CANCELLED"},
    "RETRYING": {"READY", "RUNNING", "CANCELLED"},
    # DEAD_LETTER / FAILED / TIMED_OUT -> READY only via explicit manual retry.
    "FAILED": {"READY"},
    "TIMED_OUT": {"READY"},
    "DEAD_LETTER": {"READY"},
    "COMPLETED": set(),
    "CANCELLED": {"READY"},
}


def can_transition(table: dict[str, set[str]], current: str, new: str) -> bool:
    return new in table.get(current, set())


def assert_transition(table: dict[str, set[str]], current: str, new: str) -> None:
    if not can_transition(table, current, new):
        raise InvalidTransition(f"illegal transition {current} -> {new}")


class InvalidTransition(ValueError):
    pass


class ValidationFailed(ValueError):
    def __init__(self, message: str, details: Any = None):
        super().__init__(message)
        self.details = details


class TransientError(Exception):
    """Retryable activity failure (subject to max_attempts/backoff)."""


class PermanentError(Exception):
    """Non-retryable activity failure; activity fails immediately."""


# --------------------------------------------------------------------------
# Retry policy
# --------------------------------------------------------------------------

DEFAULT_RETRY = {
    "initial_delay_seconds": 1.0,
    "max_delay_seconds": 60.0,
    "multiplier": 2.0,
    "jitter": 0.2,
}


def normalize_retry(raw: Any) -> dict[str, float]:
    policy = dict(DEFAULT_RETRY)
    if raw is None:
        return policy
    if not isinstance(raw, dict):
        raise ValidationFailed("retry policy must be an object")
    for key in DEFAULT_RETRY:
        if key in raw:
            try:
                policy[key] = float(raw[key])
            except (TypeError, ValueError):
                raise ValidationFailed(f"retry.{key} must be a number") from None
    if policy["initial_delay_seconds"] < 0 or policy["initial_delay_seconds"] > 3600:
        raise ValidationFailed("retry.initial_delay_seconds must be within 0..3600")
    if policy["max_delay_seconds"] < policy["initial_delay_seconds"] or policy["max_delay_seconds"] > 86400:
        raise ValidationFailed("retry.max_delay_seconds must be >= initial and <= 86400")
    if policy["multiplier"] < 1.0 or policy["multiplier"] > 10.0:
        raise ValidationFailed("retry.multiplier must be within 1..10")
    if policy["jitter"] < 0 or policy["jitter"] > 1.0:
        raise ValidationFailed("retry.jitter must be within 0..1")
    return policy


def backoff_delay(policy: dict[str, Any], attempt: int, rand01: float) -> float:
    """Exponential backoff with symmetric jitter. ``rand01`` in [0,1)."""
    if attempt < 1:
        attempt = 1
    base = float(policy.get("initial_delay_seconds", 1.0)) * (
        float(policy.get("multiplier", 2.0)) ** (attempt - 1)
    )
    capped = min(base, float(policy.get("max_delay_seconds", 60.0)))
    jitter = float(policy.get("jitter", 0.2))
    factor = 1.0 + jitter * (2.0 * rand01 - 1.0)
    return max(0.0, capped * factor)


def next_attempt_at(policy: dict[str, Any], attempt: int, now: datetime, rand01: float) -> datetime:
    if now.tzinfo is None:
        now = now.replace(tzinfo=UTC)
    return now + timedelta(seconds=backoff_delay(policy, attempt, rand01))


# --------------------------------------------------------------------------
# Workflow definition validation
# --------------------------------------------------------------------------

_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")
_TYPE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")


@dataclass
class ActivitySpec:
    id: str
    type: str
    depends_on: list[str] = field(default_factory=list)
    input: dict[str, Any] = field(default_factory=dict)
    timeout_seconds: int = 60
    max_attempts: int = 3
    retry: dict[str, Any] = field(default_factory=lambda: dict(DEFAULT_RETRY))


def validate_definition(
    workflow_id: str,
    activities: Any,
    timeout_seconds: Any = None,
    max_payload_bytes: int = 1_000_000,
) -> tuple[list[ActivitySpec], int | None]:
    """Validate a workflow definition. Returns normalised specs + timeout."""
    if not isinstance(workflow_id, str) or not _ID_RE.match(workflow_id):
        raise ValidationFailed("workflow_id must match ^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")
    if timeout_seconds is not None:
        if not isinstance(timeout_seconds, int) or isinstance(timeout_seconds, bool):
            raise ValidationFailed("timeout_seconds must be an integer")
        if timeout_seconds < 1 or timeout_seconds > 604800:
            raise ValidationFailed("timeout_seconds must be within 1..604800")
    if not isinstance(activities, list) or not activities:
        raise ValidationFailed("activities must be a non-empty array")
    if len(activities) > 1000:
        raise ValidationFailed("activities exceeds maximum of 1000")

    specs: list[ActivitySpec] = []
    seen: set[str] = set()
    for idx, raw in enumerate(activities):
        if not isinstance(raw, dict):
            raise ValidationFailed(f"activities[{idx}] must be an object")
        aid = raw.get("id")
        atype = raw.get("type")
        if not isinstance(aid, str) or not _ID_RE.match(aid):
            raise ValidationFailed(f"activities[{idx}].id is invalid")
        if aid in seen:
            raise ValidationFailed(f"duplicate activity id: {aid}")
        seen.add(aid)
        if not isinstance(atype, str) or not _TYPE_RE.match(atype):
            raise ValidationFailed(f"activities[{idx}].type is invalid")
        depends = raw.get("depends_on", []) or []
        if not isinstance(depends, list) or not all(isinstance(d, str) for d in depends):
            raise ValidationFailed(f"activities[{idx}].depends_on must be an array of strings")
        if aid in depends:
            raise ValidationFailed(f"activity {aid} depends on itself")
        if len(set(depends)) != len(depends):
            raise ValidationFailed(f"activity {aid} has duplicate dependencies")
        inp = raw.get("input", {}) or {}
        if not isinstance(inp, dict):
            raise ValidationFailed(f"activities[{idx}].input must be an object")
        timeout = raw.get("timeout_seconds", 60)
        if not isinstance(timeout, int) or isinstance(timeout, bool) or timeout < 1 or timeout > 3600:
            raise ValidationFailed(f"activities[{idx}].timeout_seconds must be within 1..3600")
        max_attempts = raw.get("max_attempts", 3)
        if (
            not isinstance(max_attempts, int)
            or isinstance(max_attempts, bool)
            or max_attempts < 1
            or max_attempts > 20
        ):
            raise ValidationFailed(f"activities[{idx}].max_attempts must be within 1..20")
        specs.append(
            ActivitySpec(
                id=aid,
                type=atype,
                depends_on=list(depends),
                input=inp,
                timeout_seconds=timeout,
                max_attempts=max_attempts,
                retry=normalize_retry(raw.get("retry")),
            )
        )

    ids = {s.id for s in specs}
    for spec in specs:
        for dep in spec.depends_on:
            if dep not in ids:
                raise ValidationFailed(f"activity {spec.id} depends on unknown activity {dep}")

    # Cycle detection (Kahn).
    indegree = {s.id: 0 for s in specs}
    outgoing: dict[str, list[str]] = {s.id: [] for s in specs}
    for spec in specs:
        for dep in spec.depends_on:
            outgoing[dep].append(spec.id)
            indegree[spec.id] += 1
    queue = [aid for aid, deg in indegree.items() if deg == 0]
    visited = 0
    while queue:
        node = queue.pop()
        visited += 1
        for nxt in outgoing[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if visited != len(specs):
        raise ValidationFailed("activity dependency graph contains a cycle")

    import json as _json

    size = len(_json.dumps([s.input for s in specs], default=str).encode())
    if size > max_payload_bytes:
        raise ValidationFailed("activity inputs exceed maximum payload size")
    return specs, timeout_seconds


def new_id() -> uuid.UUID:
    return uuid.uuid4()
```

## src/latch/engine.py

```py
"""Durable execution engine: definitions, runs, queue, leases, fencing.

All state transitions happen inside caller-owned transactions. PostgreSQL
(`func.now()`) is the authoritative clock for lease/deadline decisions.
Task delivery is at-least-once: handlers with external side effects must be
idempotent (keyed e.g. on tenant/run/activity/fencing-safe identifiers).
"""

from __future__ import annotations

import hashlib
import hmac
import json
import logging
import random
import smtplib
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import and_, delete, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from latch.cron import CronSchedule
from latch.domain import (
    ACTIVITY_TRANSITIONS,
    RUN_TRANSITIONS,
    ActivitySpec,
    InvalidTransition,
    assert_transition,
    backoff_delay,
)
from latch.httpsec import safe_request
from latch.models import (
    ActivityRun,
    ExecutionEvent,
    NotificationChannel,
    OutboxEvent,
    Schedule,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)
from latch.observability import redact

TERMINAL_RUN = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}

logger = logging.getLogger("latch.engine")


class LeaseLost(Exception):
    pass


@dataclass
class ClaimedTask:
    activity_pk: uuid.UUID
    tenant_id: uuid.UUID
    run_id: uuid.UUID
    activity_id: str
    activity_type: str
    attempt: int
    fencing_token: int
    timeout_seconds: int
    max_attempts: int
    input: dict[str, Any]
    retry_policy: dict[str, Any]


def db_now(session: Session) -> datetime:
    return session.execute(select(func.now())).scalar_one()


def add_event(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    run_id: uuid.UUID,
    activity_id: str | None = None,
    event_type: str,
    from_status: str | None = None,
    to_status: str | None = None,
    actor: str = "system",
    worker_id: str | None = None,
    message: str | None = None,
    payload: dict[str, Any] | None = None,
) -> ExecutionEvent:
    event = ExecutionEvent(
        tenant_id=tenant_id,
        run_id=run_id,
        activity_id=activity_id,
        event_type=event_type,
        from_status=from_status,
        to_status=to_status,
        actor=actor,
        worker_id=worker_id,
        message=message,
        payload=redact(payload or {}),
    )
    session.add(event)
    return event


def add_outbox(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    aggregate_type: str,
    aggregate_id: str,
    event_type: str,
    payload: dict[str, Any],
) -> OutboxEvent:
    row = OutboxEvent(
        tenant_id=tenant_id,
        aggregate_type=aggregate_type,
        aggregate_id=aggregate_id,
        event_type=event_type,
        payload=redact(payload),
        status="PENDING",
    )
    session.add(row)
    return row


def _transition(table: dict[str, set[str]], current: str, new: str) -> None:
    if current != new:
        assert_transition(table, current, new)


# ---------------------------------------------------------------------------
# Definitions
# ---------------------------------------------------------------------------


def definition_hash(workflow_id: str, name: str, specs: list[ActivitySpec]) -> str:
    canonical = {
        "workflow_id": workflow_id,
        "name": name,
        "activities": [
            {
                "id": s.id,
                "type": s.type,
                "depends_on": s.depends_on,
                "input": s.input,
                "timeout_seconds": s.timeout_seconds,
                "max_attempts": s.max_attempts,
                "retry": s.retry,
            }
            for s in specs
        ],
    }
    return hashlib.sha256(json.dumps(canonical, sort_keys=True, default=str).encode()).hexdigest()


def spec_to_dict(spec: ActivitySpec) -> dict[str, Any]:
    return {
        "id": spec.id,
        "type": spec.type,
        "depends_on": spec.depends_on,
        "input": spec.input,
        "timeout_seconds": spec.timeout_seconds,
        "max_attempts": spec.max_attempts,
        "retry": spec.retry,
    }


def create_definition(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    workflow_id: str,
    name: str,
    description: str | None,
    timeout_seconds: int | None,
    specs: list[ActivitySpec],
    created_by: uuid.UUID | None,
) -> WorkflowDefinition:
    definition = {
        "workflow_id": workflow_id,
        "name": name,
        "description": description,
        "timeout_seconds": timeout_seconds,
        "activities": [spec_to_dict(s) for s in specs],
    }
    digest = definition_hash(workflow_id, name, specs)
    for _attempt in range(5):
        try:
            with session.begin_nested():
                version = (
                    session.execute(
                        select(func.coalesce(func.max(WorkflowDefinition.version), 0)).where(
                            WorkflowDefinition.tenant_id == tenant_id,
                            WorkflowDefinition.workflow_id == workflow_id,
                        )
                    ).scalar_one()
                    + 1
                )
                row = WorkflowDefinition(
                    tenant_id=tenant_id,
                    workflow_id=workflow_id,
                    version=version,
                    name=name,
                    description=description,
                    definition=definition,
                    definition_hash=digest,
                    timeout_seconds=timeout_seconds,
                    created_by=created_by,
                )
                session.add(row)
                session.flush()
            return row
        except IntegrityError:
            continue
    raise RuntimeError("could not allocate definition version after retries")


# ---------------------------------------------------------------------------
# Runs
# ---------------------------------------------------------------------------


def find_run_by_idempotency(session: Session, tenant_id: uuid.UUID, key: str) -> WorkflowRun | None:
    return session.execute(
        select(WorkflowRun).where(WorkflowRun.tenant_id == tenant_id, WorkflowRun.idempotency_key == key)
    ).scalar_one_or_none()


def start_run(
    session: Session,
    *,
    tenant_id: uuid.UUID,
    definition: WorkflowDefinition,
    run_input: dict[str, Any],
    idempotency_key: str | None,
    actor: str,
) -> tuple[WorkflowRun, bool]:
    """Returns (run, created). Duplicate idempotency keys return existing."""
    if idempotency_key:
        existing = find_run_by_idempotency(session, tenant_id, idempotency_key)
        if existing is not None:
            return existing, False
    now = db_now(session)
    deadline = None
    if definition.timeout_seconds:
        deadline = now + timedelta(seconds=definition.timeout_seconds)
    run = WorkflowRun(
        tenant_id=tenant_id,
        definition_id=definition.id,
        workflow_id=definition.workflow_id,
        version=definition.version,
        status="PENDING",
        input=run_input or {},
        idempotency_key=idempotency_key,
        deadline_at=deadline,
    )
    session.add(run)
    session.flush()
    for spec in definition.definition.get("activities", []):
        session.add(
            ActivityRun(
                tenant_id=tenant_id,
                run_id=run.id,
                activity_id=spec["id"],
                activity_type=spec["type"],
                status="PENDING",
                max_attempts=spec.get("max_attempts", 3),
                timeout_seconds=spec.get("timeout_seconds", 60),
                retry_policy=spec.get("retry") or {},
                depends_on=spec.get("depends_on") or [],
                input=spec.get("input") or {},
            )
        )
    session.flush()
    add_event(
        session,
        tenant_id=tenant_id,
        run_id=run.id,
        event_type="run.created",
        from_status=None,
        to_status="PENDING",
        actor=actor,
        payload={"workflow_id": run.workflow_id, "version": run.version},
    )
    _promote_ready(session, run)
    recompute_run(session, run, actor=actor)
    try:
        session.flush()
    except IntegrityError:
        # Lost an idempotency race: return the winner.
        session.rollback()
        if idempotency_key:
            existing = find_run_by_idempotency(session, tenant_id, idempotency_key)
            if existing is not None:
                return existing, False
        raise
    return run, True


def _activities(session: Session, run_id: uuid.UUID) -> list[ActivityRun]:
    return list(
        session.execute(
            select(ActivityRun).where(ActivityRun.run_id == run_id).order_by(ActivityRun.created_at)
        ).scalars()
    )


def _promote_ready(session: Session, run: WorkflowRun, actor: str = "system") -> None:
    acts = _activities(session, run.id)
    by_id = {a.activity_id: a for a in acts}
    for act in acts:
        if act.status != "PENDING":
            continue
        if all((dep in by_id and by_id[dep].status == "COMPLETED") for dep in act.depends_on):
            _transition(ACTIVITY_TRANSITIONS, act.status, "READY")
            act.status = "READY"
            act.next_attempt_at = act.next_attempt_at or db_now(session)
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=run.id,
                activity_id=act.activity_id,
                event_type="activity.ready",
                from_status="PENDING",
                to_status="READY",
                actor=actor,
            )


def _set_run_terminal(
    session: Session, run: WorkflowRun, new_status: str, actor: str, error: str | None = None
) -> None:
    old = run.status
    _transition(RUN_TRANSITIONS, old, new_status)
    run.status = new_status
    run.finished_at = db_now(session)
    if error:
        run.error = error
    add_event(
        session,
        tenant_id=run.tenant_id,
        run_id=run.id,
        event_type=f"run.{new_status.lower()}",
        from_status=old,
        to_status=new_status,
        actor=actor,
        message=error,
    )
    add_outbox(
        session,
        tenant_id=run.tenant_id,
        aggregate_type="workflow_run",
        aggregate_id=str(run.id),
        event_type=f"run.{new_status.lower()}",
        payload={"run_id": str(run.id), "workflow_id": run.workflow_id, "status": new_status},
    )


def _cancel_siblings(session: Session, run: WorkflowRun, actor: str) -> None:
    for act in _activities(session, run.id):
        if act.status in ("PENDING", "READY", "RETRYING", "WAITING_SIGNAL"):
            old = act.status
            act.status = "CANCELLED"
            act.finished_at = db_now(session)
            act.lease_expires_at = None
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=run.id,
                activity_id=act.activity_id,
                event_type="activity.cancelled",
                from_status=old,
                to_status="CANCELLED",
                actor=actor,
            )


def recompute_run(session: Session, run: WorkflowRun, actor: str = "system") -> None:
    """Derive run status from activity states. Call inside the txn."""
    if run.status in TERMINAL_RUN:
        return
    acts = _activities(session, run.id)
    if not acts:
        return
    _promote_ready(session, run, actor=actor)
    acts = _activities(session, run.id)

    if run.cancel_requested:
        _cancel_siblings(session, run, actor)
        if not any(a.status == "RUNNING" for a in acts):
            _set_run_terminal(session, run, "CANCELLED", actor)
        return

    failed = [a for a in acts if a.status in ("FAILED", "DEAD_LETTER", "TIMED_OUT")]
    if failed:
        _cancel_siblings(session, run, actor)
        first = failed[0]
        _set_run_terminal(
            session, run, "FAILED", actor, error=f"{first.activity_id}: {first.error or first.status}"
        )
        return

    if all(a.status == "COMPLETED" for a in acts):
        run.output = {a.activity_id: a.output for a in acts}
        _set_run_terminal(session, run, "COMPLETED", actor)
        return

    new_status = "RUNNING" if any(a.status in ("RUNNING", "READY") for a in acts) else "WAITING"
    if run.status != new_status:
        old = run.status
        _transition(RUN_TRANSITIONS, old, new_status)
        run.status = new_status
        if new_status == "RUNNING" and run.started_at is None:
            run.started_at = db_now(session)
        add_event(
            session,
            tenant_id=run.tenant_id,
            run_id=run.id,
            event_type="run.status_changed",
            from_status=old,
            to_status=new_status,
            actor=actor,
        )


def cancel_run(session: Session, run: WorkflowRun, actor: str) -> WorkflowRun:
    if run.status in TERMINAL_RUN:
        return run
    run.cancel_requested = True
    add_event(
        session,
        tenant_id=run.tenant_id,
        run_id=run.id,
        event_type="run.cancel_requested",
        from_status=run.status,
        to_status=run.status,
        actor=actor,
    )
    recompute_run(session, run, actor=actor)
    session.flush()
    return run


def retry_run(session: Session, run: WorkflowRun, actor: str) -> WorkflowRun:
    if run.status not in ("FAILED", "TIMED_OUT"):
        raise InvalidTransition(f"run in status {run.status} cannot be retried")
    old = run.status
    run.status = "RUNNING"
    run.cancel_requested = False
    run.error = None
    run.output = None
    run.finished_at = None
    add_event(
        session,
        tenant_id=run.tenant_id,
        run_id=run.id,
        event_type="run.retried",
        from_status=old,
        to_status="RUNNING",
        actor=actor,
    )
    for act in _activities(session, run.id):
        if act.status in ("FAILED", "DEAD_LETTER", "TIMED_OUT", "CANCELLED", "WAITING_SIGNAL"):
            act.attempt = 0
            act.error = None
            act.error_code = None
            act.output = None
            act.finished_at = None
            act.worker_id = None
            act.lease_expires_at = None
            act.signal_deadline_at = None
            act.fencing_token = int(act.fencing_token or 0) + 1  # invalidate stale workers
            act.status = "PENDING"
            act.next_attempt_at = db_now(session)
    _promote_ready(session, run, actor=actor)
    # recompute may flip RUNNING->WAITING if nothing is runnable yet; that is fine.
    run.status = "RUNNING" if run.status == "RUNNING" else run.status
    session.flush()
    recompute_run(session, run, actor=actor)
    return run


# ---------------------------------------------------------------------------
# Queue: claim / heartbeat / complete / fail
# ---------------------------------------------------------------------------


def _claimable_run(run: WorkflowRun, now: datetime) -> bool:
    if run.cancel_requested or run.status in TERMINAL_RUN:
        return False
    return run.deadline_at is None or run.deadline_at > now


def claim_activity(
    session: Session,
    *,
    worker_id: str,
    tenant_id: uuid.UUID | None,
    lease_seconds: int,
    per_tenant_concurrency: int = 0,
) -> ClaimedTask | None:
    now = db_now(session)
    stmt = (
        select(ActivityRun)
        .join(WorkflowRun, WorkflowRun.id == ActivityRun.run_id)
        .where(
            or_(
                ActivityRun.status == "READY",
                and_(
                    ActivityRun.status == "RETRYING",
                    ActivityRun.next_attempt_at <= now,
                ),
            ),
            WorkflowRun.cancel_requested.is_(False),
            WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
            or_(WorkflowRun.deadline_at.is_(None), WorkflowRun.deadline_at > now),
        )
        .order_by(
            func.coalesce(ActivityRun.next_attempt_at, ActivityRun.created_at),
            ActivityRun.created_at,
        )
        .limit(50)
        .with_for_update(skip_locked=True, of=ActivityRun)
    )
    if tenant_id is not None:
        stmt = stmt.where(ActivityRun.tenant_id == tenant_id)
    candidates = list(session.execute(stmt).scalars())
    chosen: ActivityRun | None = None
    for cand in candidates:
        if per_tenant_concurrency and per_tenant_concurrency > 0:
            running = session.execute(
                select(func.count()).where(
                    ActivityRun.tenant_id == cand.tenant_id, ActivityRun.status == "RUNNING"
                )
            ).scalar_one()
            if running >= per_tenant_concurrency:
                continue
        chosen = cand
        break
    if chosen is None:
        return None

    run = session.get(WorkflowRun, chosen.run_id)
    assert run is not None
    old_status = chosen.status
    chosen.status = "RUNNING"
    chosen.attempt = int(chosen.attempt or 0) + 1
    chosen.fencing_token = int(chosen.fencing_token or 0) + 1
    chosen.worker_id = worker_id
    chosen.lease_expires_at = now + timedelta(seconds=lease_seconds)
    chosen.started_at = chosen.started_at or now
    chosen.finished_at = None
    chosen.error = None
    chosen.error_code = None
    add_event(
        session,
        tenant_id=chosen.tenant_id,
        run_id=run.id,
        activity_id=chosen.activity_id,
        event_type="activity.claimed",
        from_status=old_status,
        to_status="RUNNING",
        actor=f"worker:{worker_id}",
        worker_id=worker_id,
        payload={"attempt": chosen.attempt, "fencing_token": chosen.fencing_token},
    )
    if run.status == "PENDING":
        recompute_run(session, run, actor=f"worker:{worker_id}")
    elif run.status == "WAITING":
        _transition(RUN_TRANSITIONS, run.status, "RUNNING")
        run.status = "RUNNING"
        if run.started_at is None:
            run.started_at = now
    session.flush()

    # Handler input: static spec input merged with dependency outputs.
    dep_outputs: dict[str, Any] = {}
    if chosen.depends_on:
        acts = {a.activity_id: a for a in _activities(session, run.id)}
        for dep in chosen.depends_on:
            if dep in acts:
                dep_outputs[dep] = acts[dep].output
    merged: dict[str, Any] = dict(chosen.input or {})
    if dep_outputs:
        merged["_dependencies"] = dep_outputs
    if run.input:
        merged.setdefault("_run_input", run.input)
    return ClaimedTask(
        activity_pk=chosen.id,
        tenant_id=chosen.tenant_id,
        run_id=run.id,
        activity_id=chosen.activity_id,
        activity_type=chosen.activity_type,
        attempt=chosen.attempt,
        fencing_token=chosen.fencing_token,
        timeout_seconds=chosen.timeout_seconds,
        max_attempts=chosen.max_attempts,
        input=merged,
        retry_policy=chosen.retry_policy or {},
    )


def _guarded_activity(
    session: Session, pk: uuid.UUID, worker_id: str, fencing_token: int
) -> tuple[ActivityRun, WorkflowRun, datetime] | None:
    act = session.get(ActivityRun, pk)
    if act is None or act.status != "RUNNING":
        return None
    if act.worker_id != worker_id or int(act.fencing_token or 0) != fencing_token:
        return None
    now = db_now(session)
    if act.lease_expires_at is not None and act.lease_expires_at <= now:
        return None
    run = session.get(WorkflowRun, act.run_id)
    if run is None:
        return None
    return act, run, now


def heartbeat_activity(
    session: Session, pk: uuid.UUID, worker_id: str, fencing_token: int, lease_seconds: int
) -> str:
    """Returns ok | lease_lost | cancel_requested | not_found."""
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    if run.status in TERMINAL_RUN:
        return "lease_lost"
    if run.cancel_requested:
        return "cancel_requested"
    act.lease_expires_at = now + timedelta(seconds=lease_seconds)
    session.flush()
    return "ok"


def complete_activity(
    session: Session,
    pk: uuid.UUID,
    worker_id: str,
    fencing_token: int,
    output: dict[str, Any],
) -> str:
    """Returns completed | cancelled | lease_lost."""
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    act.signal_deadline_at = None
    if run.cancel_requested and run.status not in TERMINAL_RUN:
        act.status = "CANCELLED"
        act.finished_at = now
        act.lease_expires_at = None
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.cancelled",
            from_status="RUNNING",
            to_status="CANCELLED",
            actor=f"worker:{worker_id}",
            worker_id=worker_id,
        )
        recompute_run(session, run, actor=f"worker:{worker_id}")
        session.flush()
        return "cancelled"
    act.status = "COMPLETED"
    act.output = output if isinstance(output, dict) else {"result": output}
    act.finished_at = now
    act.lease_expires_at = None
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.completed",
        from_status="RUNNING",
        to_status="COMPLETED",
        actor=f"worker:{worker_id}",
        worker_id=worker_id,
        payload={"attempt": act.attempt},
    )
    add_outbox(
        session,
        tenant_id=act.tenant_id,
        aggregate_type="activity_run",
        aggregate_id=str(act.id),
        event_type="activity.completed",
        payload={
            "run_id": str(run.id),
            "activity_id": act.activity_id,
            "output": act.output,
        },
    )
    if run.status not in TERMINAL_RUN:
        recompute_run(session, run, actor=f"worker:{worker_id}")
    session.flush()
    return "completed"


def fail_activity(
    session: Session,
    pk: uuid.UUID,
    worker_id: str,
    fencing_token: int,
    *,
    error: str,
    error_code: str,
    classification: str,  # transient | permanent | timeout | cancelled
) -> str:
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    act.signal_deadline_at = None
    actor = f"worker:{worker_id}"
    run_terminal = run.status in TERMINAL_RUN

    if classification == "cancelled" or (run.cancel_requested and not run_terminal):
        act.status = "CANCELLED"
        act.finished_at = now
        act.lease_expires_at = None
        act.error = error
        act.error_code = error_code
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.cancelled",
            from_status="RUNNING",
            to_status="CANCELLED",
            actor=actor,
            worker_id=worker_id,
            message=error,
        )
        if not run_terminal:
            recompute_run(session, run, actor=actor)
        session.flush()
        return "cancelled"

    if classification == "permanent" or run_terminal:
        act.status = "FAILED"
        act.finished_at = now
        act.lease_expires_at = None
        act.error = error
        act.error_code = error_code
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.failed",
            from_status="RUNNING",
            to_status="FAILED",
            actor=actor,
            worker_id=worker_id,
            message=error,
            payload={"error_code": error_code, "attempt": act.attempt},
        )
        if not run_terminal:
            recompute_run(session, run, actor=actor)
        session.flush()
        return "failed"

    # Transient (including timeouts)
    if act.attempt < act.max_attempts:
        delay = backoff_delay(act.retry_policy or {}, act.attempt, random.random())
        act.status = "RETRYING"
        act.next_attempt_at = now + timedelta(seconds=delay)
        act.lease_expires_at = None
        act.error = error
        act.error_code = error_code
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=run.id,
            activity_id=act.activity_id,
            event_type="activity.retry_scheduled",
            from_status="RUNNING",
            to_status="RETRYING",
            actor=actor,
            worker_id=worker_id,
            message=error,
            payload={"error_code": error_code, "attempt": act.attempt, "delay_seconds": delay},
        )
        if not run_terminal:
            recompute_run(session, run, actor=actor)
        session.flush()
        return "retrying"

    new_status = "TIMED_OUT" if classification == "timeout" else "DEAD_LETTER"
    act.status = new_status
    act.finished_at = now
    act.lease_expires_at = None
    act.error = error
    act.error_code = error_code
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type=f"activity.{new_status.lower()}",
        from_status="RUNNING",
        to_status=new_status,
        actor=actor,
        worker_id=worker_id,
        message=error,
        payload={"error_code": error_code, "attempt": act.attempt},
    )
    if not run_terminal:
        recompute_run(session, run, actor=actor)
    session.flush()
    return new_status.lower()


# ---------------------------------------------------------------------------
# Signals, schedules, retention
# ---------------------------------------------------------------------------


def park_activity(
    session: Session, pk: uuid.UUID, worker_id: str, fencing_token: int, signal_name: str | None
) -> str:
    """Park a claimed wait_signal activity until a signal arrives."""
    guarded = _guarded_activity(session, pk, worker_id, fencing_token)
    if guarded is None:
        return "lease_lost"
    act, run, now = guarded
    act.status = "WAITING_SIGNAL"
    act.lease_expires_at = None
    timeout_s = (act.input or {}).get("signal_timeout_seconds")
    if isinstance(timeout_s, int | float) and timeout_s and float(timeout_s) > 0:
        act.signal_deadline_at = now + timedelta(seconds=float(timeout_s))
    if signal_name:
        merged = dict(act.input or {})
        merged.setdefault("signal", signal_name)
        act.input = merged
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.waiting_signal",
        from_status="RUNNING",
        to_status="WAITING_SIGNAL",
        actor=f"worker:{worker_id}",
        worker_id=worker_id,
        payload={"signal": signal_name},
    )
    if run.status not in TERMINAL_RUN:
        recompute_run(session, run, actor=f"worker:{worker_id}")
    session.flush()
    return "parked"


def signal_activity(
    session: Session,
    run: WorkflowRun,
    *,
    signal_name: str | None,
    payload: dict[str, Any],
    actor: str,
) -> ActivityRun | None:
    """Deliver a signal to the oldest WAITING_SIGNAL activity (optionally
    filtered by signal name). Returns the activity or None."""
    now = db_now(session)
    candidates = [
        a
        for a in _activities(session, run.id)
        if a.status == "WAITING_SIGNAL"
        and (signal_name is None or (a.input or {}).get("signal") == signal_name)
    ]
    if not candidates:
        return None
    act = candidates[0]
    merged = dict(act.input or {})
    merged["_signal"] = payload
    act.input = merged
    act.status = "READY"
    act.signal_deadline_at = None
    act.next_attempt_at = now
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.signal_received",
        from_status="WAITING_SIGNAL",
        to_status="READY",
        actor=actor,
        payload={"signal": signal_name, "payload": payload},
    )
    recompute_run(session, run, actor=actor)
    session.flush()
    return act


def signal_activity_by_pk(
    session: Session,
    activity_pk: uuid.UUID,
    *,
    tenant_id: uuid.UUID,
    payload: dict[str, Any],
    actor: str,
) -> ActivityRun | None:
    """Deliver a signal to one specific parked activity (approval inbox)."""
    act = session.get(ActivityRun, activity_pk)
    if act is None or act.tenant_id != tenant_id or act.status != "WAITING_SIGNAL":
        return None
    run = session.get(WorkflowRun, act.run_id)
    if run is None:
        return None
    now = db_now(session)
    merged = dict(act.input or {})
    merged["_signal"] = payload
    act.input = merged
    act.status = "READY"
    act.signal_deadline_at = None
    act.next_attempt_at = now
    add_event(
        session,
        tenant_id=act.tenant_id,
        run_id=run.id,
        activity_id=act.activity_id,
        event_type="activity.signal_received",
        from_status="WAITING_SIGNAL",
        to_status="READY",
        actor=actor,
        payload={"signal": merged.get("signal"), "payload": payload},
    )
    recompute_run(session, run, actor=actor)
    session.flush()
    return act


def process_schedules(session: Session) -> int:
    """Fire due schedules. Each firing is an idempotent run creation keyed
    by (schedule, scheduled slot), so reconciler races cannot duplicate."""
    now = db_now(session)
    due = list(
        session.execute(
            select(Schedule)
            .where(Schedule.enabled.is_(True), Schedule.next_run_at.is_not(None), Schedule.next_run_at <= now)
            .order_by(Schedule.next_run_at)
            .limit(100)
            .with_for_update(skip_locked=True)
        ).scalars()
    )
    fired = 0
    for schedule in due:
        slot = schedule.next_run_at
        assert slot is not None
        stmt = select(WorkflowDefinition).where(
            WorkflowDefinition.tenant_id == schedule.tenant_id,
            WorkflowDefinition.workflow_id == schedule.workflow_id,
        )
        if schedule.version is not None:
            stmt = stmt.where(WorkflowDefinition.version == schedule.version)
        definition = session.execute(
            stmt.order_by(WorkflowDefinition.version.desc()).limit(1)
        ).scalar_one_or_none()
        if definition is None:
            schedule.enabled = False
            schedule.next_run_at = None
            schedule.last_error = f"workflow {schedule.workflow_id} not found; schedule disabled"
            continue
        run, _created = start_run(
            session,
            tenant_id=schedule.tenant_id,
            definition=definition,
            run_input=schedule.input or {},
            idempotency_key=f"schedule:{schedule.id}:{slot.isoformat()}",
            actor=f"schedule:{schedule.id}",
        )
        schedule.last_run_at = now
        schedule.last_run_id = run.id
        schedule.last_error = None
        schedule.next_run_at = CronSchedule(schedule.cron_expression).next_after(now)
        fired += 1
    session.flush()
    return fired


def purge_retention(
    session: Session,
    *,
    retention_days: int,
    batch_limit: int = 1000,
    tenant_id: uuid.UUID | None = None,
) -> int:
    """Delete terminal runs finished before the retention cutoff (cascade
    removes activities, events and outbox rows). ``tenant_id=None`` purges
    deployment-wide (worker reconciler); the API always passes its tenant."""
    if retention_days <= 0:
        return 0
    now = db_now(session)
    cutoff = now - timedelta(days=retention_days)
    stmt = select(WorkflowRun.id).where(
        WorkflowRun.status.in_(list(TERMINAL_RUN)),
        WorkflowRun.finished_at.is_not(None),
        WorkflowRun.finished_at < cutoff,
    )
    if tenant_id is not None:
        stmt = stmt.where(WorkflowRun.tenant_id == tenant_id)
    ids = list(session.execute(stmt.limit(batch_limit)).scalars())
    if not ids:
        return 0
    session.execute(delete(WorkflowRun).where(WorkflowRun.id.in_(ids)))
    session.flush()
    return len(ids)


# ---------------------------------------------------------------------------
# Workers / reconciliation / outbox
# ---------------------------------------------------------------------------


def register_worker(
    session: Session,
    *,
    worker_id: str,
    tenant_id: uuid.UUID | None,
    host: str,
    pid: int,
    concurrency: int,
    metadata: dict[str, Any] | None = None,
) -> Worker:
    now = db_now(session)
    row = session.get(Worker, worker_id)
    if row is None:
        row = Worker(
            worker_id=worker_id,
            tenant_id=tenant_id,
            host=host,
            pid=pid,
            concurrency=concurrency,
            status="online",
            worker_metadata=metadata or {},
            last_heartbeat_at=now,
        )
        session.add(row)
    else:
        row.tenant_id = tenant_id
        row.host = host
        row.pid = pid
        row.concurrency = concurrency
        row.status = "online"
        row.worker_metadata = metadata or row.worker_metadata
        row.last_heartbeat_at = now
    session.flush()
    return row


def worker_heartbeat(session: Session, worker_id: str) -> bool:
    row = session.get(Worker, worker_id)
    if row is None:
        return False
    row.last_heartbeat_at = db_now(session)
    row.status = "online"
    session.flush()
    return True


def worker_offline(session: Session, worker_id: str) -> None:
    row = session.get(Worker, worker_id)
    if row is not None:
        row.status = "offline"
        session.flush()


def reconcile(session: Session, *, retention_days: int = 0) -> dict[str, int]:
    """Expire leases, enforce run deadlines, fire schedules, purge retained
    runs past the retention window, and recompute affected runs."""
    now = db_now(session)
    counts = {
        "leases_expired": 0,
        "runs_timed_out": 0,
        "runs_recomputed": 0,
        "schedules_fired": 0,
        "runs_purged": 0,
        "signals_timed_out": 0,
    }

    expired = list(
        session.execute(
            select(ActivityRun).where(
                ActivityRun.status == "RUNNING",
                ActivityRun.lease_expires_at.is_not(None),
                ActivityRun.lease_expires_at <= now,
            )
        ).scalars()
    )
    affected_runs: set[uuid.UUID] = set()
    for act in expired:
        run = session.get(WorkflowRun, act.run_id)
        affected_runs.add(act.run_id)
        if run is not None and run.cancel_requested and run.status not in TERMINAL_RUN:
            act.status = "CANCELLED"
            act.finished_at = now
            act.error = "lease expired after cancellation"
            act.error_code = "LEASE_EXPIRED"
        elif act.attempt < act.max_attempts:
            delay = backoff_delay(act.retry_policy or {}, act.attempt, random.random())
            act.status = "RETRYING"
            act.next_attempt_at = now + timedelta(seconds=delay)
            act.error = "worker lease expired"
            act.error_code = "LEASE_EXPIRED"
        else:
            act.status = "DEAD_LETTER"
            act.finished_at = now
            act.error = "worker lease expired; attempts exhausted"
            act.error_code = "LEASE_EXPIRED"
        act.lease_expires_at = None
        act.worker_id = None
        add_event(
            session,
            tenant_id=act.tenant_id,
            run_id=act.run_id,
            activity_id=act.activity_id,
            event_type="activity.lease_expired",
            from_status="RUNNING",
            to_status=act.status,
            actor="reconciler",
            message=act.error,
        )
        counts["leases_expired"] += 1

    timed_out_runs = list(
        session.execute(
            select(WorkflowRun).where(
                WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
                WorkflowRun.deadline_at.is_not(None),
                WorkflowRun.deadline_at <= now,
            )
        ).scalars()
    )
    for run in timed_out_runs:
        affected_runs.add(run.id)
        _cancel_siblings(session, run, "reconciler")
        _set_run_terminal(session, run, "TIMED_OUT", "reconciler", error="workflow deadline exceeded")
        counts["runs_timed_out"] += 1

    # Signal deadlines: parked activities whose signal never arrived.
    signal_timed_out = list(
        session.execute(
            select(ActivityRun)
            .where(
                ActivityRun.status == "WAITING_SIGNAL",
                ActivityRun.signal_deadline_at.is_not(None),
                ActivityRun.signal_deadline_at <= now,
            )
            .limit(100)
        ).scalars()
    )
    for act in signal_timed_out:
        affected_runs.add(act.run_id)
        on_timeout = (act.input or {}).get("on_signal_timeout", "fail")
        act.signal_deadline_at = None
        if on_timeout == "continue":
            merged = dict(act.input or {})
            merged["_signal"] = {"timeout": True, "signal": merged.get("signal")}
            act.input = merged
            act.status = "READY"
            act.next_attempt_at = now
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=act.run_id,
                activity_id=act.activity_id,
                event_type="activity.signal_timeout_continue",
                from_status="WAITING_SIGNAL",
                to_status="READY",
                actor="reconciler",
            )
        else:
            act.status = "FAILED"
            act.finished_at = now
            act.error = "signal deadline exceeded"
            act.error_code = "SIGNAL_TIMEOUT"
            add_event(
                session,
                tenant_id=act.tenant_id,
                run_id=act.run_id,
                activity_id=act.activity_id,
                event_type="activity.signal_timeout",
                from_status="WAITING_SIGNAL",
                to_status="FAILED",
                actor="reconciler",
                message=act.error,
            )
        counts["signals_timed_out"] += 1

    for run_id in affected_runs:
        run = session.get(WorkflowRun, run_id)
        if run is not None and run.status not in TERMINAL_RUN:
            recompute_run(session, run, actor="reconciler")
            counts["runs_recomputed"] += 1

    counts["schedules_fired"] = process_schedules(session)
    if retention_days and retention_days > 0:
        counts["runs_purged"] = purge_retention(session, retention_days=retention_days)
    session.flush()
    return counts


def _sign_webhook(secret: str | None, body: bytes) -> str | None:
    """Sign with the FIRST secret in a comma-separated rotation list.

    Receivers should accept signatures from any secret in the list during
    rotation (verify against each), then drop the old secret once receivers
    confirm the new one works.
    """
    if not secret:
        return None
    current = secret.split(",")[0].strip()
    if not current:
        return None
    return "sha256=" + hmac.new(current.encode(), body, hashlib.sha256).hexdigest()


def _deliver_notifications(
    session: Session,
    row: OutboxEvent,
    envelope: dict[str, Any],
    body: bytes,
    *,
    smtp_host: str | None,
    smtp_port: int,
    smtp_username: str | None,
    smtp_password: str | None,
    smtp_from: str,
    smtp_use_tls: bool,
    timeout_seconds: float,
    webhook_allow_private: bool = False,
    webhook_allow_hosts: frozenset[str] = frozenset(),
) -> int:
    """Deliver one outbox event to the tenant's notification channels.

    Returns the number of successful deliveries. Failures are logged and
    never affect the outbox row itself (channels are best-effort mirrors;
    the configured global webhook / DB record remains authoritative)."""
    channels = list(
        session.execute(
            select(NotificationChannel).where(
                NotificationChannel.tenant_id == row.tenant_id,
                NotificationChannel.enabled.is_(True),
            )
        ).scalars()
    )
    delivered = 0
    for channel in channels:
        events = channel.events or []
        if events and row.event_type not in events and "*" not in events:
            continue
        try:
            if channel.kind == "webhook":
                headers = {"Content-Type": "application/json", "X-Latch-Event": row.event_type}
                sig = _sign_webhook(channel.secret, body)
                if sig:
                    headers["X-Latch-Signature"] = sig
                resp = safe_request(
                    "POST",
                    channel.target,
                    body=body,
                    headers=headers,
                    timeout=timeout_seconds,
                    allow_private=webhook_allow_private,
                    allow_hosts=webhook_allow_hosts,
                )
                if not (200 <= resp.status < 300):
                    raise RuntimeError(f"webhook HTTP {resp.status}")
            elif channel.kind == "slack":
                text = (
                    f"Latch {row.event_type} — {row.aggregate_type} {row.aggregate_id} "
                    f"(tenant {row.tenant_id})"
                )
                resp = safe_request(
                    "POST",
                    channel.target,
                    body=json.dumps({"text": text}).encode(),
                    headers={"Content-Type": "application/json"},
                    timeout=timeout_seconds,
                    allow_private=webhook_allow_private,
                    allow_hosts=webhook_allow_hosts,
                )
                if not (200 <= resp.status < 300):
                    raise RuntimeError(f"slack HTTP {resp.status}")
            elif channel.kind == "email":
                if not smtp_host:
                    logger.warning("notification channel %s: SMTP not configured, skipped", channel.id)
                    continue
                message = (
                    f"Subject: [Latch] {row.event_type} — {row.aggregate_id}\r\n"
                    f"From: {smtp_from}\r\nTo: {channel.target}\r\n\r\n"
                    + json.dumps(envelope, indent=2, sort_keys=True, default=str)
                )
                with smtplib.SMTP(smtp_host, smtp_port, timeout=timeout_seconds) as smtp:
                    if smtp_use_tls:
                        smtp.starttls()
                    if smtp_username:
                        smtp.login(smtp_username, smtp_password or "")
                    smtp.sendmail(smtp_from, [channel.target], message)
            else:
                logger.warning("notification channel %s: unknown kind %r", channel.id, channel.kind)
                continue
            delivered += 1
        except Exception as exc:
            logger.warning(
                "notification delivery failed channel=%s kind=%s error=%s",
                channel.id,
                channel.kind,
                exc,
            )
    return delivered


def publish_outbox(
    session: Session,
    *,
    limit: int = 100,
    webhook_url: str | None = None,
    webhook_secret: str | None = None,
    webhook_max_attempts: int = 5,
    timeout_seconds: float = 5.0,
    smtp_host: str | None = None,
    smtp_port: int = 587,
    smtp_username: str | None = None,
    smtp_password: str | None = None,
    smtp_from: str = "latch@localhost",
    smtp_use_tls: bool = True,
    webhook_allow_private: bool = False,
    webhook_allow_hosts: frozenset[str] = frozenset(),
) -> int:
    """Deliver due outbox rows.

    Without a webhook URL the database itself is the delivery sink: rows are
    marked PUBLISHED as the durable record (subscribers poll ``GET /outbox``).
    With a webhook URL each event is POSTed as JSON with an optional
    ``X-Latch-Signature: sha256=...`` HMAC header; failures retry with
    backoff and end in FAILED after ``webhook_max_attempts``.

    Note: delivery happens while holding the row locks in this transaction
    (bounded by ``timeout_seconds`` per row), which keeps at-least-once
    semantics simple: a crash mid-delivery redelivers on the next pass.
    Receivers must therefore be idempotent.
    """
    now = db_now(session)
    rows = list(
        session.execute(
            select(OutboxEvent)
            .where(
                OutboxEvent.status == "PENDING",
                or_(OutboxEvent.next_attempt_at.is_(None), OutboxEvent.next_attempt_at <= now),
            )
            .order_by(OutboxEvent.created_at)
            .limit(limit)
            .with_for_update(skip_locked=True)
        ).scalars()
    )
    delivered = 0

    def _notify(row_: OutboxEvent, envelope_: dict[str, Any], body_: bytes) -> None:
        _deliver_notifications(
            session,
            row_,
            envelope_,
            body_,
            smtp_host=smtp_host,
            smtp_port=smtp_port,
            smtp_username=smtp_username,
            smtp_password=smtp_password,
            smtp_from=smtp_from,
            smtp_use_tls=smtp_use_tls,
            timeout_seconds=timeout_seconds,
            webhook_allow_private=webhook_allow_private,
            webhook_allow_hosts=webhook_allow_hosts,
        )

    try:
        for row in rows:
            row.attempts = int(row.attempts or 0) + 1
            envelope = {
                "id": str(row.id),  # stable event identity across retries (dedupe key)
                "event": row.event_type,
                "aggregate_type": row.aggregate_type,
                "aggregate_id": row.aggregate_id,
                "tenant_id": str(row.tenant_id),
                "payload": row.payload,
                "created_at": row.created_at.isoformat() if row.created_at else None,
                "timestamp": now.isoformat(),
            }
            body = json.dumps(envelope, sort_keys=True, default=str).encode()

            if not webhook_url:
                row.status = "PUBLISHED"
                row.published_at = now
                row.last_error = None
                delivered += 1
                _notify(row, envelope, body)
                continue
            headers = {
                "Content-Type": "application/json",
                "X-Latch-Event": row.event_type,
                "X-Latch-Delivery-Attempt": str(row.attempts),
            }
            signature = _sign_webhook(webhook_secret, body)
            if signature:
                headers["X-Latch-Signature"] = signature
            assert webhook_url is not None
            try:
                # Connection-time pinned-IP delivery (anti DNS-rebinding);
                # safe_request raises ValueError for blocked destinations.
                resp = safe_request(
                    "POST",
                    webhook_url,
                    body=body,
                    headers=headers,
                    timeout=timeout_seconds,
                    allow_private=webhook_allow_private,
                    allow_hosts=webhook_allow_hosts,
                )
                if 200 <= resp.status < 300:
                    row.status = "PUBLISHED"
                    row.published_at = now
                    row.last_error = None
                    delivered += 1
                    _notify(row, envelope, body)
                    continue
                last_error = f"webhook returned HTTP {resp.status}"
            except Exception as exc:  # network error: retryable until attempts exhausted
                last_error = f"{type(exc).__name__}: {exc}"
            row.last_error = last_error
            if row.attempts >= webhook_max_attempts:
                row.status = "FAILED"
            else:
                delay = backoff_delay(
                    {
                        "initial_delay_seconds": 5.0,
                        "max_delay_seconds": 300.0,
                        "multiplier": 2.0,
                        "jitter": 0.2,
                    },
                    row.attempts,
                    random.random(),
                )
                row.next_attempt_at = now + timedelta(seconds=delay)
    finally:
        pass
    session.flush()
    return delivered


def queue_counts(session: Session, tenant_id: uuid.UUID | None = None) -> dict[str, Any]:
    stmt = select(ActivityRun.status, func.count()).group_by(ActivityRun.status)
    if tenant_id is not None:
        stmt = stmt.where(ActivityRun.tenant_id == tenant_id)
    counts = {str(k): int(v) for k, v in session.execute(stmt).all()}
    oldest_ready = session.execute(
        select(func.min(ActivityRun.created_at))
        .where(ActivityRun.status == "READY")
        .where(ActivityRun.tenant_id == tenant_id)
        if tenant_id
        else select(func.min(ActivityRun.created_at)).where(ActivityRun.status == "READY")
    ).scalar_one_or_none()
    tenants_stmt = select(
        ActivityRun.tenant_id,
        ActivityRun.status,
        func.count(),
    ).group_by(ActivityRun.tenant_id, ActivityRun.status)
    if tenant_id is not None:
        tenants_stmt = tenants_stmt.where(ActivityRun.tenant_id == tenant_id)
    per_tenant: dict[str, dict[str, Any]] = {}
    for tid, status, n in session.execute(tenants_stmt).all():
        entry = per_tenant.setdefault(
            str(tid), {"tenant_id": str(tid), "ready": 0, "running": 0, "dead_letter": 0}
        )
        if status == "READY":
            entry["ready"] = int(n)
        elif status == "RUNNING":
            entry["running"] = int(n)
        elif status == "DEAD_LETTER":
            entry["dead_letter"] = int(n)
    return {
        "counts": counts,
        "dead_letter": counts.get("DEAD_LETTER", 0),
        "retrying": counts.get("RETRYING", 0),
        "running": counts.get("RUNNING", 0),
        "ready": counts.get("READY", 0),
        "oldest_ready_at": oldest_ready.isoformat() if oldest_ready else None,
        "tenants": list(per_tenant.values()),
    }
```

## src/latch/handlers.py

```py
"""Activity handler registry and built-in handlers.

Handlers are trusted worker code registered by the deploying team. Workflow
definitions only *name* an activity type; they can never supply code.
"""

from __future__ import annotations

import asyncio
import uuid
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

from latch.domain import PermanentError, TransientError

__all__ = [
    "ActivityContext",
    "Handler",
    "HandlerRegistry",
    "PermanentError",
    "TransientError",
    "builtin_handlers",
]

Handler = Callable[[dict[str, Any], "ActivityContext"], Awaitable[dict[str, Any]]]


@dataclass
class ActivityContext:
    tenant_id: uuid.UUID
    run_id: uuid.UUID
    activity_id: str
    activity_type: str
    attempt: int
    fencing_token: int
    worker_id: str


class HandlerRegistry:
    def __init__(self) -> None:
        self._handlers: dict[str, Handler] = {}

    def register(self, activity_type: str, handler: Handler) -> Handler:
        self._handlers[activity_type] = handler
        return handler

    def decorator(self, activity_type: str):
        def wrap(fn: Handler) -> Handler:
            self.register(activity_type, fn)
            return fn

        return wrap

    def get(self, activity_type: str) -> Handler | None:
        return self._handlers.get(activity_type)

    def types(self) -> list[str]:
        return sorted(self._handlers)


async def _echo(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    return {"echo": input}


async def _noop(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    return {"ok": True}


async def _sleep(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    seconds = float(input.get("seconds", 0))
    if seconds < 0 or seconds > 3600:
        raise PermanentError("sleep.seconds must be within 0..3600")
    await asyncio.sleep(seconds)
    return {"slept_seconds": seconds}


async def _flaky(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    """Fail transiently on attempts <= fail_times, then succeed.

    Deterministic and resumable: the decision uses only ctx.attempt, so a
    crashed/restarted worker behaves identically on retry.
    """
    fail_times = int(input.get("fail_times", 1))
    if ctx.attempt <= fail_times:
        raise TransientError(f"flaky failure on attempt {ctx.attempt}")
    return {"ok": True, "attempts": ctx.attempt}


async def _wait_signal(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    """Completes after a signal has been delivered (worker parks the
    activity in WAITING_SIGNAL until then; see engine.park_activity)."""
    return {"signal": input.get("_signal"), "waited": True}


async def _upper(input: dict[str, Any], ctx: ActivityContext) -> dict[str, Any]:
    text = input.get("text")
    if not isinstance(text, str):
        raise PermanentError("upper.text must be a string")
    return {"text": text.upper()}


def builtin_handlers() -> HandlerRegistry:
    registry = HandlerRegistry()
    registry.register("echo", _echo)
    registry.register("noop", _noop)
    registry.register("sleep", _sleep)
    registry.register("flaky", _flaky)
    registry.register("upper", _upper)
    registry.register("wait_signal", _wait_signal)
    return registry
```

## src/latch/httpsec.py

```py
"""Connection-time outbound HTTP security (anti-SSRF / DNS-rebinding).

``safe_request`` resolves the hostname ONCE via a time-bounded resolver
(daemon thread + bounded semaphore, so a wedged DNS server cannot suspend
the caller past the overall deadline or accumulate unbounded threads),
validates every resolved IP, then connects to a validated IP directly.
For HTTPS the TLS handshake uses SNI + certificate hostname verification
against the original hostname, so pinning does not weaken TLS. Redirects
are never followed (a 3xx is just a response status), response bodies are
size-bounded, and only http/https schemes on policy-allowed ports are
reachable. Private/loopback destinations require either an explicit
development opt-in or an exact entry in the per-host allowlist
(``LATCH_WEBHOOK_ALLOW_HOSTS``); metadata/link-local ranges are always
blocked.
"""

from __future__ import annotations

import contextlib
import ipaddress
import queue
import socket
import ssl
import threading
import time
from urllib.parse import urlparse

# Bounded concurrent resolutions: a stuck resolver holds one slot (daemon
# thread) until it returns; beyond the cap, new resolutions fail fast
# instead of accumulating threads. The CALLER always respects its deadline.
_RESOLVE_SEMAPHORE = threading.BoundedSemaphore(16)


def _resolve(host: str, port: int, timeout: float, getaddrinfo_fn) -> list:
    """Resolve ``host`` with a hard caller-side timeout.

    Runs getaddrinfo on a daemon thread under a bounded semaphore, so a
    wedged resolver cannot suspend the caller past ``timeout`` and cannot
    accumulate unbounded threads (stuck slots are released when the
    resolver eventually returns; the thread dies with the process).
    """
    if not _RESOLVE_SEMAPHORE.acquire(blocking=False):
        raise TimeoutError("too many concurrent DNS resolutions")
    result_q: queue.Queue = queue.Queue(maxsize=1)

    def worker() -> None:
        try:
            result_q.put(("ok", getaddrinfo_fn(host, port, proto=socket.IPPROTO_TCP)))
        except BaseException as exc:  # noqa: BLE001 - forwarded to caller
            result_q.put(("err", exc))
        finally:
            _RESOLVE_SEMAPHORE.release()

    thread = threading.Thread(target=worker, daemon=True, name="latch-dns-resolve")
    thread.start()
    try:
        kind, value = result_q.get(timeout=timeout)
    except queue.Empty:
        raise TimeoutError(f"DNS resolution timed out after {timeout:.1f}s for {host!r}") from None
    if kind == "err":
        raise value
    return value


def _ip_block_reason(ip_str: str, allow_private: bool, host_allowed: bool = False) -> str | None:
    try:
        ip = ipaddress.ip_address(ip_str)
    except ValueError:
        return f"unparsable address {ip_str!r}"
    # IPv4-mapped IPv6 must be judged by the embedded IPv4 address.
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    if ip.is_link_local or ip.is_reserved or ip.is_multicast or ip.is_unspecified:
        return f"{ip} is a blocked range (link-local/reserved/multicast)"
    # Private/loopback require general opt-in (dev) OR an exact allowlist
    # entry for this destination (precise internal destinations only).
    if not allow_private and not host_allowed and (ip.is_private or ip.is_loopback):
        return f"{ip} is private/loopback"
    return None


def _host_allowed(host: str, ip_str: str | None, allow_hosts: frozenset[str]) -> bool:
    return host in allow_hosts or (ip_str is not None and ip_str in allow_hosts)


def url_block_reason(
    url: str,
    *,
    allow_private: bool = False,
    allow_hosts: frozenset[str] = frozenset(),
    resolve_timeout: float = 3.0,
) -> str | None:
    """Pre-flight check used at configuration time (fast feedback).

    The authoritative enforcement is at connection time in ``safe_request``;
    this helper exists so bad targets are rejected when configured.
    Resolution is time-bounded (see ``_resolve``).
    """
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return f"scheme {parsed.scheme!r} not allowed"
    host = parsed.hostname
    if not host:
        return "missing host"
    if host in {"metadata.google.internal", "metadata"}:
        return "cloud metadata host"
    host_allowed = _host_allowed(host, None, allow_hosts)
    port = _effective_port(parsed, allow_private=allow_private or host_allowed)
    if isinstance(port, str):
        return port
    try:
        infos = _resolve(host, port, resolve_timeout, socket.getaddrinfo)
    except TimeoutError as exc:
        return str(exc)
    except socket.gaierror as exc:
        return f"cannot resolve host: {exc}"
    for info in infos:
        ip_str = info[4][0]
        reason = _ip_block_reason(ip_str, allow_private, _host_allowed(host, ip_str, allow_hosts))
        if reason:
            return reason
    return None


def _effective_port(parsed, *, allow_private: bool) -> int | str:
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        return f"scheme {parsed.scheme!r} not allowed"
    try:
        port = parsed.port
    except ValueError:
        return "invalid port"
    if port is None:
        return 443 if scheme == "https" else 80
    if not allow_private and port not in (80, 443):
        return f"port {port} not allowed (only 80/443 unless private targets are allowed)"
    return port


class SafeResponse:
    def __init__(self, status: int, body: bytes):
        self.status = status
        self.body = body


def safe_request(
    method: str,
    url: str,
    *,
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 5.0,
    allow_private: bool = False,
    ssl_context: ssl.SSLContext | None = None,
    max_response_bytes: int = 65_536,
    max_header_bytes: int = 65_536,
    deadline_seconds: float = 30.0,
    allow_hosts: frozenset[str] = frozenset(),
    _getaddrinfo=socket.getaddrinfo,
) -> SafeResponse:
    """Send one HTTP request to a validated, pinned destination IP.

    A single monotonic deadline covers DNS, connect, TLS, write, and read;
    ``timeout`` bounds each individual blocking operation within it.
    Redirects are never followed. Response bodies are truncated at
    ``max_response_bytes`` and header blocks larger than
    ``max_header_bytes`` are rejected.

    Raises ValueError when the destination is blocked by policy; raises
    OSError/ssl errors on connection failures.
    """
    deadline = time.monotonic() + deadline_seconds
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        raise ValueError(f"scheme {parsed.scheme!r} not allowed")
    host = parsed.hostname
    if not host:
        raise ValueError("missing host")
    if host in {"metadata.google.internal", "metadata"}:
        raise ValueError("cloud metadata host blocked")
    host_allowed_early = _host_allowed(host, None, allow_hosts)
    port_or_err = _effective_port(parsed, allow_private=allow_private or host_allowed_early)
    if isinstance(port_or_err, str):
        raise ValueError(port_or_err)
    port = port_or_err

    # Resolve ONCE (time-bounded, on a daemon thread so a wedged resolver
    # cannot suspend the caller past the deadline) and validate every
    # candidate; connect to a validated IP.
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("outbound request deadline exceeded before DNS resolution")
    infos = _resolve(host, port, remaining, _getaddrinfo)
    candidates: list[str] = []
    for info in infos:
        ip_str = info[4][0]
        reason = _ip_block_reason(ip_str, allow_private, _host_allowed(host, ip_str, allow_hosts))
        if reason:
            raise ValueError(f"destination blocked: {reason}")
        candidates.append(ip_str)
    if not candidates:
        raise ValueError("no addresses resolved")

    path = parsed.path or "/"
    if parsed.query:
        path += f"?{parsed.query}"
    request_headers = {"Host": host if port in (80, 443) else f"{host}:{port}", "Connection": "close"}
    if headers:
        request_headers.update(headers)
    if body is not None:
        request_headers.setdefault("Content-Length", str(len(body)))
    head = "\r\n".join(
        [f"{method.upper()} {path} HTTP/1.1", *[f"{k}: {v}" for k, v in request_headers.items()], "", ""]
    )
    payload = head.encode() + (body or b"")

    def _remaining() -> float:
        left = deadline - time.monotonic()
        if left <= 0:
            raise TimeoutError("outbound request deadline exceeded")
        return min(timeout, left)

    last_exc: Exception | None = None
    for ip_str in candidates:
        family = socket.AF_INET6 if ":" in ip_str else socket.AF_INET
        raw_sock = socket.socket(family, socket.SOCK_STREAM)
        raw_sock.settimeout(_remaining())
        try:
            raw_sock.connect((ip_str, port))
            sock: socket.socket = raw_sock
            if scheme == "https":
                context = ssl_context or ssl.create_default_context()
                raw_sock.settimeout(_remaining())
                sock = context.wrap_socket(raw_sock, server_hostname=host)
            sock.settimeout(_remaining())
            sock.sendall(payload)
            response_bytes = b""
            header_end = -1
            while len(response_bytes) <= max_response_bytes + max_header_bytes:
                if time.monotonic() >= deadline:
                    raise TimeoutError("outbound request deadline exceeded during body read")
                sock.settimeout(_remaining())
                chunk = sock.recv(8192)
                if not chunk:
                    break
                response_bytes += chunk
                if header_end < 0:
                    header_end = response_bytes.find(b"\r\n\r\n")
                    if header_end > max_header_bytes:
                        raise ValueError("response headers exceed size bound")
            sock.close()
            if header_end < 0 and b"\r\n\r\n" not in response_bytes:
                raise ValueError("response headers exceed size bound or missing")
            status_line = response_bytes.split(b"\r\n", 1)[0].decode("latin-1", "replace")
            parts = status_line.split()
            status = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
            header_end = response_bytes.find(b"\r\n\r\n")
            resp_body = response_bytes[header_end + 4 :] if header_end >= 0 else b""
            return SafeResponse(status=status, body=resp_body[:max_response_bytes])
        except Exception as exc:  # try the next validated address
            last_exc = exc
            with contextlib.suppress(Exception):
                raw_sock.close()
    raise OSError(f"all validated addresses failed: {last_exc}")
```

## src/latch/main.py

```py
"""API server entry point (`latch-server`) and migration helper (`latch-migrate`)."""

from __future__ import annotations

from latch.api import create_app
from latch.config import get_settings

app = create_app()


def main() -> None:
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "latch.main:app", host=settings.host, port=settings.port, log_level=settings.log_level.lower()
    )


def migrate() -> None:
    from alembic import command
    from alembic.config import Config

    cfg = Config("alembic.ini")
    command.upgrade(cfg, "head")


if __name__ == "__main__":
    main()
```

## src/latch/models.py

```py
"""Persistence models. PostgreSQL is the authoritative store.

Every tenant-owned row carries ``tenant_id``; queries must always scope by it.
"""

from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import (
    JSON,
    BigInteger,
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

JSON_TYPE = JSONB().with_variant(JSON, "sqlite")


class Base(DeclarativeBase):
    pass


def _uuid_pk() -> Mapped[uuid.UUID]:
    return mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)


def _ts() -> Mapped[datetime]:
    return mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())


class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[uuid.UUID] = _uuid_pk()
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    slug: Mapped[str] = mapped_column(String(80), unique=True, nullable=False, index=True)
    # Per-tenant quotas (0 = unlimited). Enforced on run creation.
    max_runs_per_day: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    max_active_runs: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    suspended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("tenant_id", "email", name="uq_users_tenant_email"),
        UniqueConstraint("oidc_issuer", "oidc_subject", name="uq_users_oidc_identity"),
    )

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    email: Mapped[str] = mapped_column(String(320), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(500), nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False, default="viewer")  # admin|operator|viewer
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    is_platform_admin: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="false"
    )
    # Stable OIDC identity mapping (issuer + subject). NULL for password users.
    oidc_issuer: Mapped[str | None] = mapped_column(String(500))
    oidc_subject: Mapped[str | None] = mapped_column(String(255))
    created_at: Mapped[datetime] = _ts()


class Session(Base):
    __tablename__ = "sessions"

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()


class ApiKey(Base):
    __tablename__ = "api_keys"

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    key_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    prefix: Mapped[str] = mapped_column(String(24), nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False, default="operator")
    created_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    last_used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()


class WorkflowDefinition(Base):
    __tablename__ = "workflow_definitions"
    __table_args__ = (UniqueConstraint("tenant_id", "workflow_id", "version", name="uq_definition_version"),)

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    workflow_id: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    definition: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False)
    definition_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    timeout_seconds: Mapped[int | None] = mapped_column(Integer)
    created_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    created_at: Mapped[datetime] = _ts()


class WorkflowRun(Base):
    __tablename__ = "workflow_runs"
    __table_args__ = (
        UniqueConstraint("tenant_id", "idempotency_key", name="uq_run_tenant_idempotency"),
        Index("ix_runs_claim", "tenant_id", "status", "created_at"),
    )

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    definition_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("workflow_definitions.id", ondelete="RESTRICT"), nullable=False
    )
    workflow_id: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING", index=True)
    input: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    output: Mapped[dict | None] = mapped_column(JSON_TYPE)
    error: Mapped[str | None] = mapped_column(Text)
    idempotency_key: Mapped[str | None] = mapped_column(String(200))
    cancel_requested: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    deadline_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )


class ActivityRun(Base):
    __tablename__ = "activity_runs"
    __table_args__ = (
        UniqueConstraint("run_id", "activity_id", name="uq_activity_per_run"),
        Index("ix_activities_claim", "status", "next_attempt_at", "lease_expires_at"),
        Index("ix_activities_tenant_status", "tenant_id", "status"),
    )

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    run_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("workflow_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    activity_id: Mapped[str] = mapped_column(String(120), nullable=False)
    activity_type: Mapped[str] = mapped_column(String(120), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING", index=True)
    attempt: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    max_attempts: Mapped[int] = mapped_column(Integer, nullable=False, default=3)
    timeout_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=60)
    retry_policy: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    depends_on: Mapped[list] = mapped_column(JSON_TYPE, nullable=False, default=list)
    input: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    output: Mapped[dict | None] = mapped_column(JSON_TYPE)
    error: Mapped[str | None] = mapped_column(Text)
    error_code: Mapped[str | None] = mapped_column(String(80))
    worker_id: Mapped[str | None] = mapped_column(String(80), index=True)
    fencing_token: Mapped[int] = mapped_column(BigInteger, nullable=False, default=0)
    lease_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    signal_deadline_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_attempt_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )


class ExecutionEvent(Base):
    __tablename__ = "execution_events"
    __table_args__ = (Index("ix_events_run_created", "run_id", "created_at"),)

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    run_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("workflow_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    activity_id: Mapped[str | None] = mapped_column(String(120))
    event_type: Mapped[str] = mapped_column(String(60), nullable=False)
    from_status: Mapped[str | None] = mapped_column(String(20))
    to_status: Mapped[str | None] = mapped_column(String(20))
    actor: Mapped[str] = mapped_column(String(80), nullable=False, default="system")
    worker_id: Mapped[str | None] = mapped_column(String(80))
    message: Mapped[str | None] = mapped_column(Text)
    payload: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    created_at: Mapped[datetime] = _ts()


class OutboxEvent(Base):
    __tablename__ = "outbox_events"
    __table_args__ = (Index("ix_outbox_pending", "status", "next_attempt_at"),)

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    aggregate_type: Mapped[str] = mapped_column(String(60), nullable=False)
    aggregate_id: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    event_type: Mapped[str] = mapped_column(String(80), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING", index=True)
    attempts: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    next_attempt_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_error: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = _ts()
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class OidcState(Base):
    __tablename__ = "oidc_states"

    state: Mapped[str] = mapped_column(String(64), primary_key=True)
    tenant_slug: Mapped[str] = mapped_column(String(80), nullable=False)
    code_verifier: Mapped[str | None] = mapped_column(String(128))
    nonce: Mapped[str | None] = mapped_column(String(64))
    created_at: Mapped[datetime] = _ts()
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class UserTotp(Base):
    __tablename__ = "user_totps"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    secret_encrypted: Mapped[str] = mapped_column(Text, nullable=False)
    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()


class MfaTicket(Base):
    __tablename__ = "mfa_tickets"

    token_hash: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    # Bound at issuance: "browser" (cookie-only response) or "machine"
    # (bearer token allowed). A ticket can never be reclassified by headers.
    flow: Mapped[str] = mapped_column(String(16), nullable=False, default="browser", server_default="browser")
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_at: Mapped[datetime] = _ts()


class PasswordReset(Base):
    __tablename__ = "password_resets"

    token_hash: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = _ts()


class NotificationChannel(Base):
    __tablename__ = "notification_channels"

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    kind: Mapped[str] = mapped_column(String(20), nullable=False)  # webhook|slack|email
    target: Mapped[str] = mapped_column(String(500), nullable=False)  # URL or email address
    secret: Mapped[str | None] = mapped_column(String(500))
    events: Mapped[list] = mapped_column(JSON_TYPE, nullable=False, default=list)
    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = _ts()


class Schedule(Base):
    __tablename__ = "schedules"
    __table_args__ = (Index("ix_schedules_due", "enabled", "next_run_at"),)

    id: Mapped[uuid.UUID] = _uuid_pk()
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True
    )
    workflow_id: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    version: Mapped[int | None] = mapped_column(Integer)
    cron_expression: Mapped[str] = mapped_column(String(120), nullable=False)
    input: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, index=True)
    next_run_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), index=True)
    last_run_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_run_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    last_error: Mapped[str | None] = mapped_column(Text)
    created_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    created_at: Mapped[datetime] = _ts()
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )


class RateLimitBucket(Base):
    """Fixed-window counters backing multi-instance rate limiting."""

    __tablename__ = "rate_limit_buckets"

    bucket_key: Mapped[str] = mapped_column(String(32), primary_key=True)
    window_start: Mapped[datetime] = mapped_column(DateTime(timezone=True), primary_key=True)
    count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)


class Worker(Base):
    __tablename__ = "workers"

    worker_id: Mapped[str] = mapped_column(String(80), primary_key=True)
    tenant_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), index=True)
    host: Mapped[str] = mapped_column(String(200), nullable=False, default="")
    pid: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    concurrency: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="online")
    worker_metadata: Mapped[dict] = mapped_column("metadata", JSON_TYPE, nullable=False, default=dict)
    last_heartbeat_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    started_at: Mapped[datetime] = _ts()
```

## src/latch/observability.py

```py
"""Structured JSON logging, correlation IDs, and payload redaction."""

from __future__ import annotations

import json
import logging
import os
import uuid
from contextvars import ContextVar
from typing import Any

correlation_id_var: ContextVar[str] = ContextVar("correlation_id", default="-")
_SENSITIVE = {"password", "secret", "token", "api_key", "authorization", "access_token"}


def new_correlation_id() -> str:
    return uuid.uuid4().hex[:16]


def redact(value: Any, depth: int = 0) -> Any:
    """Recursively redact sensitive mapping keys before logging/serialising."""
    if depth > 6:
        return "<truncated>"
    if isinstance(value, dict):
        return {
            k: ("<redacted>" if k.lower() in _SENSITIVE else redact(v, depth + 1)) for k, v in value.items()
        }
    if isinstance(value, list | tuple):
        return [redact(v, depth + 1) for v in value]
    return value


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "logger": record.name,
            "correlation_id": correlation_id_var.get(),
            "message": record.getMessage(),
        }
        extra = getattr(record, "extra_fields", None)
        if isinstance(extra, dict):
            payload.update(redact(extra))
        if record.exc_info and record.exc_info[0] is not None:
            payload["error"] = self.formatException(record.exc_info)
        return json.dumps(payload, default=str)


def configure_logging(level: str = "INFO") -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger("latch")
    root.handlers = [handler]
    root.setLevel(level)
    root.propagate = False


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(f"latch.{name}")


def log_event(logger: logging.Logger, level: int, message: str, **fields: Any) -> None:
    logger.log(level, message, extra={"extra_fields": fields})


_tracer: Any = None


def get_tracer() -> Any:
    """Return the OpenTelemetry tracer, or None when OTEL is unavailable."""
    global _tracer
    if _tracer is None:
        try:
            from opentelemetry import trace

            _tracer = trace.get_tracer("latch")
        except Exception:
            _tracer = False
    return _tracer or None


def configure_tracing(service_name: str = "latch") -> bool:
    """Wire an OTLP/HTTP exporter when OTEL_EXPORTER_OTLP_ENDPOINT is set.

    No-op (returns False) when unset or the SDK/exporter packages are
    unavailable — the API already uses a no-op tracer in that case.
    """
    endpoint = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT")
    if not endpoint:
        return False
    try:
        from opentelemetry import trace
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        resource = Resource.create({"service.name": os.environ.get("OTEL_SERVICE_NAME", service_name)})
        provider = TracerProvider(resource=resource)
        provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint)))
        trace.set_tracer_provider(provider)
        get_logger("observability").info("tracing configured endpoint=%s", endpoint)
        return True
    except Exception as exc:  # exporter misconfiguration must not break the app
        get_logger("observability").warning("tracing setup failed: %s", exc)
        return False
```

## src/latch/oidc.py

```py
"""OIDC relying-party helpers: discovery, PKCE, and ID-token verification.

Security posture:
- Authorization Code Flow with PKCE (S256) and a one-time, expiring
  ``state`` plus ``nonce`` (state rows live in the database).
- ID tokens are verified against the issuer's JWKS (RS256) with strict
  issuer/audience/expiry/nonce/azp checks before any identity is trusted.
- JWKS is cached but refetched when an unknown ``kid`` appears (key
  rotation). Discovery documents are cached per issuer for the process.
"""

from __future__ import annotations

import base64
import hashlib
import json
import secrets
import time
from typing import Any

import httpx

_discovery_cache: dict[str, dict[str, Any]] = {}
_jwks_cache: dict[str, dict[str, Any]] = {}


class OidcError(Exception):
    pass


def generate_pkce() -> tuple[str, str]:
    verifier = secrets.token_urlsafe(32)
    digest = hashlib.sha256(verifier.encode()).digest()
    challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    return verifier, challenge


def fetch_discovery(issuer_url: str, timeout: float = 10.0) -> dict[str, Any]:
    issuer = issuer_url.rstrip("/")
    if issuer not in _discovery_cache:
        resp = httpx.get(f"{issuer}/.well-known/openid-configuration", timeout=timeout)
        resp.raise_for_status()
        doc = resp.json()
        for required in ("authorization_endpoint", "token_endpoint", "userinfo_endpoint"):
            if required not in doc:
                raise OidcError(f"discovery document missing {required}")
        _discovery_cache[issuer] = doc
    return _discovery_cache[issuer]


def _fetch_jwks(jwks_uri: str, timeout: float = 10.0) -> dict[str, Any]:
    if jwks_uri not in _jwks_cache:
        resp = httpx.get(jwks_uri, timeout=timeout)
        resp.raise_for_status()
        _jwks_cache[jwks_uri] = resp.json()
    return _jwks_cache[jwks_uri]


def _b64url_decode(data: str) -> bytes:
    padded = data + "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(padded.encode())


def _public_key_from_jwk(jwk: dict[str, Any]):
    from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicNumbers

    n = int.from_bytes(_b64url_decode(jwk["n"]), "big")
    e = int.from_bytes(_b64url_decode(jwk["e"]), "big")
    return RSAPublicNumbers(e, n).public_key()


def verify_id_token(
    id_token: str,
    *,
    issuer: str,
    client_id: str,
    nonce: str | None,
    timeout: float = 10.0,
    clock_skew_seconds: int = 60,
) -> dict[str, Any]:
    """Verify an RS256 ID token end-to-end and return its claims.

    Raises OidcError on any signature/claim failure — callers must not
    fall back to trusting unverified claims or userinfo-only identity.
    """
    parts = id_token.split(".")
    if len(parts) != 3:
        raise OidcError("malformed ID token")
    header_b64, payload_b64, signature_b64 = parts
    try:
        header = json.loads(_b64url_decode(header_b64))
        claims = json.loads(_b64url_decode(payload_b64))
        signature = _b64url_decode(signature_b64)
    except Exception as exc:
        raise OidcError(f"unparsable ID token: {exc}") from exc
    if header.get("alg") != "RS256":
        raise OidcError(f"unsupported ID token alg {header.get('alg')!r}")
    kid = header.get("kid")
    if not kid:
        raise OidcError("ID token has no kid")

    discovery = fetch_discovery(issuer, timeout=timeout)
    jwks_uri = discovery.get("jwks_uri")
    if not jwks_uri:
        raise OidcError("discovery document has no jwks_uri")
    jwks = _fetch_jwks(jwks_uri, timeout=timeout)
    jwk = next((k for k in jwks.get("keys", []) if k.get("kid") == kid), None)
    if jwk is None:  # possible key rotation: refetch once
        _jwks_cache.pop(jwks_uri, None)
        jwks = _fetch_jwks(jwks_uri, timeout=timeout)
        jwk = next((k for k in jwks.get("keys", []) if k.get("kid") == kid), None)
    if jwk is None:
        raise OidcError(f"unknown signing key kid={kid!r}")

    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric import padding
    from cryptography.hazmat.primitives.hashes import SHA256

    signing_input = f"{header_b64}.{payload_b64}".encode()
    try:
        _public_key_from_jwk(jwk).verify(signature, signing_input, padding.PKCS1v15(), SHA256())
    except InvalidSignature as exc:
        raise OidcError("ID token signature verification failed") from exc

    expected_issuer = discovery.get("issuer", issuer.rstrip("/"))
    if claims.get("iss") != expected_issuer:
        raise OidcError("ID token issuer mismatch")
    aud = claims.get("aud")
    audiences = [aud] if isinstance(aud, str) else list(aud or [])
    if client_id not in audiences:
        raise OidcError("ID token audience mismatch")
    if "azp" in claims and claims["azp"] != client_id:
        raise OidcError("ID token authorized party mismatch")
    now = int(time.time())
    exp = claims.get("exp")
    if not isinstance(exp, int) or exp < now - clock_skew_seconds:
        raise OidcError("ID token expired")
    nbf = claims.get("nbf")
    if isinstance(nbf, int) and nbf > now + clock_skew_seconds:
        raise OidcError("ID token not yet valid")
    if nonce is not None and claims.get("nonce") != nonce:
        raise OidcError("ID token nonce mismatch")
    if not claims.get("sub"):
        raise OidcError("ID token has no subject")
    return claims
```

## src/latch/ratelimit.py

```py
"""Rate limiting with an explicit failure policy.

PostgreSQL is authoritative (shared across replicas). Failure policy:

- **Authentication-sensitive paths** (login, token issuance, MFA verify,
  password reset/change, bootstrap): **fail closed** — when the limiter
  store is unavailable the request is rejected with
  ``rate_limit_unavailable`` so an outage cannot become an unlimited
  credential-guessing window.
- **All other paths**: fail open (availability wins; the primary handlers
  will fail on their own if the database is down).

Failures are classified (connection / pool / timeout / deadlock / other),
counted in process counters exported via ``/metrics``, and logged
structured — never with credentials or raw connection strings.

The ``memory`` backend is a single-process fallback for local development
only; production startup refuses it (see `api.create_app`).
"""

from __future__ import annotations

import hashlib
import time
from collections import defaultdict, deque
from datetime import UTC, datetime, timedelta
from typing import Literal

from sqlalchemy import text

from latch.observability import get_logger, log_event

logger = get_logger("ratelimit")

AUTH_SENSITIVE_PREFIXES = (
    "/api/v1/auth/login",
    "/api/v1/auth/token",
    "/api/v1/auth/bootstrap",
    "/api/v1/auth/mfa/verify",
    "/api/v1/auth/mfa/setup",
    "/api/v1/auth/mfa/confirm",
    "/api/v1/auth/mfa/disable",
    "/api/v1/auth/change-password",
    "/api/v1/auth/password-reset",
)

CheckResult = Literal["allow", "limited", "unavailable"]

_counters: dict[str, int] = defaultdict(int)
_memory_buckets: dict[str, deque[float]] = defaultdict(deque)


def failure_counters() -> dict[str, int]:
    return dict(_counters)


def _classify(exc: BaseException) -> str:
    name = type(exc).__name__
    text = f"{name} {exc}".lower()
    if "deadlock" in text:
        return "deadlock"
    if "timeout" in text or "timed out" in text or "canceling statement" in text:
        return "timeout"
    if "pool" in text or "too many connections" in text or "remaining connection slots" in text:
        return "pool_exhausted"
    if any(
        k in text
        for k in ("connect", "connection refused", "operational", "could not connect", "server closed")
    ):
        return "connection"
    return "unexpected"


def is_auth_sensitive(path: str) -> bool:
    return any(path == p or path.startswith(p + "/") for p in AUTH_SENSITIVE_PREFIXES)


def _resolve_session(session_factory):
    """Accept either a sessionmaker or a factory returning one (or a Session)."""
    from sqlalchemy.orm import Session

    produced = session_factory()
    if isinstance(produced, Session):
        return produced
    return produced()


def _db_increment(session_factory, bucket_key: str, limit: int) -> bool:
    """Atomically increment the fixed-window counter. Returns True if limited."""
    session = _resolve_session(session_factory)
    try:
        window = datetime.now(UTC).replace(second=0, microsecond=0)
        key = hashlib.sha256(bucket_key.encode()).hexdigest()[:32]
        count = session.execute(
            text(
                "INSERT INTO rate_limit_buckets (bucket_key, window_start, count) "
                "VALUES (:k, :w, 1) "
                "ON CONFLICT (bucket_key, window_start) "
                "DO UPDATE SET count = rate_limit_buckets.count + 1 "
                "RETURNING count"
            ),
            {"k": key, "w": window},
        ).scalar_one()
        session.execute(
            text("DELETE FROM rate_limit_buckets WHERE window_start < :old"),
            {"old": window - timedelta(hours=1)},
        )
        session.commit()
        return int(count) > limit
    finally:
        session.close()


def check(
    *,
    backend: str,
    bucket_key: str,
    path: str,
    limit: int,
    session_factory,
) -> CheckResult:
    """Return allow / limited / unavailable for one request."""
    if path == "/health/live":
        return "allow"  # liveness probes must never depend on the limiter store
    if backend == "database":
        try:
            limited = _db_increment(session_factory, bucket_key, limit)
        except Exception as exc:
            kind = _classify(exc)
            _counters["failures_total"] += 1
            _counters[f"failures_{kind}_total"] += 1
            sensitive = is_auth_sensitive(path)
            if sensitive:
                _counters["failures_closed_total"] += 1
            log_event(
                logger,
                30,
                "rate_limit_store_unavailable",
                error_class=kind,
                path=path,
                auth_sensitive=sensitive,
                policy="closed" if sensitive else "open",
            )
            return "unavailable" if sensitive else "allow"
        if limited:
            _counters["limited_total"] += 1
            return "limited"
        return "allow"

    # memory backend (local development only; production refuses it)
    bucket = _memory_buckets[bucket_key]
    now = time.monotonic()
    while bucket and now - bucket[0] > 60:
        bucket.popleft()
    if len(bucket) >= limit:
        _counters["limited_total"] += 1
        return "limited"
    bucket.append(now)
    return "allow"
```

## src/latch/schemas.py

```py
"""Pydantic request schemas for the HTTP API."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------


class BootstrapIn(BaseModel):
    tenant_name: str = Field(min_length=1, max_length=200)
    tenant_slug: str = Field(min_length=1, max_length=80, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    admin_email: str = Field(min_length=3, max_length=320)
    password: str = Field(min_length=8, max_length=256)


class LoginIn(BaseModel):
    tenant_slug: str
    email: str
    password: str


class UserIn(BaseModel):
    email: str = Field(min_length=3, max_length=320)
    password: str = Field(min_length=8, max_length=256)
    role: str = "viewer"


class ApiKeyIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    role: str = "operator"
    expires_days: int | None = Field(default=None, ge=1, le=3650)


class RetryIn(BaseModel):
    initial_delay_seconds: float | None = None
    max_delay_seconds: float | None = None
    multiplier: float | None = None
    jitter: float | None = None


class ActivityIn(BaseModel):
    id: str
    type: str
    depends_on: list[str] = []
    input: dict[str, Any] = {}
    timeout_seconds: int = 60
    max_attempts: int = 3
    retry: RetryIn | None = None


class DefinitionIn(BaseModel):
    workflow_id: str
    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    timeout_seconds: int | None = None
    activities: list[ActivityIn]


class StartRunIn(BaseModel):
    workflow_id: str
    version: int | None = None
    input: dict[str, Any] = {}
    idempotency_key: str | None = None


class ChangePasswordIn(BaseModel):
    current_password: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=8, max_length=256)


class ScheduleIn(BaseModel):
    workflow_id: str
    version: int | None = None
    cron: str = Field(min_length=9, max_length=120)
    input: dict[str, Any] = {}


class SchedulePatchIn(BaseModel):
    enabled: bool


class SignalIn(BaseModel):
    signal: str | None = None
    payload: dict[str, Any] = {}


class RetentionIn(BaseModel):
    days: int = Field(ge=1, le=3650)


class QuotasIn(BaseModel):
    max_runs_per_day: int | None = Field(default=None, ge=0, le=1_000_000)
    max_active_runs: int | None = Field(default=None, ge=0, le=1_000_000)


class RollbackIn(BaseModel):
    version: int = Field(ge=1)


class MfaCodeIn(BaseModel):
    code: str = Field(min_length=1, max_length=16)


class MfaVerifyIn(BaseModel):
    ticket: str = Field(min_length=1, max_length=256)
    code: str = Field(min_length=1, max_length=16)


class MfaDisableIn(BaseModel):
    password: str = Field(min_length=1, max_length=256)


class PlatformTenantIn(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    slug: str = Field(min_length=1, max_length=80, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    admin_email: str = Field(min_length=3, max_length=320)
    admin_password: str = Field(min_length=8, max_length=256)


class PlatformPatchIn(BaseModel):
    suspended: bool


class NotificationIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    kind: str = Field(pattern=r"^(webhook|slack|email)$")
    target: str = Field(min_length=3, max_length=500)
    secret: str | None = Field(default=None, max_length=500)
    events: list[str] = []


class SignalDeliverIn(BaseModel):
    payload: dict[str, Any] = {}


class PasswordResetRequestIn(BaseModel):
    tenant_slug: str = Field(min_length=1, max_length=80)
    email: str = Field(min_length=3, max_length=320)


class PasswordResetConfirmIn(BaseModel):
    token: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=8, max_length=256)


# ---------------------------------------------------------------------------
# App factory
```

## src/latch/security.py

```py
"""Passwords, opaque session tokens, and API keys.

Passwords: PBKDF2-HMAC-SHA256 (stdlib, 600k iterations, per-password salt).
Tokens/API keys: high-entropy secrets, only SHA-256 hashes are stored.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import uuid
from dataclasses import dataclass

_PBKDF2_ITERATIONS = 600_000
ROLES = ("admin", "operator", "viewer")


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, _PBKDF2_ITERATIONS)
    salt_b64 = base64.b64encode(salt).decode()
    digest_b64 = base64.b64encode(digest).decode()
    return f"pbkdf2_sha256${_PBKDF2_ITERATIONS}${salt_b64}${digest_b64}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _algo, iterations, salt_b64, digest_b64 = stored.split("$", 3)
        expected = base64.b64decode(digest_b64)
        salt = base64.b64decode(salt_b64)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, int(iterations))
    except Exception:
        return False
    return hmac.compare_digest(actual, expected)


def hash_secret(secret: str) -> str:
    return hashlib.sha256(secret.encode()).hexdigest()


def new_session_token() -> str:
    return "latch_sess_" + secrets.token_urlsafe(32)


def new_api_key() -> tuple[str, str, str]:
    """Returns (plaintext, prefix, sha256_hash). Plaintext is shown once."""
    prefix = secrets.token_hex(4)
    secret = secrets.token_urlsafe(32)
    plaintext = f"latch_{prefix}_{secret}"
    return plaintext, prefix, hash_secret(plaintext)


@dataclass
class Principal:
    tenant_id: uuid.UUID
    tenant_slug: str
    role: str
    user_id: uuid.UUID | None = None
    user_email: str | None = None
    api_key_id: uuid.UUID | None = None
    session_id: uuid.UUID | None = None
    is_platform_admin: bool = False

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"

    @property
    def can_operate(self) -> bool:
        return self.role in ("admin", "operator")

    @property
    def actor(self) -> str:
        if self.user_email:
            return f"user:{self.user_email}"
        return f"api_key:{self.api_key_id}"
```

## src/latch/serializers.py

```py
"""Response serializers (pure dict builders; no DB access)."""

from __future__ import annotations

from datetime import UTC, datetime

from latch.models import (
    ActivityRun,
    ApiKey,
    ExecutionEvent,
    OutboxEvent,
    Schedule,
    Tenant,
    User,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)

# ---------------------------------------------------------------------------


def _iso(dt: datetime | None) -> str | None:
    return dt.isoformat() if dt else None


def tenant_out(t: Tenant) -> dict:
    return {"id": str(t.id), "name": t.name, "slug": t.slug, "created_at": _iso(t.created_at)}


def user_out(u: User) -> dict:
    return {
        "id": str(u.id),
        "tenant_id": str(u.tenant_id),
        "email": u.email,
        "role": u.role,
        "is_active": u.is_active,
        "is_platform_admin": bool(getattr(u, "is_platform_admin", False)),
        "created_at": _iso(u.created_at),
    }


def definition_out(d: WorkflowDefinition) -> dict:
    acts = d.definition.get("activities", [])
    return {
        "id": str(d.id),
        "tenant_id": str(d.tenant_id),
        "workflow_id": d.workflow_id,
        "version": d.version,
        "name": d.name,
        "description": d.description,
        "timeout_seconds": d.timeout_seconds,
        "definition": d.definition,
        "hash": d.definition_hash,
        "activity_count": len(acts),
        "created_at": _iso(d.created_at),
    }


def activity_out(a: ActivityRun) -> dict:
    return {
        "id": str(a.id),
        "activity_id": a.activity_id,
        "type": a.activity_type,
        "status": a.status,
        "attempt": a.attempt,
        "max_attempts": a.max_attempts,
        "depends_on": a.depends_on,
        "input": a.input,
        "output": a.output,
        "error": a.error,
        "error_code": a.error_code,
        "worker_id": a.worker_id,
        "fencing_token": a.fencing_token,
        "timeout_seconds": a.timeout_seconds,
        "next_attempt_at": _iso(a.next_attempt_at),
        "lease_expires_at": _iso(a.lease_expires_at),
        "created_at": _iso(a.created_at),
        "updated_at": _iso(a.updated_at),
        "started_at": _iso(a.started_at),
        "finished_at": _iso(a.finished_at),
    }


def run_out(r: WorkflowRun, activities: list[ActivityRun] | None = None) -> dict:
    out = {
        "id": str(r.id),
        "tenant_id": str(r.tenant_id),
        "definition_id": str(r.definition_id),
        "workflow_id": r.workflow_id,
        "version": r.version,
        "status": r.status,
        "input": r.input,
        "output": r.output,
        "error": r.error,
        "idempotency_key": r.idempotency_key,
        "cancel_requested": r.cancel_requested,
        "deadline_at": _iso(r.deadline_at),
        "created_at": _iso(r.created_at),
        "started_at": _iso(r.started_at),
        "finished_at": _iso(r.finished_at),
        "updated_at": _iso(r.updated_at),
    }
    if activities is not None:
        out["activities"] = [activity_out(a) for a in activities]
        out["activity_count"] = len(activities)
    return out


def event_out(e: ExecutionEvent) -> dict:
    return {
        "id": e.id,
        "tenant_id": str(e.tenant_id),
        "run_id": str(e.run_id),
        "activity_id": e.activity_id,
        "type": e.event_type,
        "from_status": e.from_status,
        "to_status": e.to_status,
        "actor": e.actor,
        "worker_id": e.worker_id,
        "message": e.message,
        "payload": e.payload,
        "created_at": _iso(e.created_at),
    }


def worker_out(w: Worker, stale_seconds: int) -> dict:
    heartbeat_age = None
    effective = w.status
    if w.last_heartbeat_at is not None:
        now = datetime.now(UTC)
        hb = w.last_heartbeat_at
        if hb.tzinfo is None:
            hb = hb.replace(tzinfo=UTC)
        heartbeat_age = (now - hb).total_seconds()
        if heartbeat_age > stale_seconds:
            effective = "stale"
    return {
        "worker_id": w.worker_id,
        "tenant_id": str(w.tenant_id) if w.tenant_id else None,
        "host": w.host,
        "pid": w.pid,
        "concurrency": w.concurrency,
        "status": effective,
        "metadata": w.worker_metadata,
        "last_heartbeat_at": _iso(w.last_heartbeat_at),
        "started_at": _iso(w.started_at),
        "heartbeat_age_seconds": heartbeat_age,
    }


def key_out(k: ApiKey) -> dict:
    return {
        "id": str(k.id),
        "name": k.name,
        "prefix": k.prefix,
        "role": k.role,
        "created_at": _iso(k.created_at),
        "last_used_at": _iso(k.last_used_at),
        "expires_at": _iso(k.expires_at),
        "revoked_at": _iso(k.revoked_at),
        "revoked": k.revoked_at is not None,
    }


def outbox_out(o: OutboxEvent) -> dict:
    return {
        "id": str(o.id),
        "tenant_id": str(o.tenant_id),
        "aggregate_type": o.aggregate_type,
        "aggregate_id": o.aggregate_id,
        "event_type": o.event_type,
        "payload": o.payload,
        "status": o.status,
        "attempts": o.attempts,
        "next_attempt_at": _iso(o.next_attempt_at),
        "last_error": o.last_error,
        "created_at": _iso(o.created_at),
        "published_at": _iso(o.published_at),
    }


def schedule_out(s: Schedule) -> dict:
    return {
        "id": str(s.id),
        "tenant_id": str(s.tenant_id),
        "workflow_id": s.workflow_id,
        "version": s.version,
        "cron": s.cron_expression,
        "input": s.input,
        "enabled": s.enabled,
        "next_run_at": _iso(s.next_run_at),
        "last_run_at": _iso(s.last_run_at),
        "last_run_id": str(s.last_run_id) if s.last_run_id else None,
        "last_error": s.last_error,
        "created_at": _iso(s.created_at),
        "updated_at": _iso(s.updated_at),
    }


def paginate(items: list, total: int, limit: int, offset: int) -> dict:
    return {"items": items, "total": total, "limit": limit, "offset": offset}


# ---------------------------------------------------------------------------
# Request schemas
```

## src/latch/totp.py

```py
"""TOTP (RFC 6238) generation/verification and secret encryption at rest.

Secrets are encrypted with Fernet using LATCH_TOTP_ENCRYPTION_KEY
(a Fernet key: ``python -c "from cryptography.fernet import Fernet;
print(Fernet.generate_key().decode())"``). MFA setup refuses to run
without a configured key rather than storing plaintext secrets.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import os
import secrets
import struct
import time
from urllib.parse import quote


def generate_secret() -> str:
    """Random 20-byte secret, base32-encoded (authenticator-friendly)."""
    return base64.b32encode(secrets.token_bytes(20)).decode().rstrip("=")


def _decode_secret(secret_b32: str) -> bytes:
    padded = secret_b32.upper() + "=" * (-len(secret_b32) % 8)
    return base64.b32decode(padded)


def hotp(secret_b32: str, counter: int, digits: int = 6) -> str:
    key = _decode_secret(secret_b32)
    msg = struct.pack(">Q", counter)
    digest = hmac.new(key, msg, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    binary = struct.unpack(">I", digest[offset : offset + 4])[0] & 0x7FFFFFFF
    return str(binary % (10**digits)).zfill(digits)


def totp_at(secret_b32: str, at_time: float, digits: int = 6, period: int = 30) -> str:
    return hotp(secret_b32, int(at_time // period), digits)


def verify(secret_b32: str, code: str, at_time: float | None = None, window: int = 1) -> bool:
    """Verify a code, allowing ±window time steps (clock skew)."""
    code = code.strip().replace(" ", "")
    if len(code) != 6 or not code.isdigit():
        return False
    now = time.time() if at_time is None else at_time
    counter = int(now // 30)
    for delta in range(-window, window + 1):
        if hmac.compare_digest(hotp(secret_b32, counter + delta), code):
            return True
    return False


def otpauth_uri(secret_b32: str, account: str, issuer: str = "Latch") -> str:
    label = quote(f"{issuer}:{account}", safe="")
    return (
        f"otpauth://totp/{label}?secret={secret_b32}"
        f"&issuer={quote(issuer, safe='')}&algorithm=SHA1&digits=6&period=30"
    )


def encryption_key() -> bytes | None:
    raw = os.environ.get("LATCH_TOTP_ENCRYPTION_KEY", "")
    return raw.encode() if raw else None


def encrypt_secret(secret_b32: str) -> str:
    from cryptography.fernet import Fernet

    key = encryption_key()
    if key is None:
        raise RuntimeError("LATCH_TOTP_ENCRYPTION_KEY is not configured")
    return Fernet(key).encrypt(secret_b32.encode()).decode()


def decrypt_secret(encrypted: str) -> str:
    from cryptography.fernet import Fernet

    key = encryption_key()
    if key is None:
        raise RuntimeError("LATCH_TOTP_ENCRYPTION_KEY is not configured")
    return Fernet(key).decrypt(encrypted.encode()).decode()
```

## src/latch/worker.py

```py
"""Asynchronous worker runtime.

Claims activities atomically from PostgreSQL, executes registered handlers
with bounded concurrency, heartbeats leases, and cooperatively aborts tasks
when the lease is lost or cancellation is requested. A reconciler loop
expires stale leases and publishes outbox events.
"""

from __future__ import annotations

import asyncio
import importlib
import os
import signal
import socket
import sys
import uuid
from contextlib import suppress
from typing import Any

from latch import engine
from latch.config import Settings, get_settings
from latch.db import get_session_factory
from latch.domain import PermanentError, TransientError
from latch.handlers import ActivityContext, HandlerRegistry, builtin_handlers
from latch.observability import configure_logging, configure_tracing, get_logger, get_tracer, log_event

logger = get_logger("worker")


class Worker:
    def __init__(
        self,
        registry: HandlerRegistry,
        settings: Settings | None = None,
        worker_id: str | None = None,
    ) -> None:
        self.registry = registry
        self.settings = settings or get_settings()
        self.worker_id = worker_id or f"worker-{uuid.uuid4().hex[:12]}"
        self.tenant_id = uuid.UUID(self.settings.worker_tenant_id) if self.settings.worker_tenant_id else None
        self._stopping = asyncio.Event()
        self._semaphore = asyncio.Semaphore(max(1, self.settings.worker_concurrency))
        self._tasks: set[asyncio.Task] = set()

    # -- DB helpers (sync SQLAlchemy executed in a thread) ------------------
    async def _run_db(self, fn, *args, **kwargs):
        def call():
            session = get_session_factory()()
            try:
                result = fn(session, *args, **kwargs)
                session.commit()
                return result
            except Exception:
                session.rollback()
                raise
            finally:
                session.close()

        return await asyncio.to_thread(call)

    async def register(self) -> None:
        tenant = self.tenant_id

        def _reg(session):
            return engine.register_worker(
                session,
                worker_id=self.worker_id,
                tenant_id=tenant,
                host=socket.gethostname(),
                pid=os.getpid(),
                concurrency=self.settings.worker_concurrency,
                metadata={"handlers": self.registry.types()},
            )

        await self._run_db(_reg)
        log_event(logger, 20, "worker.registered", worker_id=self.worker_id, handlers=self.registry.types())

    async def _heartbeat_worker(self) -> None:
        while not self._stopping.is_set():
            try:
                await self._run_db(engine.worker_heartbeat, self.worker_id)
            except Exception as exc:  # DB briefly unavailable: keep trying
                log_event(logger, 30, "worker.heartbeat_failed", error=str(exc))
            with suppress(TimeoutError):
                await asyncio.wait_for(self._stopping.wait(), timeout=self.settings.heartbeat_seconds)

    async def _reconcile_loop(self) -> None:
        while not self._stopping.is_set():
            try:

                def _rec(session):
                    result = engine.reconcile(session, retention_days=self.settings.retention_days)
                    published = engine.publish_outbox(
                        session,
                        webhook_url=self.settings.webhook_url,
                        webhook_secret=self.settings.webhook_secret,
                        webhook_max_attempts=self.settings.webhook_max_attempts,
                        timeout_seconds=self.settings.webhook_timeout_seconds,
                        smtp_host=self.settings.smtp_host,
                        smtp_port=self.settings.smtp_port,
                        smtp_username=self.settings.smtp_username,
                        smtp_password=self.settings.smtp_password,
                        smtp_from=self.settings.smtp_from,
                        smtp_use_tls=self.settings.smtp_use_tls,
                        webhook_allow_private=(
                            self.settings.webhook_allow_private and self.settings.environment != "production"
                        ),
                        webhook_allow_hosts=self.settings.webhook_allow_hosts,
                    )
                    return {**result, "outbox_published": published}

                counts = await self._run_db(_rec)
                if counts.get("leases_expired") or counts.get("runs_timed_out"):
                    log_event(logger, 20, "worker.reconciled", **counts)
            except Exception as exc:
                log_event(logger, 30, "worker.reconcile_failed", error=str(exc))
            with suppress(TimeoutError):
                await asyncio.wait_for(self._stopping.wait(), timeout=self.settings.reconcile_seconds)

    async def _execute(self, task: engine.ClaimedTask) -> None:
        handler = self.registry.get(task.activity_type)
        ctx = ActivityContext(
            tenant_id=task.tenant_id,
            run_id=task.run_id,
            activity_id=task.activity_id,
            activity_type=task.activity_type,
            attempt=task.attempt,
            fencing_token=task.fencing_token,
            worker_id=self.worker_id,
        )
        lease_lost = asyncio.Event()
        cancel_requested = asyncio.Event()

        async def heartbeat_loop() -> None:
            while True:
                await asyncio.sleep(max(1.0, self.settings.heartbeat_seconds))
                try:
                    status = await self._run_db(
                        engine.heartbeat_activity,
                        task.activity_pk,
                        self.worker_id,
                        task.fencing_token,
                        self.settings.lease_seconds,
                    )
                except Exception:
                    continue
                if status == "lease_lost":
                    lease_lost.set()
                    return
                if status == "cancel_requested":
                    cancel_requested.set()
                    return

        hb = asyncio.create_task(heartbeat_loop())
        try:
            if handler is None:
                await self._fail(
                    task,
                    f"no handler registered for activity type {task.activity_type}",
                    "UNKNOWN_HANDLER",
                    "permanent",
                )
                return
            if task.activity_type == "wait_signal" and "_signal" not in task.input:
                result = await self._run_db(
                    engine.park_activity,
                    task.activity_pk,
                    self.worker_id,
                    task.fencing_token,
                    task.input.get("signal"),
                )
                log_event(
                    logger,
                    20,
                    "activity.parked",
                    activity_id=task.activity_id,
                    run_id=str(task.run_id),
                    result=result,
                )
                return
            try:
                tracer = get_tracer()
                if tracer is not None:
                    with tracer.start_as_current_span("activity.execute") as span:
                        span.set_attribute("latch.activity_id", task.activity_id)
                        span.set_attribute("latch.activity_type", task.activity_type)
                        span.set_attribute("latch.run_id", str(task.run_id))
                        span.set_attribute("latch.attempt", task.attempt)
                        output = await asyncio.wait_for(
                            handler(task.input, ctx), timeout=task.timeout_seconds
                        )
                else:
                    output = await asyncio.wait_for(handler(task.input, ctx), timeout=task.timeout_seconds)
            except asyncio.CancelledError:
                if cancel_requested.is_set():
                    await self._fail(task, "cancelled by request", "CANCELLED", "cancelled")
                elif lease_lost.is_set():
                    pass  # fencing will reject any write; nothing to record
                else:
                    await self._fail(task, "worker shutting down", "CANCELLED", "cancelled")
                return
            except TimeoutError:
                await self._fail(
                    task, f"activity timed out after {task.timeout_seconds}s", "TIMEOUT", "timeout"
                )
                return
            except PermanentError as exc:
                await self._fail(task, str(exc), "PERMANENT_FAILURE", "permanent")
                return
            except TransientError as exc:
                await self._fail(task, str(exc), "TRANSIENT_FAILURE", "transient")
                return
            except Exception as exc:  # unknown handler bugs are treated as transient
                await self._fail(task, f"{type(exc).__name__}: {exc}", "HANDLER_ERROR", "transient")
                return
            if cancel_requested.is_set():
                await self._fail(task, "cancelled by request", "CANCELLED", "cancelled")
                return
            if lease_lost.is_set():
                return
            result = await self._run_db(
                engine.complete_activity,
                task.activity_pk,
                self.worker_id,
                task.fencing_token,
                output if isinstance(output, dict) else {"result": output},
            )
            log_event(
                logger,
                20,
                "activity.completed",
                activity_id=task.activity_id,
                run_id=str(task.run_id),
                attempt=task.attempt,
                result=result,
            )
        finally:
            hb.cancel()
            with suppress(asyncio.CancelledError):
                await hb

    async def _fail(self, task: engine.ClaimedTask, error: str, code: str, classification: str) -> None:
        try:
            result = await self._run_db(
                engine.fail_activity,
                task.activity_pk,
                self.worker_id,
                task.fencing_token,
                error=error,
                error_code=code,
                classification=classification,
            )
        except Exception as exc:
            log_event(logger, 40, "activity.fail_record_failed", error=str(exc))
            return
        log_event(
            logger,
            30,
            "activity.failed",
            activity_id=task.activity_id,
            run_id=str(task.run_id),
            attempt=task.attempt,
            error_code=code,
            result=result,
        )

    async def claim_one(self) -> engine.ClaimedTask | None:
        return await self._run_db(
            engine.claim_activity,
            worker_id=self.worker_id,
            tenant_id=self.tenant_id,
            lease_seconds=self.settings.lease_seconds,
            per_tenant_concurrency=self.settings.per_tenant_concurrency,
        )

    async def run_forever(self) -> None:
        await self.register()
        background = [
            asyncio.create_task(self._heartbeat_worker()),
            asyncio.create_task(self._reconcile_loop()),
        ]
        log_event(logger, 20, "worker.started", worker_id=self.worker_id)
        try:
            while not self._stopping.is_set():
                if self._semaphore.locked():
                    await asyncio.sleep(self.settings.claim_poll_seconds)
                    continue
                try:
                    claimed = await self.claim_one()
                except Exception as exc:
                    log_event(logger, 30, "worker.claim_failed", error=str(exc))
                    await asyncio.sleep(max(1.0, self.settings.claim_poll_seconds))
                    continue
                if claimed is None:
                    await asyncio.sleep(self.settings.claim_poll_seconds)
                    continue
                await self._semaphore.acquire()

                async def _run_and_release(t=claimed):
                    try:
                        await self._execute(t)
                    finally:
                        self._semaphore.release()

                task = asyncio.create_task(_run_and_release())
                self._tasks.add(task)
                task.add_done_callback(self._tasks.discard)
        finally:
            self._stopping.set()
            for bg in background:
                bg.cancel()
            # Graceful drain: give in-flight handlers a bounded grace period.
            if self._tasks:
                try:
                    await asyncio.wait_for(
                        asyncio.gather(*list(self._tasks), return_exceptions=True), timeout=10
                    )
                except TimeoutError:
                    for t in list(self._tasks):
                        t.cancel()
                    await asyncio.gather(*list(self._tasks), return_exceptions=True)
            with suppress(Exception):
                await self._run_db(engine.worker_offline, self.worker_id)
            log_event(logger, 20, "worker.stopped", worker_id=self.worker_id)

    def stop(self) -> None:
        self._stopping.set()


def load_extra_handlers(spec: str, registry: HandlerRegistry) -> None:
    """Load handlers from ``module:dict_name`` functions (env LATCH_HANDLERS
    as ``module:attr`` where attr maps activity type -> callable)."""
    module_name, attr = spec.split(":", 1)
    module = importlib.import_module(module_name)
    mapping: dict[str, Any] = getattr(module, attr)
    for activity_type, fn in mapping.items():
        registry.register(activity_type, fn)


def build_default_worker(settings: Settings | None = None) -> Worker:
    registry = builtin_handlers()
    extra = os.environ.get("LATCH_HANDLERS")
    if extra:
        for part in extra.split(","):
            part = part.strip()
            if part:
                load_extra_handlers(part, registry)
    return Worker(registry, settings=settings)


async def _amain() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    configure_tracing("latch-worker")
    worker = build_default_worker(settings)
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        # Windows event loop lacks add_signal_handler (KeyboardInterrupt is used there).
        with suppress(NotImplementedError):
            loop.add_signal_handler(sig, worker.stop)
    if os.name == "nt":
        # On Windows, Ctrl+C raises KeyboardInterrupt; handled in main().
        pass
    await worker.run_forever()


def main() -> None:
    try:
        asyncio.run(_amain())
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
```

## src/latch_sdk/__init__.py

```py
"""Python SDK for Latch."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from latch_sdk.client import LatchClient, LatchError


def _detect_version() -> str:
    try:
        return version("latch")
    except PackageNotFoundError:  # pragma: no cover
        return "0.0.0-dev"


__version__ = _detect_version()
__all__ = ["LatchClient", "LatchError", "__version__"]
```

## src/latch_sdk/client.py

```py
"""Synchronous typed client for the Latch API.

Example:
    client = LatchClient("http://localhost:8000", api_key="latch_...")
    run = client.start_run("my-workflow", input={}, idempotency_key="order-123")
    print(client.get_run(run["id"])["status"])
"""

from __future__ import annotations

from typing import Any

import httpx


class LatchError(Exception):
    def __init__(self, status: int, code: str, message: str, details: Any = None):
        super().__init__(f"{status} {code}: {message}")
        self.status = status
        self.code = code
        self.message = message
        self.details = details


class LatchClient:
    def __init__(
        self,
        base_url: str = "http://localhost:8000",
        *,
        api_key: str | None = None,
        token: str | None = None,
        timeout: float = 30.0,
        max_retries: int = 2,
        retry_backoff_seconds: float = 0.2,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self._max_retries = max(0, max_retries)
        self._retry_backoff = retry_backoff_seconds
        secret = api_key or token
        headers = {"Authorization": f"Bearer {secret}"} if secret else {}
        self._http = httpx.Client(
            base_url=self.base_url, headers=headers, timeout=timeout, transport=transport
        )

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> LatchClient:
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    # -- plumbing ---------------------------------------------------------
    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        # Retry transient failures (network errors, 5xx) with backoff.
        # 4xx responses are never retried (client errors are deterministic).
        import time

        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                resp = self._http.request(method, path, **kwargs)
            except httpx.HTTPError as exc:
                last_exc = exc
                if attempt >= self._max_retries:
                    raise
                time.sleep(self._retry_backoff * (2**attempt))
                continue
            if resp.status_code >= 500 and attempt < self._max_retries:
                time.sleep(self._retry_backoff * (2**attempt))
                continue
            break
        else:  # pragma: no cover - loop always breaks or raises
            raise last_exc  # type: ignore[misc]
        assert resp is not None
        if resp.status_code == 204:
            return None
        try:
            data = resp.json()
        except ValueError:
            data = {"detail": resp.text}
        if resp.status_code >= 400:
            err = data.get("error", {}) if isinstance(data, dict) else {}
            raise LatchError(
                resp.status_code,
                err.get("code", "HTTP_ERROR"),
                err.get("message", data.get("detail", "request failed")),
                err.get("details"),
            )
        return data

    def _paged(self, path: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        offset = 0
        limit = 200
        while True:
            p = {**(params or {}), "limit": limit, "offset": offset}
            page = self._request("GET", path, params=p)
            out.extend(page["items"])
            if len(out) >= page["total"] or len(page["items"]) < limit:
                return out
            offset += limit

    # -- health / auth ------------------------------------------------------
    def health(self) -> dict[str, Any]:
        return self._request("GET", "/health/live")

    def ready(self) -> dict[str, Any]:
        return self._request("GET", "/health/ready")

    def bootstrap(
        self, tenant_name: str, tenant_slug: str, admin_email: str, password: str
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/auth/bootstrap",
            json={
                "tenant_name": tenant_name,
                "tenant_slug": tenant_slug,
                "admin_email": admin_email,
                "password": password,
            },
        )

    def login(self, tenant_slug: str, email: str, password: str) -> dict[str, Any]:
        """Machine-client login via POST /auth/token (returns a bearer token
        for API calls). Browsers use /auth/login and get a cookie instead —
        the two flows are deliberately separate contracts. Raises
        LatchError(MFA_REQUIRED) when the account has TOTP enabled; complete
        with mfa_verify(ticket, code)."""
        resp = self._request(
            "POST",
            "/api/v1/auth/token",
            json={"tenant_slug": tenant_slug, "email": email, "password": password},
        )
        if isinstance(resp, dict) and resp.get("mfa_required"):
            raise LatchError(
                401,
                "MFA_REQUIRED",
                "MFA verification required",
                {"mfa_ticket": resp.get("mfa_ticket")},
            )
        return resp

    def mfa_setup(self) -> dict[str, Any]:
        return self._request("POST", "/api/v1/auth/mfa/setup")

    def mfa_confirm(self, code: str) -> dict[str, Any]:
        return self._request("POST", "/api/v1/auth/mfa/confirm", json={"code": code})

    def mfa_verify(self, ticket: str, code: str) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/auth/mfa/verify",
            json={"ticket": ticket, "code": code},
            headers={"X-Latch-Client": "machine"},
        )

    def mfa_disable(self, password: str) -> dict[str, Any]:
        return self._request("POST", "/api/v1/auth/mfa/disable", json={"password": password})

    def request_password_reset(self, tenant_slug: str, email: str) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/auth/password-reset/request",
            json={"tenant_slug": tenant_slug, "email": email},
        )

    def confirm_password_reset(self, token: str, new_password: str) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/auth/password-reset/confirm",
            json={"token": token, "new_password": new_password},
        )

    def logout(self) -> None:
        self._request("POST", "/api/v1/auth/logout")

    def change_password(self, current_password: str, new_password: str) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/auth/change-password",
            json={"current_password": current_password, "new_password": new_password},
        )

    def me(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/me")

    def set_token(self, token: str) -> None:
        self._http.headers["Authorization"] = f"Bearer {token}"

    # -- users / keys ---------------------------------------------------------
    def create_user(self, email: str, password: str, role: str = "viewer") -> dict[str, Any]:
        return self._request(
            "POST", "/api/v1/users", json={"email": email, "password": password, "role": role}
        )

    def list_users(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/users")

    def create_api_key(
        self, name: str, role: str = "operator", expires_days: int | None = None
    ) -> dict[str, Any]:
        body: dict[str, Any] = {"name": name, "role": role}
        if expires_days:
            body["expires_days"] = expires_days
        return self._request("POST", "/api/v1/api-keys", json=body)

    def list_api_keys(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/api-keys")

    def revoke_api_key(self, key_id: str) -> None:
        self._request("DELETE", f"/api/v1/api-keys/{key_id}")

    # -- definitions ----------------------------------------------------------
    def create_definition(
        self,
        workflow_id: str,
        name: str,
        activities: list[dict[str, Any]],
        description: str | None = None,
        timeout_seconds: int | None = None,
    ) -> dict[str, Any]:
        body: dict[str, Any] = {"workflow_id": workflow_id, "name": name, "activities": activities}
        if description:
            body["description"] = description
        if timeout_seconds:
            body["timeout_seconds"] = timeout_seconds
        return self._request("POST", "/api/v1/workflow-definitions", json=body)

    def list_definitions(self, workflow_id: str | None = None) -> list[dict[str, Any]]:
        params = {"workflow_id": workflow_id} if workflow_id else {}
        return self._paged("/api/v1/workflow-definitions", params)

    def get_definition(self, definition_id: str) -> dict[str, Any]:
        return self._request("GET", f"/api/v1/workflow-definitions/{definition_id}")

    def list_versions(self, workflow_id: str) -> list[dict[str, Any]]:
        return self._paged(f"/api/v1/workflows/{workflow_id}/versions")

    def get_workflow(self, workflow_id: str) -> dict[str, Any]:
        return self._request("GET", f"/api/v1/workflows/{workflow_id}")

    # -- runs -------------------------------------------------------------------
    def start_run(
        self,
        workflow_id: str,
        input: dict[str, Any] | None = None,
        version: int | None = None,
        idempotency_key: str | None = None,
    ) -> dict[str, Any]:
        body: dict[str, Any] = {"workflow_id": workflow_id, "input": input or {}}
        if version is not None:
            body["version"] = version
        if idempotency_key:
            body["idempotency_key"] = idempotency_key
        return self._request("POST", "/api/v1/runs", json=body)

    def get_run(self, run_id: str) -> dict[str, Any]:
        return self._request("GET", f"/api/v1/runs/{run_id}")

    def list_runs(self, status: str | None = None, workflow_id: str | None = None) -> list[dict[str, Any]]:
        params: dict[str, Any] = {}
        if status:
            params["status"] = status
        if workflow_id:
            params["workflow_id"] = workflow_id
        return self._paged("/api/v1/runs", params)

    def cancel_run(self, run_id: str) -> dict[str, Any]:
        return self._request("POST", f"/api/v1/runs/{run_id}/cancel")

    def retry_run(self, run_id: str) -> dict[str, Any]:
        return self._request("POST", f"/api/v1/runs/{run_id}/retry")

    def run_events(self, run_id: str) -> list[dict[str, Any]]:
        return self._paged(f"/api/v1/runs/{run_id}/events")

    def signal_run(
        self, run_id: str, payload: dict[str, Any] | None = None, signal: str | None = None
    ) -> dict[str, Any]:
        body: dict[str, Any] = {"payload": payload or {}}
        if signal:
            body["signal"] = signal
        return self._request("POST", f"/api/v1/runs/{run_id}/signal", json=body)

    # -- schedules ------------------------------------------------------------------
    def create_schedule(
        self,
        workflow_id: str,
        cron: str,
        input: dict[str, Any] | None = None,
        version: int | None = None,
    ) -> dict[str, Any]:
        body: dict[str, Any] = {"workflow_id": workflow_id, "cron": cron, "input": input or {}}
        if version is not None:
            body["version"] = version
        return self._request("POST", "/api/v1/schedules", json=body)

    def list_schedules(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/schedules")

    def set_schedule_enabled(self, schedule_id: str, enabled: bool) -> dict[str, Any]:
        return self._request("PATCH", f"/api/v1/schedules/{schedule_id}", json={"enabled": enabled})

    def delete_schedule(self, schedule_id: str) -> None:
        self._request("DELETE", f"/api/v1/schedules/{schedule_id}")

    def rollback_workflow(self, workflow_id: str, version: int) -> dict[str, Any]:
        return self._request("POST", f"/api/v1/workflows/{workflow_id}/rollback", json={"version": version})

    def set_quotas(
        self, max_runs_per_day: int | None = None, max_active_runs: int | None = None
    ) -> dict[str, Any]:
        body: dict[str, Any] = {}
        if max_runs_per_day is not None:
            body["max_runs_per_day"] = max_runs_per_day
        if max_active_runs is not None:
            body["max_active_runs"] = max_active_runs
        return self._request("PATCH", "/api/v1/tenants/me/quotas", json=body)

    def run_retention(self, days: int) -> dict[str, Any]:
        return self._request("POST", "/api/v1/admin/retention/run", json={"days": days})

    def wait_for_run(
        self, run_id: str, timeout_seconds: float = 300.0, poll_seconds: float = 0.5
    ) -> dict[str, Any]:
        import time

        deadline = time.monotonic() + timeout_seconds
        terminal = {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}
        while True:
            run = self.get_run(run_id)
            if run["status"] in terminal:
                return run
            if time.monotonic() > deadline:
                raise TimeoutError(
                    f"run {run_id} did not finish within {timeout_seconds}s (status={run['status']})"
                )
            time.sleep(poll_seconds)

    # -- operations -------------------------------------------------------------
    def list_workers(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/workers")

    def queue_health(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/queue/health")

    def dead_letter(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/queue/dead-letter")

    def usage(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/tenants/me/usage")

    def outbox(self, status: str | None = None) -> list[dict[str, Any]]:
        params = {"status": status} if status else {}
        return self._paged("/api/v1/outbox", params)

    # -- platform admin ---------------------------------------------------------
    def list_platform_tenants(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/platform/tenants")

    def create_platform_tenant(
        self, name: str, slug: str, admin_email: str, admin_password: str
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/platform/tenants",
            json={
                "name": name,
                "slug": slug,
                "admin_email": admin_email,
                "admin_password": admin_password,
            },
        )

    def set_tenant_suspended(self, tenant_id: str, suspended: bool) -> dict[str, Any]:
        return self._request("PATCH", f"/api/v1/platform/tenants/{tenant_id}", json={"suspended": suspended})

    def pending_signals(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/signals/pending")

    def deliver_signal(self, activity_pk: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        return self._request(
            "POST",
            f"/api/v1/signals/activities/{activity_pk}/deliver",
            json={"payload": payload or {}},
        )

    def list_notifications(self) -> list[dict[str, Any]]:
        return self._paged("/api/v1/notifications")

    def create_notification(
        self, name: str, kind: str, target: str, events: list[str] | None = None, secret: str | None = None
    ) -> dict[str, Any]:
        body: dict[str, Any] = {"name": name, "kind": kind, "target": target, "events": events or []}
        if secret:
            body["secret"] = secret
        return self._request("POST", "/api/v1/notifications", json=body)

    def delete_notification(self, channel_id: str) -> None:
        self._request("DELETE", f"/api/v1/notifications/{channel_id}")

    def settings(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/settings")

    def metrics(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/metrics")
```

## TESTING.md

````markdown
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
````

## tests/__init__.py

```py

```

## tests/conftest.py

```py
"""Test fixtures. Integration tests use a real PostgreSQL database.

TEST_DATABASE_URL selects the database (default latch_test on 127.0.0.1:5433).
The public schema is dropped/recreated and Alembic migrations run from
scratch once per session; tables are truncated between tests.
"""

from __future__ import annotations

import os
import uuid
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta

import pytest

TEST_URL = os.environ.get("TEST_DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch_test")
os.environ["DATABASE_URL"] = TEST_URL
os.environ.setdefault("LATCH_RATE_LIMIT_PER_MINUTE", "100000")

from sqlalchemy import text  # noqa: E402

from latch.db import get_session_factory  # noqa: E402
from latch.security import hash_password, hash_secret, new_session_token  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def migrated_db() -> Iterator[None]:
    from alembic import command
    from alembic.config import Config

    session = get_session_factory()()
    try:
        session.execute(text("DROP SCHEMA public CASCADE"))
        session.execute(text("CREATE SCHEMA public"))
        session.commit()
    finally:
        session.close()
    cfg = Config("alembic.ini")
    command.upgrade(cfg, "head")
    yield


@pytest.fixture(autouse=True)
def clean_db() -> Iterator[None]:
    session = get_session_factory()()
    try:
        session.execute(
            text(
                "TRUNCATE tenants, users, sessions, api_keys, workflow_definitions, "
                "workflow_runs, activity_runs, execution_events, outbox_events, workers, "
                "schedules, rate_limit_buckets "
                "RESTART IDENTITY CASCADE"
            )
        )
        session.commit()
    finally:
        session.close()
    yield


@pytest.fixture()
def db_session():
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def make_tenant(slug: str, email: str, role: str = "admin", password: str = "correct-horse-1"):
    """Insert tenant+user+session directly; returns (tenant_id, user_id, token)."""
    from latch.models import Session as DbSession
    from latch.models import Tenant, User

    token = new_session_token()
    session = get_session_factory()()
    try:
        tenant = Tenant(name=f"Tenant {slug}", slug=slug)
        session.add(tenant)
        session.flush()
        user = User(tenant_id=tenant.id, email=email, password_hash=hash_password(password), role=role)
        session.add(user)
        session.flush()
        session.add(
            DbSession(
                tenant_id=tenant.id,
                user_id=user.id,
                token_hash=hash_secret(token),
                expires_at=datetime.now(UTC) + timedelta(days=1),
            )
        )
        session.commit()
        return tenant.id, user.id, token
    finally:
        session.close()


@pytest.fixture()
def tenant_a():
    return make_tenant("acme", "admin@acme.test", "admin")


@pytest.fixture()
def tenant_b():
    return make_tenant("globex", "admin@globex.test", "admin")


@pytest.fixture()
def client():
    from fastapi.testclient import TestClient

    from latch.api import create_app

    with TestClient(create_app()) as c:
        yield c


def auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def make_worker(registry=None, tenant_id: uuid.UUID | None = None, **overrides):
    from latch.config import Settings
    from latch.handlers import builtin_handlers
    from latch.worker import Worker

    settings = Settings(
        worker_tenant_id=str(tenant_id) if tenant_id else None,
        lease_seconds=overrides.pop("lease_seconds", 30),
        heartbeat_seconds=overrides.pop("heartbeat_seconds", 5.0),
        claim_poll_seconds=0.05,
        **overrides,
    )
    return Worker(registry or builtin_handlers(), settings=settings)


async def drain_worker(worker, max_rounds: int = 200) -> int:
    """Execute claimed tasks in-process until the queue is idle."""
    executed = 0
    for _ in range(max_rounds):
        task = await worker.claim_one()
        if task is None:
            return executed
        await worker._execute(task)
        executed += 1
    return executed
```

## tests/integration/__init__.py

```py

```

## tests/integration/test_api.py

```py
"""API tests: auth, roles, tenant isolation, run lifecycle over HTTP."""

from __future__ import annotations

import pytest

from tests.conftest import auth, drain_worker, make_tenant, make_worker


async def _run_to_completion(client, token, workflow_id="wf"):
    resp = client.post("/api/v1/runs", headers=auth(token), json={"workflow_id": workflow_id})
    assert resp.status_code == 201, resp.text
    run = resp.json()
    await drain_worker(make_worker())
    return run


def test_health_endpoints(client):
    live = client.get("/health/live").json()
    assert live["status"] == "ok" and live["version"]  # versioned liveness payload
    ready = client.get("/health/ready")
    assert ready.status_code == 200 and ready.json()["database"] == "ok"


def test_bootstrap_only_once_and_login(client):
    resp = client.post(
        "/api/v1/auth/bootstrap",
        json={
            "tenant_name": "Acme",
            "tenant_slug": "acme",
            "admin_email": "admin@acme.test",
            "password": "correct-horse-1",
        },
    )
    assert resp.status_code == 201, resp.text
    # Browser bootstrap must NOT return a bearer token (cookie-only session).
    assert "access_token" not in resp.json()
    token_resp = client.post(
        "/api/v1/auth/token",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert token_resp.status_code == 200, token_resp.text
    token = token_resp.json()["access_token"]
    again = client.post(
        "/api/v1/auth/bootstrap",
        json={
            "tenant_name": "Other",
            "tenant_slug": "other",
            "admin_email": "a@other.test",
            "password": "correct-horse-1",
        },
    )
    assert again.status_code == 409
    assert again.json()["error"]["code"] == "BOOTSTRAP_CLOSED"

    bad = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "wrong-password"},
    )
    assert bad.status_code == 401

    ok = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert ok.status_code == 200
    me = client.get("/api/v1/me", headers=auth(token))
    assert me.status_code == 200 and me.json()["user"]["role"] == "admin"


def test_unauthenticated_rejected(client, tenant_a):
    resp = client.get("/api/v1/runs")
    assert resp.status_code == 401
    assert resp.json()["error"]["code"] == "UNAUTHENTICATED"


@pytest.mark.asyncio
async def test_definition_run_lifecycle_and_idempotency(client, tenant_a):
    _, _, token = tenant_a
    created = client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token),
        json={
            "workflow_id": "wf",
            "name": "WF",
            "activities": [{"id": "a", "type": "upper", "input": {"text": "hi"}}],
        },
    )
    assert created.status_code == 201, created.text
    assert created.json()["version"] == 1

    run = await _run_to_completion(client, token)
    detail = client.get(f"/api/v1/runs/{run['id']}", headers=auth(token)).json()
    assert detail["status"] == "COMPLETED"
    assert detail["output"]["a"] == {"text": "HI"}

    events = client.get(f"/api/v1/runs/{run['id']}/events", headers=auth(token)).json()
    assert events["total"] >= 3

    # Idempotent duplicate returns the same run with 200.
    first = client.post(
        "/api/v1/runs", headers=auth(token), json={"workflow_id": "wf", "idempotency_key": "dup-1"}
    )
    second = client.post(
        "/api/v1/runs", headers=auth(token), json={"workflow_id": "wf", "idempotency_key": "dup-1"}
    )
    assert first.status_code == 201 and second.status_code == 200
    assert first.json()["id"] == second.json()["id"]


@pytest.mark.asyncio
async def test_cancel_via_api(client, tenant_a):
    _, _, token = tenant_a
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token),
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )
    run = client.post("/api/v1/runs", headers=auth(token), json={"workflow_id": "wf"}).json()
    cancelled = client.post(f"/api/v1/runs/{run['id']}/cancel", headers=auth(token))
    assert cancelled.status_code == 200
    assert cancelled.json()["status"] == "CANCELLED"


def test_role_enforcement(client, tenant_a):
    _, _, admin_token = tenant_a
    _, _, viewer_token = make_tenant("view-co", "viewer@view.test", "viewer")
    headers_v = auth(viewer_token)
    resp = client.post(
        "/api/v1/workflow-definitions",
        headers=headers_v,
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )
    assert resp.status_code == 403

    # Operator cannot manage API keys; admin can, and the key works.
    _, _, operator_token = make_tenant("op-co", "op@op.test", "operator")
    resp = client.post("/api/v1/api-keys", headers=auth(operator_token), json={"name": "k"})
    assert resp.status_code == 403
    created = client.post("/api/v1/api-keys", headers=auth(admin_token), json={"name": "svc"})
    assert created.status_code == 201, created.text
    api_key = created.json()["api_key"]
    assert api_key.startswith("latch_")
    assert client.get("/api/v1/me", headers=auth(api_key)).status_code == 200
    # Revoked key stops working.
    key_id = created.json()["id"]
    assert client.delete(f"/api/v1/api-keys/{key_id}", headers=auth(admin_token)).status_code == 204
    assert client.get("/api/v1/me", headers=auth(api_key)).status_code == 401


@pytest.mark.asyncio
async def test_tenant_isolation_adversarial(client, tenant_a, tenant_b):
    _, _, token_a = tenant_a
    _, _, token_b = tenant_b
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token_a),
        json={"workflow_id": "secret-wf", "name": "Secret", "activities": [{"id": "a", "type": "echo"}]},
    )
    run = await _run_to_completion(client, token_a, workflow_id="secret-wf")

    # Tenant B cannot fetch A's run, definition, events, or start A's workflow.
    assert client.get(f"/api/v1/runs/{run['id']}", headers=auth(token_b)).status_code == 404
    assert client.get(f"/api/v1/runs/{run['id']}/events", headers=auth(token_b)).status_code == 404
    assert (
        client.get(f"/api/v1/workflow-definitions/{run['definition_id']}", headers=auth(token_b)).status_code
        == 404
    )
    assert client.post(f"/api/v1/runs/{run['id']}/cancel", headers=auth(token_b)).status_code == 404
    assert (
        client.post("/api/v1/runs", headers=auth(token_b), json={"workflow_id": "secret-wf"}).status_code
        == 404
    )
    runs_b = client.get("/api/v1/runs", headers=auth(token_b)).json()
    assert runs_b["total"] == 0
    defs_b = client.get("/api/v1/workflow-definitions", headers=auth(token_b)).json()
    assert defs_b["total"] == 0
    usage_b = client.get("/api/v1/tenants/me/usage", headers=auth(token_b)).json()
    assert usage_b["definitions"] == 0


def test_validation_errors_have_envelope(client, tenant_a):
    _, _, token = tenant_a
    resp = client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token),
        json={
            "workflow_id": "wf",
            "name": "WF",
            "activities": [
                {"id": "a", "type": "echo", "depends_on": ["b"]},
                {"id": "b", "type": "echo", "depends_on": ["a"]},
            ],
        },
    )
    assert resp.status_code == 422
    body = resp.json()
    assert body["error"]["code"] == "VALIDATION_ERROR"
    assert "correlation_id" in body["error"]


def test_pagination_shape(client, tenant_a):
    _, _, token = tenant_a
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token),
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )
    for _ in range(3):
        client.post("/api/v1/runs", headers=auth(token), json={"workflow_id": "wf"})
    page = client.get("/api/v1/runs?limit=2&offset=0", headers=auth(token)).json()
    assert page["total"] == 3 and len(page["items"]) == 2 and page["limit"] == 2


def test_change_password_flow(client, tenant_a):
    _, _, token = tenant_a
    wrong = client.post(
        "/api/v1/auth/change-password",
        headers=auth(token),
        json={"current_password": "not-the-password", "new_password": "brand-new-password-2"},
    )
    assert wrong.status_code == 401

    ok = client.post(
        "/api/v1/auth/change-password",
        headers=auth(token),
        json={"current_password": "correct-horse-1", "new_password": "brand-new-password-2"},
    )
    assert ok.status_code == 200 and ok.json() == {"ok": True}

    # Current session stays valid; old password no longer logs in; new one does.
    assert client.get("/api/v1/me", headers=auth(token)).status_code == 200
    old_login = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert old_login.status_code == 401
    new_login = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "brand-new-password-2"},
    )
    assert new_login.status_code == 200


def test_schedules_crud_tenant_isolation_and_validation(client, tenant_a, tenant_b):
    _, _, token_a = tenant_a
    _, _, token_b = tenant_b
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token_a),
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )

    bad = client.post(
        "/api/v1/schedules", headers=auth(token_a), json={"workflow_id": "wf", "cron": "not a cron"}
    )
    assert bad.status_code == 422

    created = client.post(
        "/api/v1/schedules",
        headers=auth(token_a),
        json={"workflow_id": "wf", "cron": "0 9 * * 1", "input": {"x": 1}},
    )
    assert created.status_code == 201, created.text
    schedule = created.json()
    assert schedule["enabled"] is True and schedule["next_run_at"]

    # Tenant B cannot list, patch or delete A's schedule.
    assert client.get("/api/v1/schedules", headers=auth(token_b)).json()["total"] == 0
    assert (
        client.patch(
            f"/api/v1/schedules/{schedule['id']}", headers=auth(token_b), json={"enabled": False}
        ).status_code
        == 404
    )
    assert client.delete(f"/api/v1/schedules/{schedule['id']}", headers=auth(token_b)).status_code == 404

    paused = client.patch(
        f"/api/v1/schedules/{schedule['id']}", headers=auth(token_a), json={"enabled": False}
    )
    assert paused.status_code == 200 and paused.json()["enabled"] is False
    assert client.delete(f"/api/v1/schedules/{schedule['id']}", headers=auth(token_a)).status_code == 204
    assert client.get("/api/v1/schedules", headers=auth(token_a)).json()["total"] == 0


@pytest.mark.asyncio
async def test_signal_api_and_prometheus_metrics(client, tenant_a):
    _, _, token = tenant_a
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token),
        json={
            "workflow_id": "gate",
            "name": "Gate",
            "activities": [
                {"id": "approve", "type": "wait_signal", "input": {"signal": "approval"}},
                {"id": "after", "type": "echo", "depends_on": ["approve"]},
            ],
        },
    )
    run = client.post("/api/v1/runs", headers=auth(token), json={"workflow_id": "gate"}).json()
    await drain_worker(make_worker())
    detail = client.get(f"/api/v1/runs/{run['id']}", headers=auth(token)).json()
    assert detail["status"] == "WAITING"
    approve = next(a for a in detail["activities"] if a["activity_id"] == "approve")
    assert approve["status"] == "WAITING_SIGNAL"

    wrong = client.post(
        f"/api/v1/runs/{run['id']}/signal", headers=auth(token), json={"signal": "nope", "payload": {}}
    )
    assert wrong.status_code == 409

    sent = client.post(
        f"/api/v1/runs/{run['id']}/signal",
        headers=auth(token),
        json={"signal": "approval", "payload": {"by": "api-test"}},
    )
    assert sent.status_code == 200, sent.text
    await drain_worker(make_worker())
    done = client.get(f"/api/v1/runs/{run['id']}", headers=auth(token)).json()
    assert done["status"] == "COMPLETED"

    assert client.get("/metrics").status_code == 401  # diagnostics require auth
    metrics = client.get("/metrics", headers=auth(token))
    assert metrics.status_code == 200
    assert "latch_activities" in metrics.text
    assert 'latch_activities{status="COMPLETED"}' in metrics.text


def test_quotas_enforced_and_admin_only(client, tenant_a):
    _, _, token = tenant_a
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token),
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )

    patched = client.patch(
        "/api/v1/tenants/me/quotas", headers=auth(token), json={"max_active_runs": 1, "max_runs_per_day": 0}
    )
    assert patched.status_code == 200, patched.text
    assert patched.json()["max_active_runs"] == 1

    first = client.post(
        "/api/v1/runs", headers=auth(token), json={"workflow_id": "wf", "idempotency_key": "q-ok"}
    )
    assert first.status_code == 201, first.text
    blocked = client.post("/api/v1/runs", headers=auth(token), json={"workflow_id": "wf"})
    assert blocked.status_code == 429
    assert blocked.json()["error"]["code"] == "QUOTA_EXCEEDED"

    # Idempotent replay of the existing run is exempt from the quota.
    replay = client.post(
        "/api/v1/runs", headers=auth(token), json={"workflow_id": "wf", "idempotency_key": "q-ok"}
    )
    assert replay.status_code == 200
    assert replay.json()["id"] == first.json()["id"]

    usage = client.get("/api/v1/tenants/me/usage", headers=auth(token)).json()
    assert usage["quotas"]["max_active_runs"] == 1
    assert usage["quotas"]["active_runs"] >= 1

    # Viewer cannot change quotas.
    from tests.conftest import make_tenant

    _, _, viewer_token = make_tenant("quota-viewer", "v@quota.test", "viewer")
    denied = client.patch(
        "/api/v1/tenants/me/quotas", headers=auth(viewer_token), json={"max_active_runs": 5}
    )
    assert denied.status_code == 403


def test_rollback_publishes_new_version(client, tenant_a, tenant_b):
    _, _, token_a = tenant_a
    _, _, token_b = tenant_b
    v1 = client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token_a),
        json={
            "workflow_id": "wf",
            "name": "WF",
            "activities": [{"id": "a", "type": "echo", "input": {"v": 1}}],
        },
    ).json()
    v2 = client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token_a),
        json={
            "workflow_id": "wf",
            "name": "WF",
            "activities": [{"id": "a", "type": "echo", "input": {"v": 2}}],
        },
    ).json()
    assert (v1["version"], v2["version"]) == (1, 2)

    rolled = client.post("/api/v1/workflows/wf/rollback", headers=auth(token_a), json={"version": 1})
    assert rolled.status_code == 201, rolled.text
    assert rolled.json()["version"] == 3
    assert rolled.json()["definition"]["activities"][0]["input"] == {"v": 1}

    # Cross-tenant rollback is a 404.
    assert (
        client.post("/api/v1/workflows/wf/rollback", headers=auth(token_b), json={"version": 1}).status_code
        == 404
    )
    # Unknown version is a 404.
    assert (
        client.post("/api/v1/workflows/wf/rollback", headers=auth(token_a), json={"version": 99}).status_code
        == 404
    )


def test_database_rate_limiting(client):
    from fastapi.testclient import TestClient

    from latch.api import create_app
    from latch.config import Settings

    app = create_app(Settings(rate_limit_per_minute=3, rate_limit_backend="database"))
    with TestClient(app) as limited_client:
        # /health/live is limiter-exempt by design; probe a normal route.
        assert limited_client.get("/health/live").status_code == 200
        statuses = [limited_client.get("/api/v1/runs").status_code for _ in range(4)]
    assert statuses[:3] == [401, 401, 401]
    assert statuses[3] == 429
```

## tests/integration/test_browser_auth.py

```py
"""Browser cookie auth + CSRF, and hardened OIDC (PKCE/nonce/JWT) tests."""

from __future__ import annotations

import base64
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from tests.conftest import auth


def _login(client):
    return client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )


def test_cookie_session_and_csrf(client, tenant_a):
    login = _login(client)
    assert login.status_code == 200, login.text
    assert "access_token" not in login.json()  # browsers never receive bearer tokens
    set_cookies = login.headers.get_list("set-cookie")
    session_cookie = next((c for c in set_cookies if c.startswith("latch_session=")), "")
    csrf_cookie = next((c for c in set_cookies if c.startswith("latch_csrf=")), "")
    assert "HttpOnly" in session_cookie
    assert "latch_csrf=" in csrf_cookie

    # Cookie-only auth works for reads.
    me = client.get("/api/v1/me")
    assert me.status_code == 200 and me.json()["user"]["email"] == "admin@acme.test"

    # Create a definition while still Bearer-authenticated (API clients).
    _, _, bearer = tenant_a
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(bearer),
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )

    # Cookie-authenticated mutation WITHOUT CSRF header is refused.
    blocked = client.post("/api/v1/runs", json={"workflow_id": "wf"})
    assert blocked.status_code == 403
    assert blocked.json()["error"]["code"] == "CSRF_FAILED"

    # With the double-submit header it succeeds.
    csrf = client.cookies.get("latch_csrf")
    assert csrf
    ok = client.post("/api/v1/runs", json={"workflow_id": "wf"}, headers={"X-CSRF-Token": csrf})
    assert ok.status_code == 201, ok.text


def test_cors_preflight_allows_csrf_header(client, tenant_a):
    """Regression: X-CSRF-Token must be in CORS allow-headers or every
    browser POST after login fails preflight (400) in real browsers."""
    resp = client.options(
        "/api/v1/workflow-definitions",
        headers={
            "Origin": "http://localhost:5173",  # default allowed origin in test settings
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type,x-csrf-token",
        },
    )
    assert resp.status_code == 200
    assert resp.headers.get("access-control-allow-origin") == "http://localhost:5173"


def test_bearer_auth_needs_no_csrf(client, tenant_a):
    _, _, bearer = tenant_a
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(bearer),
        json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
    )
    run = client.post("/api/v1/runs", headers=auth(bearer), json={"workflow_id": "wf"})
    assert run.status_code == 201


def test_logout_revokes_cookie_session(client, tenant_a):
    _login(client)
    csrf = client.cookies.get("latch_csrf")
    out = client.post("/api/v1/auth/logout", headers={"X-CSRF-Token": csrf})
    assert out.status_code == 204
    cleared = out.headers.get_list("set-cookie")
    assert any(c.startswith("latch_session=") and "Max-Age=0" in c for c in cleared)
    assert client.get("/api/v1/me").status_code == 401


def test_oidc_configured_off_by_default(client):
    assert client.get("/api/v1/auth/oidc/configured").json() == {"enabled": False}


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


class _StubIdp:
    """Minimal OIDC provider issuing RS256 ID tokens signed with a test key."""

    def __init__(self, *, email="oidc@acme.test", email_verified=True, tamper=False):
        from cryptography.hazmat.primitives.asymmetric import rsa

        self.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.other_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.email = email
        self.email_verified = email_verified
        self.tamper = tamper
        self.expected_nonce = None
        self.seen = {}
        stub = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _send(self, code, payload):
                body = json.dumps(payload).encode()
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def _base(self):
                return f"http://127.0.0.1:{self.server.server_address[1]}"

            def do_GET(self):
                if self.path.endswith("/.well-known/openid-configuration"):
                    base = self._base()
                    self._send(
                        200,
                        {
                            "issuer": base,
                            "authorization_endpoint": f"{base}/authorize",
                            "token_endpoint": f"{base}/token",
                            "userinfo_endpoint": f"{base}/userinfo",
                            "jwks_uri": f"{base}/jwks",
                        },
                    )
                elif self.path == "/jwks":
                    pub = stub.key.public_key().public_numbers()
                    self._send(
                        200,
                        {
                            "keys": [
                                {
                                    "kty": "RSA",
                                    "kid": "test-key-1",
                                    "use": "sig",
                                    "alg": "RS256",
                                    "n": _b64url(pub.n.to_bytes((pub.n.bit_length() + 7) // 8, "big")),
                                    "e": _b64url(pub.e.to_bytes((pub.e.bit_length() + 7) // 8, "big")),
                                }
                            ]
                        },
                    )
                elif self.path == "/userinfo":
                    self._send(200, {"sub": "user-1", "email": stub.email})
                else:
                    self._send(404, {})

            def do_POST(self):
                length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(length).decode()
                stub.seen["token_body"] = body
                params = parse_qs(body)
                if "code_challenge" in params or params.get("code_verifier"):
                    stub.seen["pkce_in_token_request"] = bool(params.get("code_verifier"))
                self._send(
                    200,
                    {
                        "access_token": "oidc-at",
                        "id_token": stub._mint_id_token(self._base()),
                        "token_type": "Bearer",
                    },
                )

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"

    def _mint_id_token(self, issuer: str) -> str:
        from cryptography.hazmat.primitives.asymmetric import padding
        from cryptography.hazmat.primitives.hashes import SHA256

        now = int(time.time())
        header = {"alg": "RS256", "typ": "JWT", "kid": "test-key-1"}
        claims = {
            "iss": issuer,
            "aud": "latch-client",
            "sub": "user-1",
            "email": self.email,
            "email_verified": self.email_verified,
            "iat": now,
            "exp": now + 600,
            "nonce": self.expected_nonce,
        }
        signing_input = f"{_b64url(json.dumps(header).encode())}.{_b64url(json.dumps(claims).encode())}"
        key = self.other_key if self.tamper else self.key
        signature = key.sign(signing_input.encode(), padding.PKCS1v15(), SHA256())
        return f"{signing_input}.{_b64url(signature)}"

    def close(self):
        self.server.shutdown()


def _oidc_settings(base: str):
    from latch.config import Settings

    return Settings(
        oidc_issuer_url=base,
        oidc_client_id="latch-client",
        oidc_client_secret="s3cret",
        oidc_redirect_uri="http://127.0.0.1:8010/api/v1/auth/oidc/callback",
        frontend_url="http://localhost:4173",
        oidc_auto_provision=True,
    )


def _run_oidc_flow(stub: _StubIdp, tenant_slug="acme"):
    from fastapi.testclient import TestClient

    from latch.api import create_app

    with TestClient(create_app(_oidc_settings(stub.base)), follow_redirects=False) as c:
        redirect = c.get("/api/v1/auth/oidc/login", params={"tenant_slug": tenant_slug})
        assert redirect.status_code == 302, redirect.text
        query = parse_qs(urlparse(redirect.headers["location"]).query)
        assert query["code_challenge_method"] == ["S256"]
        assert query["code_challenge"][0]
        stub.expected_nonce = query["nonce"][0]
        state = query["state"][0]
        callback = c.get("/api/v1/auth/oidc/callback", params={"code": "auth-code", "state": state})
        return c, callback


def test_oidc_pkce_and_signed_id_token_flow(tenant_a):
    stub = _StubIdp()
    try:
        c, callback = _run_oidc_flow(stub)
        assert callback.status_code == 302, callback.text
        location = callback.headers["location"]
        assert location == "http://localhost:4173/"
        assert "token=" not in location
        set_cookies = callback.headers.get_list("set-cookie")
        assert any(x.startswith("latch_session=") and "HttpOnly" in x for x in set_cookies)
        assert stub.seen.get("pkce_in_token_request") is True
        # Browser now rides the cookie (TestClient persists it).
        me = c.get("/api/v1/me")
        assert me.status_code == 200 and me.json()["user"]["email"] == "oidc@acme.test"
        assert me.json()["user"]["role"] == "viewer"
    finally:
        stub.close()


def test_oidc_rejects_tampered_id_token(tenant_a):
    stub = _StubIdp(tamper=True)
    try:
        _c, callback = _run_oidc_flow(stub)
        assert callback.status_code == 401
    finally:
        stub.close()


def test_oidc_unverified_email_cannot_take_over_existing_account(tenant_a):
    # Existing account admin@acme.test must NOT be linked via unverified email.
    stub = _StubIdp(email="admin@acme.test", email_verified=False)
    try:
        _c, callback = _run_oidc_flow(stub)
        assert callback.status_code == 403
    finally:
        stub.close()


def test_oidc_state_is_one_time(tenant_a):
    stub = _StubIdp()
    try:
        from fastapi.testclient import TestClient

        from latch.api import create_app

        with TestClient(create_app(_oidc_settings(stub.base)), follow_redirects=False) as c:
            redirect = c.get("/api/v1/auth/oidc/login", params={"tenant_slug": "acme"})
            query = parse_qs(urlparse(redirect.headers["location"]).query)
            stub.expected_nonce = query["nonce"][0]
            state = query["state"][0]
            first = c.get("/api/v1/auth/oidc/callback", params={"code": "x", "state": state})
            assert first.status_code == 302
            second = c.get("/api/v1/auth/oidc/callback", params={"code": "x", "state": state})
            assert second.status_code == 401
    finally:
        stub.close()
```

## tests/integration/test_engine.py

```py
"""Integration tests against real PostgreSQL (conftest migrates latch_test)."""

from __future__ import annotations

from datetime import timedelta

from sqlalchemy import func, select, update

from latch import engine
from latch.domain import validate_definition
from latch.handlers import builtin_handlers
from latch.models import ActivityRun, OutboxEvent, WorkflowRun
from tests.conftest import drain_worker, make_worker


def define(db, tenant_id, workflow_id="wf", activities=None, timeout=None):
    specs, _ = validate_definition(
        workflow_id,
        activities or [{"id": "a", "type": "echo", "input": {"x": 1}}],
        timeout,
    )
    return engine.create_definition(
        db,
        tenant_id=tenant_id,
        workflow_id=workflow_id,
        name="WF",
        description=None,
        timeout_seconds=timeout,
        specs=specs,
        created_by=None,
    )


def start(db, tenant_id, definition, key=None):
    run, created = engine.start_run(
        db,
        tenant_id=tenant_id,
        definition=definition,
        run_input={},
        idempotency_key=key,
        actor="test",
    )
    db.commit()
    return run, created


def get_run(db, run_id):
    db.expire_all()
    return db.get(WorkflowRun, run_id)


def activities(db, run_id):
    db.expire_all()
    return list(
        db.execute(
            select(ActivityRun).where(ActivityRun.run_id == run_id).order_by(ActivityRun.created_at)
        ).scalars()
    )


async def test_run_completes_end_to_end_with_dependencies(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {"id": "say", "type": "upper", "input": {"text": "hello"}},
                {"id": "wrap", "type": "echo", "depends_on": ["say"]},
            ],
        )
        run, created = start(db, tenant_id, definition)
        assert created
        assert get_run(db, run.id).status == "RUNNING"
    finally:
        db.close()

    await drain_worker(make_worker(tenant_id=tenant_id))

    db = get_session_factory()()
    try:
        done = get_run(db, run.id)
        assert done.status == "COMPLETED"
        assert done.output["say"] == {"text": "HELLO"}
        acts = {a.activity_id: a for a in activities(db, run.id)}
        assert acts["wrap"].status == "COMPLETED"
        assert acts["wrap"].output["echo"]["_dependencies"]["say"] == {"text": "HELLO"}
        outbox_count = db.execute(
            select(func.count()).select_from(OutboxEvent).where(OutboxEvent.aggregate_id == str(run.id))
        ).scalar_one()
        assert outbox_count >= 1
    finally:
        db.close()


async def test_definition_versions_are_immutable_and_pinned(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        v1 = define(db, tenant_id, activities=[{"id": "a", "type": "echo", "input": {"v": 1}}])
        db.commit()
        v2 = define(db, tenant_id, activities=[{"id": "a", "type": "echo", "input": {"v": 2}}])
        db.commit()
        assert (v1.version, v2.version) == (1, 2)
        run_v1, _ = start(db, tenant_id, v1)
        run_v1_id = run_v1.id
        assert get_run(db, run_v1_id).version == 1
        assert activities(db, run_v1_id)[0].input == {"v": 1}
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run_v1_id).output["a"]["echo"] == {"v": 1}
    finally:
        db.close()


async def test_duplicate_idempotent_start_returns_same_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        db.commit()
        run1, created1 = start(db, tenant_id, definition, key="order-42")
        run2, created2 = start(db, tenant_id, definition, key="order-42")
        assert created1 and not created2
        assert run1.id == run2.id
        count = db.execute(select(func.count()).select_from(WorkflowRun)).scalar_one()
        assert count == 1
    finally:
        db.close()


async def test_transient_failure_retries_then_succeeds(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "flaky",
                    "type": "flaky",
                    "input": {"fail_times": 2},
                    "max_attempts": 3,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                }
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    worker = make_worker(tenant_id=tenant_id)
    await drain_worker(worker)
    db = get_session_factory()()
    try:
        # Retry is scheduled in the future row-time; claim requires due time.
        # With 0 delay it is immediately claimable, drain again to be safe.
        assert get_run(db, run.id).status in ("COMPLETED", "WAITING", "RUNNING")
        act = activities(db, run.id)[0]
        if act.status == "RETRYING":
            db.execute(
                update(ActivityRun).where(ActivityRun.id == act.id).values(next_attempt_at=engine.db_now(db))
            )
            db.commit()
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        act = activities(db, run.id)[0]
        assert act.attempt == 3 and act.status == "COMPLETED"
    finally:
        db.close()


async def test_permanent_failure_is_not_retried(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db, tenant_id, activities=[{"id": "bad", "type": "upper", "input": {"text": 123}}]
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "FAILED"
        act = activities(db, run.id)[0]
        assert act.status == "FAILED" and act.attempt == 1
    finally:
        db.close()


async def test_retry_exhaustion_goes_to_dead_letter(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "flaky",
                    "type": "flaky",
                    "input": {"fail_times": 99},
                    "max_attempts": 2,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                }
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    worker = make_worker(tenant_id=tenant_id)
    for _ in range(4):
        await drain_worker(worker)
        db = get_session_factory()()
        try:
            act = activities(db, run.id)[0]
            if act.status == "RETRYING":
                db.execute(
                    update(ActivityRun)
                    .where(ActivityRun.id == act.id)
                    .values(next_attempt_at=engine.db_now(db))
                )
                db.commit()
            else:
                break
        finally:
            db.close()
    db = get_session_factory()()
    try:
        act = activities(db, run.id)[0]
        assert act.status == "DEAD_LETTER" and act.attempt == 2
        assert get_run(db, run.id).status == "FAILED"
    finally:
        db.close()


async def test_activity_timeout_is_recorded(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "slow",
                    "type": "sleep",
                    "input": {"seconds": 30},
                    "timeout_seconds": 1,
                    "max_attempts": 1,
                }
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = activities(db, run.id)[0]
        assert act.status == "TIMED_OUT" and act.error_code == "TIMEOUT"
        assert get_run(db, run.id).status == "FAILED"
    finally:
        db.close()


async def test_lease_expiry_and_fencing_reject_stale_worker(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        claimed = engine.claim_activity(db, worker_id="worker-stale", tenant_id=tenant_id, lease_seconds=30)
        db.commit()
        assert claimed is not None
        stale_token = claimed.fencing_token
        # Simulate the stale worker's lease lapsing, then reconcile.
        db.execute(
            update(ActivityRun)
            .where(ActivityRun.id == claimed.activity_pk)
            .values(lease_expires_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["leases_expired"] == 1
        act = activities(db, run.id)[0]
        assert act.status == "RETRYING"
        db.execute(
            update(ActivityRun).where(ActivityRun.id == act.id).values(next_attempt_at=engine.db_now(db))
        )
        db.commit()
        reclaimed = engine.claim_activity(db, worker_id="worker-new", tenant_id=tenant_id, lease_seconds=30)
        db.commit()
        assert reclaimed is not None and reclaimed.fencing_token > stale_token
        # Stale worker cannot complete anymore.
        result = engine.complete_activity(db, claimed.activity_pk, "worker-stale", stale_token, {"x": 1})
        db.commit()
        assert result == "lease_lost"
        # New worker can.
        result = engine.complete_activity(
            db, reclaimed.activity_pk, "worker-new", reclaimed.fencing_token, {"x": 1}
        )
        db.commit()
        assert result == "completed"
        assert get_run(db, run.id).status == "COMPLETED"
    finally:
        db.close()


async def test_concurrent_claims_never_double_claim(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, activities=[{"id": f"a{i}", "type": "echo"} for i in range(20)])
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()

    import asyncio

    async def claimer(idx):
        worker = make_worker(tenant_id=tenant_id)
        worker.worker_id = f"claimer-{idx}"
        task = await worker.claim_one()
        return (worker, task) if task is not None else None

    results = await asyncio.gather(*(claimer(i) for i in range(10)))
    pairs = [p for p in results if p is not None]
    all_claimed = [task.activity_pk for _w, task in pairs]
    assert len(all_claimed) == len(set(all_claimed)), "duplicate claim detected"
    assert all_claimed, "expected at least one claim"
    # Execute the concurrently-claimed tasks with their claiming workers,
    # then drain whatever remains.
    for worker, task in pairs:
        await worker._execute(task)
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
    finally:
        db.close()


async def test_cancel_pending_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        run = engine.cancel_run(db, get_run(db, run.id), actor="test")
        db.commit()
        assert run.status == "CANCELLED"
        assert activities(db, run.id)[0].status == "CANCELLED"
    finally:
        db.close()


async def test_manual_retry_of_failed_run(tenant_a):
    tenant_id = tenant_a[0]
    registry = builtin_handlers()
    calls = {"n": 0}

    async def fail_first(input_, ctx):
        calls["n"] += 1
        if calls["n"] == 1:
            from latch.domain import PermanentError

            raise PermanentError("boom first time")
        return {"ok": True}

    registry.register("fail_once", fail_first)
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, activities=[{"id": "a", "type": "fail_once"}])
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(registry=registry, tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "FAILED"
        retried = engine.retry_run(db, get_run(db, run.id), actor="test")
        db.commit()
        assert retried.status in ("RUNNING", "WAITING")
    finally:
        db.close()
    await drain_worker(make_worker(registry=registry, tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
    finally:
        db.close()


async def test_run_deadline_times_out_via_reconciler(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, timeout=3600)
        run, _ = start(db, tenant_id, definition)
        db.execute(
            update(WorkflowRun)
            .where(WorkflowRun.id == run.id)
            .values(deadline_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["runs_timed_out"] == 1
        assert get_run(db, run.id).status == "TIMED_OUT"
    finally:
        db.close()


async def test_unknown_handler_is_permanent_failure(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id, activities=[{"id": "a", "type": "no-such-handler"}])
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = activities(db, run.id)[0]
        assert act.status == "FAILED" and act.error_code == "UNKNOWN_HANDLER"
    finally:
        db.close()


async def test_outbox_publishes_pending_rows(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        published = engine.publish_outbox(db)
        db.commit()
        assert published >= 1
        pending = db.execute(
            select(func.count()).select_from(OutboxEvent).where(OutboxEvent.status == "PENDING")
        ).scalar_one()
        assert pending == 0
    finally:
        db.close()


async def test_signal_parks_then_resumes_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {"id": "approve", "type": "wait_signal", "input": {"signal": "approval"}},
                {"id": "after", "type": "echo", "depends_on": ["approve"]},
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "WAITING_SIGNAL"
        assert get_run(db, run.id).status == "WAITING"
        got = engine.signal_activity(
            db,
            get_run(db, run.id),
            signal_name="approval",
            payload={"by": "mohamed"},
            actor="test",
        )
        db.commit()
        assert got is not None and got.status == "READY"
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        acts = {a.activity_id: a for a in activities(db, run.id)}
        assert acts["approve"].output["signal"] == {"by": "mohamed"}
    finally:
        db.close()


async def test_due_schedule_fires_once(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory
    from latch.models import Schedule

    db = get_session_factory()()
    try:
        define(db, tenant_id)
        db.commit()
        schedule = Schedule(
            tenant_id=tenant_id,
            workflow_id="wf",
            version=None,
            cron_expression="* * * * *",
            input={},
            enabled=True,
            next_run_at=engine.db_now(db) - timedelta(seconds=30),
        )
        db.add(schedule)
        db.commit()
        fired = engine.process_schedules(db)
        db.commit()
        assert fired == 1
    finally:
        db.close()
    db = get_session_factory()()
    try:
        db.expire_all()
        schedule = db.execute(select(Schedule)).scalar_one()
        assert schedule.last_run_id is not None
        assert schedule.next_run_at is not None and schedule.next_run_at > engine.db_now(db)
        # Not due again immediately.
        assert engine.process_schedules(db) == 0
        db.commit()
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        db.expire_all()
        schedule = db.execute(select(Schedule)).scalar_one()
        assert get_run(db, schedule.last_run_id).status == "COMPLETED"
    finally:
        db.close()


async def test_retention_purge_deletes_old_terminal_runs(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        old_run, _ = start(db, tenant_id, definition)
        new_run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        db.execute(
            update(WorkflowRun)
            .where(WorkflowRun.id == old_run.id)
            .values(finished_at=engine.db_now(db) - timedelta(days=40))
        )
        db.commit()
        deleted = engine.purge_retention(db, retention_days=30, tenant_id=tenant_id)
        db.commit()
        assert deleted == 1
        assert get_run(db, old_run.id) is None
        assert get_run(db, new_run.id) is not None
    finally:
        db.close()


def _start_receiver(status_by_path):
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    received = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802 - http.server API
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length)
            received.append((self.path, dict(self.headers), body))
            code = status_by_path.get(self.path, 200)
            self.send_response(code)
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, *args):  # noqa: D102
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, received


def test_webhook_delivery_success_failure_and_exhaustion(tenant_a):
    import hashlib
    import hmac
    import json

    from latch.db import get_session_factory

    tenant_id = tenant_a[0]
    server, received = _start_receiver({"/ok": 200, "/fail": 500})
    port = server.server_address[1]
    secret = "test-secret"
    try:
        db = get_session_factory()()
        try:
            row_ok = engine.add_outbox(
                db,
                tenant_id=tenant_id,
                aggregate_type="workflow_run",
                aggregate_id="run-ok",
                event_type="run.completed",
                payload={"x": 1},
            )
            row_fail = engine.add_outbox(
                db,
                tenant_id=tenant_id,
                aggregate_type="workflow_run",
                aggregate_id="run-fail",
                event_type="run.completed",
                payload={"x": 2},
            )
            db.flush()
            ok_id = row_ok.id
            _ = row_fail.id
            engine.publish_outbox(
                db,
                webhook_url=f"http://127.0.0.1:{port}/ok",
                webhook_secret=secret,
                webhook_allow_private=True,
            )
            db.commit()
            # rows published by the /ok pass only affects rows delivered there;
            # both rows went to /ok in this pass, so deliver fail separately below.
            db.expire_all()
            got = db.get(OutboxEvent, ok_id)
            assert got.status == "PUBLISHED" and got.attempts == 1
            _path, headers, body = received[0]
            expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
            assert headers.get("X-Latch-Signature") == expected
            assert json.loads(body)["payload"] == {"x": 1}

            # Failing endpoint: retries with backoff, then FAILED at max attempts.
            row2 = engine.add_outbox(
                db,
                tenant_id=tenant_id,
                aggregate_type="workflow_run",
                aggregate_id="run-fail2",
                event_type="run.failed",
                payload={"y": 3},
            )
            db.commit()
            fail2_id = row2.id
            engine.publish_outbox(
                db,
                webhook_url=f"http://127.0.0.1:{port}/fail",
                webhook_max_attempts=2,
                webhook_allow_private=True,
            )
            db.commit()
            db.expire_all()
            got2 = db.get(OutboxEvent, fail2_id)
            assert got2.status == "PENDING" and got2.attempts == 1 and got2.next_attempt_at is not None
            db.execute(
                update(OutboxEvent)
                .where(OutboxEvent.id == fail2_id)
                .values(next_attempt_at=engine.db_now(db))
            )
            db.commit()
            engine.publish_outbox(
                db,
                webhook_url=f"http://127.0.0.1:{port}/fail",
                webhook_max_attempts=2,
                webhook_allow_private=True,
            )
            db.commit()
            db.expire_all()
            got2 = db.get(OutboxEvent, fail2_id)
            assert got2.status == "FAILED" and got2.attempts == 2 and got2.last_error
        finally:
            db.close()
    finally:
        server.shutdown()


async def _parked_run(db, tenant_id, on_timeout):
    definition = define(
        db,
        tenant_id,
        activities=[
            {
                "id": "approve",
                "type": "wait_signal",
                "input": {
                    "signal": "approval",
                    "signal_timeout_seconds": 3600,
                    "on_signal_timeout": on_timeout,
                },
            },
            {"id": "after", "type": "echo", "depends_on": ["approve"]},
        ],
    )
    run, _ = start(db, tenant_id, definition)
    return run


async def test_signal_timeout_continue_resumes(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        run = await _parked_run(db, tenant_id, "continue")
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "WAITING_SIGNAL" and act.signal_deadline_at is not None
        db.execute(
            update(ActivityRun)
            .where(ActivityRun.id == act.id)
            .values(signal_deadline_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["signals_timed_out"] == 1
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "READY"
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.output["signal"]["timeout"] is True
    finally:
        db.close()


async def test_signal_timeout_fail_fails_run(tenant_a):
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        run = await _parked_run(db, tenant_id, "fail")
    finally:
        db.close()
    await drain_worker(make_worker(tenant_id=tenant_id))
    db = get_session_factory()()
    try:
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        db.execute(
            update(ActivityRun)
            .where(ActivityRun.id == act.id)
            .values(signal_deadline_at=engine.db_now(db) - timedelta(seconds=1))
        )
        db.commit()
        counts = engine.reconcile(db)
        db.commit()
        assert counts["signals_timed_out"] == 1
        act = next(a for a in activities(db, run.id) if a.activity_id == "approve")
        assert act.status == "FAILED" and act.error_code == "SIGNAL_TIMEOUT"
        assert get_run(db, run.id).status == "FAILED"
    finally:
        db.close()


async def test_worker_impersonation_rejected(tenant_a):
    """A different worker (or wrong fencing token) cannot complete/fail a
    task claimed by someone else — forged worker_id writes are lease_lost."""
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        claimed = engine.claim_activity(db, worker_id="worker-legit", tenant_id=tenant_id, lease_seconds=60)
        db.commit()
        assert claimed is not None

        forged = engine.complete_activity(
            db, claimed.activity_pk, "worker-attacker", claimed.fencing_token, {"x": 1}
        )
        db.commit()
        assert forged == "lease_lost"

        wrong_token = engine.complete_activity(
            db, claimed.activity_pk, "worker-legit", claimed.fencing_token + 99, {"x": 1}
        )
        db.commit()
        assert wrong_token == "lease_lost"

        forged_fail = engine.fail_activity(
            db,
            claimed.activity_pk,
            "worker-attacker",
            claimed.fencing_token,
            error="sabotage",
            error_code="X",
            classification="permanent",
        )
        db.commit()
        assert forged_fail == "lease_lost"

        act = activities(db, run.id)[0]
        assert act.status == "RUNNING" and act.worker_id == "worker-legit"

        legit = engine.complete_activity(
            db, claimed.activity_pk, "worker-legit", claimed.fencing_token, {"x": 1}
        )
        db.commit()
        assert legit == "completed"
    finally:
        db.close()


async def test_claim_rolls_back_cleanly(tenant_a):
    """An uncommitted claim transaction leaves the task READY and the
    fencing token unchanged (no phantom attempts after rollback)."""
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory

    db = get_session_factory()()
    try:
        definition = define(db, tenant_id)
        run, _ = start(db, tenant_id, definition)
        run_id = run.id
        claimed = engine.claim_activity(db, worker_id="worker-x", tenant_id=tenant_id, lease_seconds=60)
        assert claimed is not None
        db.rollback()  # never committed
    finally:
        db.close()
    db = get_session_factory()()
    try:
        act = activities(db, run_id)[0]
        assert act.status == "READY"
        assert act.attempt == 0
        assert act.fencing_token == 0
        assert act.worker_id is None
    finally:
        db.close()


async def test_effect_once_after_crash_between_effect_and_completion(tenant_a):
    """Worker performs the external effect, then 'crashes' (transient error)
    before completion is recorded. On redelivery the handler's idempotency
    key returns the original effect — exactly one charge exists."""
    tenant_id = tenant_a[0]
    from latch.db import get_session_factory
    from latch.domain import TransientError
    from latch.handlers import builtin_handlers

    ledger: dict[str, dict] = {}
    registry = builtin_handlers()

    async def charge(input_data, ctx):
        key = f"{ctx.run_id}:{ctx.activity_id}"
        if key not in ledger:
            ledger[key] = {"charge_id": f"ch_{len(ledger) + 1}", "amount": input_data.get("amount_cents")}
        if ctx.attempt == 1:
            raise TransientError("crash after effect, before recording completion")
        return ledger[key]

    registry.register("pay", charge)
    db = get_session_factory()()
    try:
        definition = define(
            db,
            tenant_id,
            activities=[
                {
                    "id": "pay",
                    "type": "pay",
                    "input": {"amount_cents": 500},
                    "max_attempts": 3,
                    "retry": {
                        "initial_delay_seconds": 0,
                        "max_delay_seconds": 0,
                        "multiplier": 1,
                        "jitter": 0,
                    },
                },
            ],
        )
        run, _ = start(db, tenant_id, definition)
    finally:
        db.close()
    worker = make_worker(registry=registry, tenant_id=tenant_id)
    for _ in range(3):
        await drain_worker(worker)
        db = get_session_factory()()
        try:
            act = activities(db, run.id)[0]
            if act.status == "RETRYING":
                db.execute(
                    update(ActivityRun)
                    .where(ActivityRun.id == act.id)
                    .values(next_attempt_at=engine.db_now(db))
                )
                db.commit()
        finally:
            db.close()
    db = get_session_factory()()
    try:
        assert get_run(db, run.id).status == "COMPLETED"
        assert len(ledger) == 1  # exactly one external effect happened
        act = activities(db, run.id)[0]
        assert act.output["charge_id"] == next(iter(ledger.values()))["charge_id"]
        assert act.attempt == 2
    finally:
        db.close()
```

## tests/integration/test_identity_platform.py

```py
"""Identity (MFA/OIDC), platform tenancy, notifications, approvals tests."""

from __future__ import annotations

import hashlib
import hmac
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import pytest

from tests.conftest import auth, drain_worker, make_worker


def test_mfa_setup_login_and_verify(client, tenant_a, monkeypatch):
    from cryptography.fernet import Fernet

    from latch.totp import totp_at

    monkeypatch.setenv("LATCH_TOTP_ENCRYPTION_KEY", Fernet.generate_key().decode())
    _, _, token = tenant_a

    setup = client.post("/api/v1/auth/mfa/setup", headers=auth(token))
    assert setup.status_code == 200, setup.text
    secret = setup.json()["secret"]
    assert setup.json()["otpauth_uri"].startswith("otpauth://totp/")

    code = totp_at(secret, time.time())
    wrong = client.post(
        "/api/v1/auth/mfa/confirm",
        headers=auth(token),
        json={"code": "000000" if code != "000000" else "111111"},
    )
    assert wrong.status_code == 401
    confirmed = client.post("/api/v1/auth/mfa/confirm", headers=auth(token), json={"code": code})
    assert confirmed.status_code == 200 and confirmed.json()["enabled"] is True

    client.post("/api/v1/auth/logout", headers=auth(token))
    login = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert login.status_code == 200
    assert login.json()["mfa_required"] is True
    ticket = login.json()["mfa_ticket"]

    bad = client.post(
        "/api/v1/auth/mfa/verify", json={"ticket": ticket, "code": "000000" if code != "000000" else "111111"}
    )
    assert bad.status_code == 401

    ok = client.post("/api/v1/auth/mfa/verify", json={"ticket": ticket, "code": totp_at(secret, time.time())})
    assert ok.status_code == 200, ok.text
    assert "access_token" not in ok.json()  # browser flow: cookie only
    me = client.get("/api/v1/me")  # cookie from the verify response
    assert me.status_code == 200 and me.json()["user"]["email"] == "admin@acme.test"


def _b64u(data: bytes) -> str:
    import base64

    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _stub_idp():
    """Stub IdP issuing RS256 ID tokens signed with a generated RSA key."""
    from cryptography.hazmat.primitives.asymmetric import padding, rsa
    from cryptography.hazmat.primitives.hashes import SHA256

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    received: dict = {"expected_nonce": None}

    def mint_id_token(issuer: str) -> str:
        now = int(time.time())
        header = {"alg": "RS256", "typ": "JWT", "kid": "test-key-1"}
        claims = {
            "iss": issuer,
            "aud": "latch",
            "sub": "user-1",
            "email": "oidc@acme.test",
            "email_verified": True,
            "iat": now,
            "exp": now + 600,
            "nonce": received["expected_nonce"],
        }
        signing_input = f"{_b64u(json.dumps(header).encode())}.{_b64u(json.dumps(claims).encode())}"
        signature = key.sign(signing_input.encode(), padding.PKCS1v15(), SHA256())
        return f"{signing_input}.{_b64u(signature)}"

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code, payload):
            body = json.dumps(payload).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _base(self):
            return f"http://127.0.0.1:{self.server.server_address[1]}"

        def do_GET(self):
            base = self._base()
            if self.path.endswith("/.well-known/openid-configuration"):
                self._send(
                    200,
                    {
                        "issuer": base,
                        "authorization_endpoint": f"{base}/authorize",
                        "token_endpoint": f"{base}/token",
                        "userinfo_endpoint": f"{base}/userinfo",
                        "jwks_uri": f"{base}/jwks",
                    },
                )
            elif self.path == "/jwks":
                pub = key.public_key().public_numbers()
                self._send(
                    200,
                    {
                        "keys": [
                            {
                                "kty": "RSA",
                                "kid": "test-key-1",
                                "use": "sig",
                                "alg": "RS256",
                                "n": _b64u(pub.n.to_bytes((pub.n.bit_length() + 7) // 8, "big")),
                                "e": _b64u(pub.e.to_bytes((pub.e.bit_length() + 7) // 8, "big")),
                            }
                        ]
                    },
                )
            elif self.path == "/userinfo":
                received["userinfo_auth"] = self.headers.get("Authorization")
                self._send(200, {"sub": "user-1", "email": "oidc@acme.test", "name": "OIDC User"})
            else:
                self._send(404, {})

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            received["token_body"] = self.rfile.read(length).decode()
            self._send(
                200,
                {
                    "access_token": "oidc-access-token",
                    "id_token": mint_id_token(self._base()),
                    "token_type": "Bearer",
                },
            )

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, received


def test_oidc_full_flow_with_stub_idp(client, tenant_a):
    from fastapi.testclient import TestClient

    from latch.api import create_app
    from latch.config import Settings

    server, received = _stub_idp()
    port = server.server_address[1]
    try:
        settings = Settings(
            oidc_issuer_url=f"http://127.0.0.1:{port}",
            oidc_client_id="latch",
            oidc_client_secret="s3cret",
            oidc_redirect_uri="http://127.0.0.1:8010/api/v1/auth/oidc/callback",
            frontend_url="http://localhost:4173",
            oidc_auto_provision=True,
        )
        with TestClient(create_app(settings), follow_redirects=False) as c:
            assert c.get("/api/v1/auth/oidc/configured").json() == {"enabled": True}
            redirect = c.get("/api/v1/auth/oidc/login", params={"tenant_slug": "acme"})
            assert redirect.status_code == 302
            location = redirect.headers["location"]
            assert "/authorize" in location
            query = parse_qs(urlparse(location).query)
            state = query["state"][0]
            received["expected_nonce"] = query["nonce"][0]
            assert query["code_challenge_method"] == ["S256"]

            callback = c.get("/api/v1/auth/oidc/callback", params={"code": "auth-code-1", "state": state})
            assert callback.status_code == 302, callback.text
            # Clean redirect: no token in the URL; session rides the cookie.
            assert callback.headers["location"] == "http://localhost:4173/"
            assert "token=" not in callback.headers["location"]
            set_cookies = callback.headers.get_list("set-cookie")
            assert any(x.startswith("latch_session=") and "HttpOnly" in x for x in set_cookies)
            me = c.get("/api/v1/me")  # cookie-only, no Authorization header
            assert me.status_code == 200
            assert me.json()["user"]["email"] == "oidc@acme.test"
            assert me.json()["user"]["role"] == "viewer"  # auto-provisioned least-privilege
            assert "grant_type=authorization_code" in received["token_body"]
            assert "code_verifier=" in received["token_body"]
    finally:
        server.shutdown()


def test_oidc_disabled_by_default(client):
    assert client.get("/api/v1/auth/oidc/configured").json() == {"enabled": False}
    resp = client.get("/api/v1/auth/oidc/login", params={"tenant_slug": "acme"}, follow_redirects=False)
    assert resp.status_code == 503


def test_platform_tenant_lifecycle(client, tenant_a):
    # Bootstrap-first user is platform admin; tenant_a from fixture is NOT.
    _, _, plain_token = tenant_a
    assert client.get("/api/v1/platform/tenants", headers=auth(plain_token)).status_code == 403

    boot = client.post(
        "/api/v1/auth/bootstrap",
        json={
            "tenant_name": "Platform Co",
            "tenant_slug": "platform-co",
            "admin_email": "root@platform.test",
            "password": "platform-password-1",
        },
    )
    # Bootstrap already closed if fixture tenants exist — platform admin
    # must therefore be asserted via the pre-seeded demo path instead:
    # tenant_a admin is not platform, so create path must 403.
    if boot.status_code == 409:
        assert (
            client.post(
                "/api/v1/platform/tenants",
                headers=auth(plain_token),
                json={
                    "name": "X",
                    "slug": "x-co",
                    "admin_email": "x@x.test",
                    "admin_password": "x-password-123",
                },
            ).status_code
            == 403
        )
        pytest.skip("bootstrap closed by fixture; see test_platform_admin_via_bootstrap")
    assert boot.json()["user"]["is_platform_admin"] is True


def test_platform_admin_via_bootstrap(client):
    boot = client.post(
        "/api/v1/auth/bootstrap",
        json={
            "tenant_name": "Platform Co",
            "tenant_slug": "platform-co",
            "admin_email": "root@platform.test",
            "password": "platform-password-1",
        },
    )
    assert boot.status_code == 201, boot.text
    assert boot.json()["user"]["is_platform_admin"] is True
    assert "access_token" not in boot.json()
    token = client.post(
        "/api/v1/auth/token",
        json={
            "tenant_slug": "platform-co",
            "email": "root@platform.test",
            "password": "platform-password-1",
        },
    ).json()["access_token"]

    created = client.post(
        "/api/v1/platform/tenants",
        headers=auth(token),
        json={
            "name": "Child Co",
            "slug": "child-co",
            "admin_email": "admin@child.test",
            "admin_password": "child-password-1",
        },
    )
    assert created.status_code == 201, created.text
    child_id = created.json()["id"]
    assert created.json()["user_count"] == 1

    dup = client.post(
        "/api/v1/platform/tenants",
        headers=auth(token),
        json={
            "name": "Child Co",
            "slug": "child-co",
            "admin_email": "a@b.test",
            "admin_password": "child-password-1",
        },
    )
    assert dup.status_code == 409

    quotas = client.patch(
        f"/api/v1/platform/tenants/{child_id}/quotas",
        headers=auth(token),
        json={"max_runs_per_day": 10, "max_active_runs": 2},
    )
    assert quotas.status_code == 200 and quotas.json()["max_runs_per_day"] == 10

    # Child admin can log in (machine token flow) until suspended.
    child_login = client.post(
        "/api/v1/auth/token",
        json={"tenant_slug": "child-co", "email": "admin@child.test", "password": "child-password-1"},
    )
    assert child_login.status_code == 200
    child_token = child_login.json()["access_token"]

    suspended = client.patch(
        f"/api/v1/platform/tenants/{child_id}", headers=auth(token), json={"suspended": True}
    )
    assert suspended.status_code == 200 and suspended.json()["suspended"] is True
    assert client.get("/api/v1/me", headers=auth(child_token)).status_code == 401
    assert (
        client.post(
            "/api/v1/auth/login",
            json={"tenant_slug": "child-co", "email": "admin@child.test", "password": "child-password-1"},
        ).status_code
        == 403
    )

    resumed = client.patch(
        f"/api/v1/platform/tenants/{child_id}", headers=auth(token), json={"suspended": False}
    )
    assert resumed.status_code == 200 and resumed.json()["suspended"] is False
    assert client.get("/api/v1/me", headers=auth(child_token)).status_code == 200


def _receiver():
    received = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length)
            received.append((self.path, dict(self.headers), body))
            payload = b"{}"
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, received


@pytest.mark.asyncio
async def test_notification_channels_deliver(client, tenant_a, monkeypatch):
    _, _, token = tenant_a
    server, received = _receiver()
    port = server.server_address[1]
    try:
        hook = client.post(
            "/api/v1/notifications",
            headers=auth(token),
            json={
                "name": "ops-hook",
                "kind": "webhook",
                "secret": "chan-secret",
                "target": f"http://127.0.0.1:{port}/hook",
                "events": ["run.completed"],
            },
        )
        assert hook.status_code == 201, hook.text
        slack = client.post(
            "/api/v1/notifications",
            headers=auth(token),
            json={
                "name": "ops-slack",
                "kind": "slack",
                "target": f"http://127.0.0.1:{port}/slack",
                "events": ["activity.completed"],
            },
        )
        assert slack.status_code == 201, slack.text

        # Email channel requires SMTP at API validation time; insert directly
        # and monkeypatch smtplib for delivery.
        from latch import engine as engine_mod
        from latch.db import get_session_factory
        from latch.models import NotificationChannel

        sent = []

        class FakeSMTP:
            def __init__(self, host, port, timeout=None):
                sent.append(("connect", host, port))

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def starttls(self):
                sent.append(("starttls",))

            def login(self, user, password):
                sent.append(("login", user))

            def sendmail(self, frm, to, msg):
                sent.append(("sendmail", frm, to, msg))

        monkeypatch.setattr(engine_mod.smtplib, "SMTP", FakeSMTP)

        db = get_session_factory()()
        try:
            db.add(
                NotificationChannel(
                    tenant_id=tenant_a[0],
                    name="ops-email",
                    kind="email",
                    target="ops@acme.test",
                    events=["run.completed"],
                )
            )
            db.commit()
        finally:
            db.close()

        client.post(
            "/api/v1/workflow-definitions",
            headers=auth(token),
            json={"workflow_id": "wf", "name": "WF", "activities": [{"id": "a", "type": "echo"}]},
        )
        client.post("/api/v1/runs", headers=auth(token), json={"workflow_id": "wf"})
        await drain_worker(make_worker(tenant_id=tenant_a[0]))

        db = get_session_factory()()
        try:
            delivered_rows = engine_mod.publish_outbox(
                db,
                smtp_host="smtp.local",
                smtp_port=587,
                smtp_from="latch@acme.test",
                webhook_allow_private=True,
            )
            db.commit()
        finally:
            db.close()
        assert delivered_rows >= 1

        hook_hits = [(h, b) for p, h, b in received if p == "/hook"]
        assert hook_hits, "webhook channel not delivered"
        headers, body = hook_hits[0]
        expected = "sha256=" + hmac.new(b"chan-secret", body, hashlib.sha256).hexdigest()
        assert headers.get("X-Latch-Signature") == expected

        slack_hits = [b for p, _h, b in received if p == "/slack"]
        assert slack_hits and b"activity.completed" in slack_hits[0]

        mail = [s for s in sent if s[0] == "sendmail"]
        assert mail and mail[0][2] == ["ops@acme.test"]
        assert "run.completed" in mail[0][3]
    finally:
        server.shutdown()


@pytest.mark.asyncio
async def test_approvals_inbox_flow(client, tenant_a, tenant_b):
    _, _, token_a = tenant_a
    _, _, token_b = tenant_b
    client.post(
        "/api/v1/workflow-definitions",
        headers=auth(token_a),
        json={
            "workflow_id": "gate",
            "name": "Gate",
            "activities": [
                {"id": "approve", "type": "wait_signal", "input": {"signal": "approval"}},
                {"id": "after", "type": "echo", "depends_on": ["approve"]},
            ],
        },
    )
    run = client.post("/api/v1/runs", headers=auth(token_a), json={"workflow_id": "gate"}).json()
    await drain_worker(make_worker(tenant_id=tenant_a[0]))

    pending = client.get("/api/v1/signals/pending", headers=auth(token_a)).json()
    assert pending["total"] == 1
    item = pending["items"][0]
    assert item["workflow_id"] == "gate" and item["signal"] == "approval"

    # Other tenant sees nothing and cannot deliver.
    assert client.get("/api/v1/signals/pending", headers=auth(token_b)).json()["total"] == 0
    assert (
        client.post(
            f"/api/v1/signals/activities/{item['id']}/deliver",
            headers=auth(token_b),
            json={"payload": {"decision": "approved"}},
        ).status_code
        == 404
    )

    done = client.post(
        f"/api/v1/signals/activities/{item['id']}/deliver",
        headers=auth(token_a),
        json={"payload": {"decision": "approved"}},
    )
    assert done.status_code == 200, done.text
    await drain_worker(make_worker(tenant_id=tenant_a[0]))
    final = client.get(f"/api/v1/runs/{run['id']}", headers=auth(token_a)).json()
    assert final["status"] == "COMPLETED"
    assert client.get("/api/v1/signals/pending", headers=auth(token_a)).json()["total"] == 0
```

## tests/integration/test_mfa_flow.py

```py
"""MFA flow binding (browser vs machine tickets) + password reset flow."""

from __future__ import annotations

import re
import time

from latch.totp import totp_at
from tests.conftest import auth


def _enable_mfa(client, token, monkeypatch):
    from cryptography.fernet import Fernet

    monkeypatch.setenv("LATCH_TOTP_ENCRYPTION_KEY", Fernet.generate_key().decode())
    setup = client.post("/api/v1/auth/mfa/setup", headers=auth(token))
    assert setup.status_code == 200, setup.text
    secret = setup.json()["secret"]
    confirm = client.post(
        "/api/v1/auth/mfa/confirm", headers=auth(token), json={"code": totp_at(secret, time.time())}
    )
    assert confirm.status_code == 200, confirm.text
    return secret


def _code(secret: str) -> str:
    return totp_at(secret, time.time())


def test_browser_ticket_cannot_be_reclassified_as_machine(client, tenant_a, monkeypatch):
    _, _, token = tenant_a
    secret = _enable_mfa(client, token, monkeypatch)

    login = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert login.json()["mfa_required"] is True
    ticket = login.json()["mfa_ticket"]

    # Even WITH the machine header, a browser-issued ticket yields cookie-only.
    verify = client.post(
        "/api/v1/auth/mfa/verify",
        json={"ticket": ticket, "code": _code(secret)},
        headers={"X-Latch-Client": "machine"},
    )
    assert verify.status_code == 200, verify.text
    assert "access_token" not in verify.json()


def test_machine_ticket_requires_machine_header_and_yields_token(client, tenant_a, monkeypatch):
    _, _, token = tenant_a
    secret = _enable_mfa(client, token, monkeypatch)

    login = client.post(
        "/api/v1/auth/token",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert login.json()["mfa_required"] is True
    ticket = login.json()["mfa_ticket"]

    wrong_flow = client.post("/api/v1/auth/mfa/verify", json={"ticket": ticket, "code": _code(secret)})
    assert wrong_flow.status_code == 403
    assert wrong_flow.json()["error"]["code"] == "FLOW_MISMATCH"

    # Ticket survived the mismatched attempt (rolled back) and works correctly.
    ok = client.post(
        "/api/v1/auth/mfa/verify",
        json={"ticket": ticket, "code": _code(secret)},
        headers={"X-Latch-Client": "machine"},
    )
    assert ok.status_code == 200, ok.text
    assert ok.json()["access_token"]


def test_mfa_ticket_single_use_under_concurrency(client, tenant_a, monkeypatch):
    import threading

    from fastapi.testclient import TestClient

    from latch.api import create_app
    from latch.config import Settings

    _, _, token = tenant_a
    secret = _enable_mfa(client, token, monkeypatch)

    login = client.post(
        "/api/v1/auth/token",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    ticket = login.json()["mfa_ticket"]
    code = _code(secret)
    results: list[int] = []
    barrier = threading.Barrier(2)

    def attempt():
        with TestClient(create_app(Settings())) as c2:
            barrier.wait()
            r = c2.post(
                "/api/v1/auth/mfa/verify",
                json={"ticket": ticket, "code": code},
                headers={"X-Latch-Client": "machine"},
            )
            results.append(r.status_code)

    threads = [threading.Thread(target=attempt) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=60)
    assert sorted(results) == [200, 401]


def test_password_reset_flow_end_to_end(client, tenant_a, monkeypatch):
    _, _, old_token = tenant_a
    captured: dict = {}

    class FakeSMTP:
        def __init__(self, host, port, timeout=None):
            captured["connect"] = (host, port)

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def starttls(self):
            pass

        def login(self, user, password):
            pass

        def sendmail(self, frm, to, msg):
            captured["msg"] = msg
            captured["to"] = to

    monkeypatch.setattr("smtplib.SMTP", FakeSMTP)

    # Dedicated app instance with SMTP enabled (settings are frozen at
    # construction; the shared `client` fixture app has no SMTP host).
    from fastapi.testclient import TestClient

    from latch.api import create_app
    from latch.config import Settings

    smtp_client = TestClient(
        create_app(
            Settings(smtp_host="smtp.local", smtp_port=587, smtp_from="latch@acme.test", smtp_use_tls=False)
        )
    )
    client = smtp_client

    # Generic response for unknown accounts too (no enumeration).
    unknown = client.post(
        "/api/v1/auth/password-reset/request", json={"tenant_slug": "acme", "email": "ghost@acme.test"}
    )
    assert unknown.status_code == 200 and "msg" not in captured

    resp = client.post(
        "/api/v1/auth/password-reset/request", json={"tenant_slug": "acme", "email": "admin@acme.test"}
    )
    assert resp.status_code == 200 and resp.json() == {"ok": True}
    assert "msg" in captured and captured["to"] == ["admin@acme.test"]
    match = re.search(r"token=([A-Za-z0-9_-]+)", captured["msg"])
    assert match, captured["msg"]
    token = match.group(1)

    bad = client.post(
        "/api/v1/auth/password-reset/confirm",
        json={"token": "wrong-token", "new_password": "reset-password-9"},
    )
    assert bad.status_code == 401

    done = client.post(
        "/api/v1/auth/password-reset/confirm", json={"token": token, "new_password": "reset-password-9"}
    )
    assert done.status_code == 200

    # Single-use: replaying the token fails.
    replay = client.post(
        "/api/v1/auth/password-reset/confirm", json={"token": token, "new_password": "reset-password-10"}
    )
    assert replay.status_code == 401

    # All old sessions revoked; old password dead; new password works.
    assert client.get("/api/v1/me", headers=auth(old_token)).status_code == 401
    old_login = client.post(
        "/api/v1/auth/token",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert old_login.status_code == 401
    new_login = client.post(
        "/api/v1/auth/token",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "reset-password-9"},
    )
    assert new_login.status_code == 200 and new_login.json()["access_token"]
```

## tests/integration/test_rate_limiting.py

```py
"""Rate limiter failure policy, health sanitization, production startup refusal."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from latch import ratelimit
from latch.api import create_app
from latch.config import Settings
from tests.conftest import auth


def test_auth_fail_closed_when_limiter_down(client, monkeypatch):
    def boom(*a, **kw):
        raise RuntimeError("connection to secret-db-host exploded")

    monkeypatch.setattr(ratelimit, "_db_increment", boom)
    resp = client.post(
        "/api/v1/auth/login",
        json={"tenant_slug": "acme", "email": "admin@acme.test", "password": "correct-horse-1"},
    )
    assert resp.status_code == 503
    body = resp.json()
    assert body["error"]["code"] == "RATE_LIMIT_UNAVAILABLE"
    assert "secret-db-host" not in resp.text  # no internals leaked

    # Non-sensitive routes fail open (handler still runs and answers 401).
    runs = client.get("/api/v1/runs")
    assert runs.status_code == 401
    # Liveness never depends on the limiter store.
    assert client.get("/health/live").status_code == 200


def test_shared_limit_across_two_instances(tenant_a):
    settings = Settings(rate_limit_per_minute=3, rate_limit_backend="database")
    payload = {"tenant_slug": "acme", "email": "admin@acme.test", "password": "wrong-password"}
    with TestClient(create_app(settings)) as app1, TestClient(create_app(settings)) as app2:
        statuses = [
            app1.post("/api/v1/auth/login", json=payload).status_code,
            app1.post("/api/v1/auth/login", json=payload).status_code,
            app2.post("/api/v1/auth/login", json=payload).status_code,
            app2.post("/api/v1/auth/login", json=payload).status_code,
        ]
    assert statuses == [401, 401, 401, 429]


def test_concurrent_increments_are_exact():
    import threading

    from latch.db import get_session_factory
    from tests.conftest import TEST_URL  # noqa: F401  (env already points at test DB)

    results: list[str] = []
    barrier = threading.Barrier(16)

    def worker():
        barrier.wait()
        results.append(
            ratelimit.check(
                backend="database",
                bucket_key="concurrency-check",
                path="/api/v1/runs",
                limit=10,
                session_factory=get_session_factory(),
            )
        )

    threads = [threading.Thread(target=worker) for _ in range(16)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=60)
    assert results.count("allow") == 10
    assert results.count("limited") == 6


def test_health_ready_does_not_leak_internals(client, monkeypatch):
    # The DB engine is a process-wide singleton in tests, so simulate the
    # outage at the api module's session-factory seam instead of via DSN.
    def broken_factory():
        raise RuntimeError("could not connect to secret-db-host:5432")

    monkeypatch.setattr("latch.api.get_session_factory", broken_factory)
    resp = client.get("/health/ready")
    assert resp.status_code == 503
    assert resp.json() == {"status": "not_ready", "database": "error"}
    assert "secret-db-host" not in resp.text
    assert "detail" not in resp.json()


def test_production_refuses_unsafe_config():
    with pytest.raises(RuntimeError, match="unsafe production"):
        create_app(
            Settings(environment="production", cookie_secure=False, cors_origins=("https://app.example.com",))
        )
    with pytest.raises(RuntimeError, match="unsafe production"):
        create_app(
            Settings(
                environment="production",
                cookie_secure=True,
                cors_origins=("https://app.example.com",),
                rate_limit_backend="memory",
            )
        )
    with pytest.raises(RuntimeError, match="unsafe production"):
        create_app(Settings(environment="production", cookie_secure=True, cors_origins=("*",)))
    with pytest.raises(RuntimeError, match="unsafe production"):
        create_app(
            Settings(
                environment="production",
                cookie_secure=True,
                cors_origins=("https://app.example.com",),
                session_ttl_days=90,
            )
        )
    with pytest.raises(RuntimeError, match="unsafe production"):
        create_app(
            Settings(
                environment="production",
                cookie_secure=True,
                cors_origins=("https://app.example.com",),
                webhook_allow_private=True,
            )
        )
    # Valid production config constructs fine.
    app = create_app(
        Settings(environment="production", cookie_secure=True, cors_origins=("https://app.example.com",))
    )
    assert app is not None


def test_metrics_requires_auth(client, tenant_a):
    assert client.get("/metrics").status_code == 401
    _, _, token = tenant_a
    ok = client.get("/metrics", headers=auth(token))
    assert ok.status_code == 200
    assert "latch_rate_limiter_failures_total" in ok.text


def test_metrics_token_bearer():
    settings = Settings(metrics_token="scrape-secret")
    with TestClient(create_app(settings)) as c:
        assert c.get("/metrics").status_code == 401
        assert c.get("/metrics", headers={"Authorization": "Bearer wrong"}).status_code == 401
        assert c.get("/metrics", headers={"Authorization": "Bearer scrape-secret"}).status_code == 200
```

## tests/integration/test_sdk_contract.py

```py
"""Live contract test: the Python SDK against a real uvicorn subprocess.

Spawns the actual API server (separate process, real HTTP) on a free port
against the migrated test database and exercises the SDK end-to-end,
including retry behavior against a mock transport.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
import urllib.request

import httpx
import pytest

from latch_sdk import LatchClient, LatchError
from tests.conftest import TEST_URL, drain_worker, make_worker


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture()
def live_api():
    port = _free_port()
    env = {**os.environ, "DATABASE_URL": TEST_URL, "LATCH_RATE_LIMIT_BACKEND": "memory"}
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "latch.main:app", "--host", "127.0.0.1", "--port", str(port)],
        cwd=os.getcwd(),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.time() + 120
        while time.time() < deadline:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health/ready", timeout=2) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.5)
        else:
            raise RuntimeError("live API did not become ready")
        yield f"http://127.0.0.1:{port}"
    finally:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            # venv trampolines can leave the real uvicorn child behind; sweep the port.
            out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True).stdout
            for line in out.splitlines():
                if f":{port}" in line and "LISTENING" in line:
                    pid = line.split()[-1]
                    subprocess.run(
                        ["taskkill", "/F", "/T", "/PID", pid],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
        else:
            proc.terminate()


@pytest.mark.asyncio
async def test_python_sdk_against_live_api(live_api):
    client = LatchClient(live_api)
    client.bootstrap("SDK Co", "sdk-co", "admin@sdk.test", "sdk-password-1")
    login = client.login("sdk-co", "admin@sdk.test", "sdk-password-1")
    client.set_token(login["access_token"])

    definition = client.create_definition(
        "sdk-wf",
        "SDK WF",
        [
            {"id": "a", "type": "upper", "input": {"text": "sdk"}},
        ],
    )
    assert definition["version"] == 1

    run = client.start_run("sdk-wf", idempotency_key="sdk-1")
    assert run["status"] in ("PENDING", "RUNNING", "WAITING")
    await drain_worker(make_worker())
    finished = client.wait_for_run(run["id"], timeout_seconds=60)
    assert finished["status"] == "COMPLETED"
    assert finished["output"]["a"] == {"text": "SDK"}

    # Idempotent replay returns the same run.
    again = client.start_run("sdk-wf", idempotency_key="sdk-1")
    assert again["id"] == run["id"]

    schedule = client.create_schedule("sdk-wf", "0 9 * * 1", input={"x": 1})
    assert schedule["enabled"] is True
    assert client.set_schedule_enabled(schedule["id"], False)["enabled"] is False
    client.delete_schedule(schedule["id"])
    assert client.list_schedules() == []

    usage = client.usage()
    assert usage["tenant"]["slug"] == "sdk-co"
    assert "quotas" in usage

    with pytest.raises(LatchError) as excinfo:
        client.get_run("00000000-0000-0000-0000-000000000000")
    assert excinfo.value.status == 404
    assert excinfo.value.code == "NOT_FOUND"
    client.close()


def test_python_sdk_retries_transient_5xx():
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        if calls["n"] < 3:
            return httpx.Response(503, json={"error": {"code": "UNAVAILABLE", "message": "try later"}})
        return httpx.Response(200, json={"status": "ok"})

    client = LatchClient(
        "http://testserver",
        max_retries=2,
        retry_backoff_seconds=0.01,
        transport=httpx.MockTransport(handler),
    )
    assert client.health() == {"status": "ok"}
    assert calls["n"] == 3


def test_python_sdk_never_retries_4xx():
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        return httpx.Response(404, json={"error": {"code": "NOT_FOUND", "message": "nope"}})

    client = LatchClient(
        "http://testserver",
        max_retries=3,
        retry_backoff_seconds=0.01,
        transport=httpx.MockTransport(handler),
    )
    with pytest.raises(LatchError) as excinfo:
        client.get_run("00000000-0000-0000-0000-000000000000")
    assert excinfo.value.status == 404
    assert calls["n"] == 1
```

## tests/unit/__init__.py

```py

```

## tests/unit/test_cron.py

```py
from datetime import UTC, datetime

import pytest

from latch.cron import CronSchedule
from latch.domain import ValidationFailed

UTC = UTC


def test_every_minute():
    cron = CronSchedule("* * * * *")
    assert cron.next_after(datetime(2026, 1, 1, 0, 0, 30, tzinfo=UTC)) == datetime(
        2026, 1, 1, 0, 1, tzinfo=UTC
    )


def test_step_minutes():
    cron = CronSchedule("*/15 * * * *")
    assert cron.next_after(datetime(2026, 1, 1, 0, 7, tzinfo=UTC)) == datetime(2026, 1, 1, 0, 15, tzinfo=UTC)
    assert cron.next_after(datetime(2026, 1, 1, 0, 15, tzinfo=UTC)) == datetime(2026, 1, 1, 0, 30, tzinfo=UTC)


def test_weekday_monday_9am():
    cron = CronSchedule("0 9 * * 1")
    nxt = cron.next_after(datetime(2026, 1, 1, 0, 0, tzinfo=UTC))  # Thursday
    assert nxt == datetime(2026, 1, 5, 9, 0, tzinfo=UTC)
    assert nxt.weekday() == 0


def test_day_of_month_and_range():
    cron = CronSchedule("30 8 1-5 * *")
    nxt = cron.next_after(datetime(2026, 1, 5, 8, 30, tzinfo=UTC))
    assert nxt == datetime(2026, 2, 1, 8, 30, tzinfo=UTC)


def test_dom_dow_or_rule():
    # Both restricted: 1st of month OR Monday.
    cron = CronSchedule("0 0 1 * 1")
    assert cron.next_after(datetime(2026, 1, 2, 0, 0, tzinfo=UTC)) == datetime(
        2026, 1, 5, 0, 0, tzinfo=UTC
    )  # Monday
    nxt = cron.next_after(datetime(2026, 1, 31, 0, 0, tzinfo=UTC))
    assert nxt == datetime(2026, 2, 1, 0, 0, tzinfo=UTC)  # 1st (Sunday)


def test_leap_day():
    cron = CronSchedule("0 0 29 2 *")
    assert cron.next_after(datetime(2025, 3, 1, tzinfo=UTC)) == datetime(2028, 2, 29, 0, 0, tzinfo=UTC)


def test_lists_and_steps_in_range():
    cron = CronSchedule("5,10 9-17/2 * * *")
    nxt = cron.next_after(datetime(2026, 1, 1, 8, 59, tzinfo=UTC))
    assert nxt == datetime(2026, 1, 1, 9, 5, tzinfo=UTC)
    assert cron.next_after(nxt) == datetime(2026, 1, 1, 9, 10, tzinfo=UTC)
    assert cron.next_after(datetime(2026, 1, 1, 9, 10, tzinfo=UTC)) == datetime(2026, 1, 1, 11, 5, tzinfo=UTC)


def test_dow_seven_is_sunday():
    cron = CronSchedule("0 12 * * 7")
    nxt = cron.next_after(datetime(2026, 1, 1, 0, 0, tzinfo=UTC))
    assert nxt.weekday() == 6  # Sunday


@pytest.mark.parametrize(
    "expr",
    [
        "",
        "* * * *",
        "61 * * * *",
        "* 24 * * *",
        "* * 0 * *",
        "* * * 13 *",
        "*/0 * * * *",
        "a b c d e",
        "5-2 * * * *",
    ],
)
def test_invalid_expressions_rejected(expr):
    with pytest.raises(ValidationFailed):
        CronSchedule(expr)


def test_matches_agrees_with_next_after():
    cron = CronSchedule("0 9 * * 1")
    nxt = cron.next_after(datetime(2026, 1, 1, 0, 0, tzinfo=UTC))
    assert cron.matches(nxt)
    assert not cron.matches(nxt.replace(hour=10))
```

## tests/unit/test_domain.py

```py
import pytest
from hypothesis import given
from hypothesis import strategies as st

from latch.domain import (
    ACTIVITY_TRANSITIONS,
    RUN_TRANSITIONS,
    ValidationFailed,
    backoff_delay,
    can_transition,
    normalize_retry,
    validate_definition,
)
from latch.observability import redact
from latch.security import hash_password, new_api_key, verify_password


def test_run_terminal_states_have_no_exits_except_manual_retry():
    assert RUN_TRANSITIONS["COMPLETED"] == set()
    assert RUN_TRANSITIONS["CANCELLED"] == set()
    assert RUN_TRANSITIONS["FAILED"] == {"RUNNING"}
    assert can_transition(RUN_TRANSITIONS, "PENDING", "RUNNING")
    assert not can_transition(RUN_TRANSITIONS, "PENDING", "COMPLETED")


def test_activity_transitions():
    assert can_transition(ACTIVITY_TRANSITIONS, "READY", "RUNNING")
    assert can_transition(ACTIVITY_TRANSITIONS, "RUNNING", "DEAD_LETTER")
    assert not can_transition(ACTIVITY_TRANSITIONS, "COMPLETED", "RUNNING")
    assert not can_transition(ACTIVITY_TRANSITIONS, "PENDING", "RUNNING")


def test_backoff_grows_and_caps():
    policy = normalize_retry(
        {"initial_delay_seconds": 1, "max_delay_seconds": 10, "multiplier": 2, "jitter": 0}
    )
    assert backoff_delay(policy, 1, 0.5) == 1
    assert backoff_delay(policy, 2, 0.5) == 2
    assert backoff_delay(policy, 3, 0.5) == 4
    assert backoff_delay(policy, 10, 0.5) == 10


@given(
    attempt=st.integers(min_value=1, max_value=30),
    rand01=st.floats(min_value=0.0, max_value=0.999999),
    initial=st.floats(min_value=0.0, max_value=100.0),
    cap=st.floats(min_value=0.0, max_value=1000.0),
    jitter=st.floats(min_value=0.0, max_value=1.0),
)
def test_backoff_within_jitter_bounds(attempt, rand01, initial, cap, jitter):
    cap = max(cap, initial)
    policy = {"initial_delay_seconds": initial, "max_delay_seconds": cap, "multiplier": 2.0, "jitter": jitter}
    delay = backoff_delay(policy, attempt, rand01)
    base = min(initial * (2.0 ** (attempt - 1)), cap) if initial > 0 else 0.0
    assert delay >= 0
    assert delay <= base * (1 + jitter) + 1e-9
    assert delay >= base * (1 - jitter) - 1e-9


def _specs(activities):
    return validate_definition("wf", activities)[0]


def test_validation_rejects_cycle():
    with pytest.raises(ValidationFailed):
        _specs(
            [
                {"id": "a", "type": "echo", "depends_on": ["b"]},
                {"id": "b", "type": "echo", "depends_on": ["a"]},
            ]
        )


def test_validation_rejects_duplicates_unknown_and_self_deps():
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo"}, {"id": "a", "type": "echo"}])
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "depends_on": ["missing"]}])
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "depends_on": ["a"]}])


def test_validation_rejects_bad_limits():
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "max_attempts": 0}])
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "timeout_seconds": 99999}])


def test_password_hash_roundtrip():
    stored = hash_password("hunter2-hunter2")
    assert verify_password("hunter2-hunter2", stored)
    assert not verify_password("wrong", stored)
    assert stored != hash_password("hunter2-hunter2")  # salted


def test_api_key_hash_is_not_plaintext():
    plaintext, prefix, digest = new_api_key()
    assert plaintext.startswith("latch_")
    assert digest != plaintext and len(digest) == 64
    assert prefix in plaintext


def test_redact_strips_sensitive_keys_recursively():
    out = redact({"password": "x", "nested": [{"api_key": "y", "ok": 1}]})
    assert out["password"] == "<redacted>"
    assert out["nested"][0]["api_key"] == "<redacted>"
    assert out["nested"][0]["ok"] == 1


def test_otel_exporter_configures_when_endpoint_set(monkeypatch):
    from latch.observability import configure_tracing, get_tracer

    monkeypatch.setenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://127.0.0.1:4318/v1/traces")
    assert configure_tracing("latch-test") is True
    tracer = get_tracer()
    assert tracer is not None
    with tracer.start_as_current_span("unit-smoke"):
        pass


def test_otel_noop_without_endpoint(monkeypatch):
    from latch.observability import configure_tracing

    monkeypatch.delenv("OTEL_EXPORTER_OTLP_ENDPOINT", raising=False)
    assert configure_tracing("latch-test") is False
```

## tests/unit/test_httpsec.py

```py
"""Outbound connector security: DNS-rebinding resistance, SSRF guards, pinned TLS."""

from __future__ import annotations

import socket
import ssl
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from latch.httpsec import safe_request, url_block_reason


def _serve(handler):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def test_metadata_and_link_local_always_blocked():
    assert url_block_reason("http://169.254.169.254/latest/meta-data", allow_private=True) is not None
    assert url_block_reason("http://metadata.google.internal/", allow_private=True) is not None
    assert url_block_reason("http://[fe80::1]/", allow_private=True) is not None
    assert url_block_reason("http://[::ffff:169.254.169.254]/", allow_private=True) is not None


def test_private_blocked_unless_allowed_and_ports_restricted():
    assert url_block_reason("http://127.0.0.1:9000/hook", allow_private=False) is not None
    assert url_block_reason("http://10.0.0.5/hook", allow_private=False) is not None
    assert url_block_reason("ftp://example.com/file", allow_private=True) is not None
    # Public IP literal: allowed by policy check (no DNS needed for literals).
    assert url_block_reason("http://93.184.216.34/hook", allow_private=False) is None


def test_safe_request_resolves_once_and_connects_to_validated_ip():
    received = {}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            received["body"] = self.rfile.read(length)
            received["host"] = self.headers.get("Host")
            payload = b"{}"
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = _serve(Handler)
    port = server.server_address[1]
    calls = {"n": 0}
    real_gai = socket.getaddrinfo

    def counting_gai(host, port_, *args, **kwargs):
        calls["n"] += 1
        # Classic rebinding flip: first answer is loopback, later answers
        # would be a metadata IP. A safe connector must resolve only once.
        if calls["n"] == 1:
            return real_gai("127.0.0.1", port_, *args, **kwargs)
        return real_gai("169.254.169.254", port_, *args, **kwargs)

    try:
        resp = safe_request(
            "POST",
            f"http://rebind.test:{port}/hook",
            body=b"hello",
            headers={"Content-Type": "text/plain"},
            timeout=5,
            allow_private=True,
            _getaddrinfo=counting_gai,
        )
        assert resp.status == 200
        assert calls["n"] == 1  # exactly one resolution: no TOCTOU window
        assert received["body"] == b"hello"
        assert received["host"] == f"rebind.test:{port}"
    finally:
        server.shutdown()


def test_safe_request_enforces_overall_deadline_on_slow_body():
    import time

    class SlowHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            try:
                for _ in range(10):
                    self.wfile.write(b"x" * 1024)
                    self.wfile.flush()
                    time.sleep(0.6)
            except (BrokenPipeError, ConnectionResetError):
                pass

    server = _serve(SlowHandler)
    port = server.server_address[1]
    try:
        start = time.monotonic()
        with pytest.raises((TimeoutError, OSError)):
            safe_request(
                "GET",
                f"http://127.0.0.1:{port}/slow",
                timeout=5,
                deadline_seconds=1.2,
                allow_private=True,
            )
        assert time.monotonic() - start < 3.0  # deadline held, not the 6s trickle
    finally:
        server.shutdown()


def test_safe_request_bounds_response_body():
    class BigHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            payload = b"x" * 300_000
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = _serve(BigHandler)
    port = server.server_address[1]
    try:
        resp = safe_request("GET", f"http://127.0.0.1:{port}/big", timeout=10, allow_private=True)
        assert resp.status == 200
        assert len(resp.body) <= 65_536
    finally:
        server.shutdown()


def test_safe_request_rejects_oversized_headers():
    class BigHeaderHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_response(200)
            self.send_header("X-Pad", "a" * 80_000)
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"ok")

    server = _serve(BigHeaderHandler)
    port = server.server_address[1]
    try:
        with pytest.raises((ValueError, OSError)):
            safe_request("GET", f"http://127.0.0.1:{port}/h", timeout=10, allow_private=True)
    finally:
        server.shutdown()


def test_dns_resolution_timeout_bounds_caller():
    """A wedged resolver cannot suspend the caller past the deadline."""
    import time

    def stuck_gai(host, port, *args, **kwargs):
        time.sleep(5)
        return socket.getaddrinfo("127.0.0.1", port, *args, **kwargs)

    start = time.monotonic()
    with pytest.raises(TimeoutError):
        safe_request(
            "GET",
            "http://slow-dns.example/hook",
            timeout=5,
            deadline_seconds=0.6,
            allow_private=True,
            _getaddrinfo=stuck_gai,
        )
    assert time.monotonic() - start < 2.5


def test_allowlist_permits_only_listed_private_hosts():
    # Exact allowlist entry (by IP literal) permits a loopback destination.
    assert url_block_reason("http://127.0.0.1:9000/hook", allow_hosts=frozenset({"127.0.0.1"})) is None
    # A different loopback destination without an entry stays blocked.
    assert url_block_reason("http://127.0.0.1:9000/hook") is not None
    # Hostname allowlist entry permits its private resolution; the port
    # restriction is lifted only for allowlisted hosts.
    assert (
        url_block_reason(
            "http://10.0.0.5:8080/hook", allow_private=False, allow_hosts=frozenset({"10.0.0.5"})
        )
        is None
    )
    # Metadata/link-local stay blocked even when allowlisted by IP.
    assert (
        url_block_reason(
            "http://169.254.169.254/latest", allow_private=True, allow_hosts=frozenset({"169.254.169.254"})
        )
        is not None
    )


def test_safe_request_never_follows_redirects():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_response(302)
            self.send_header("Location", "http://169.254.169.254/latest/meta-data")
            self.send_header("Content-Length", "0")
            self.end_headers()

    server = _serve(Handler)
    port = server.server_address[1]
    try:
        resp = safe_request("GET", f"http://127.0.0.1:{port}/redir", timeout=5, allow_private=True)
        assert resp.status == 302  # returned as-is, not followed to metadata IP
    finally:
        server.shutdown()


def test_safe_request_blocks_metadata_without_connecting():
    with pytest.raises(ValueError):
        safe_request("GET", "http://169.254.169.254/latest/meta-data", timeout=2, allow_private=True)


def _make_tls_server():
    """Local HTTPS server with a CA-signed cert for 'localhost'."""
    import datetime as _dt

    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import NameOID

    ca_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    ca_name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Test CA")])
    ca_cert = (
        x509.CertificateBuilder()
        .subject_name(ca_name)
        .issuer_name(ca_name)
        .public_key(ca_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(_dt.datetime.now(_dt.UTC) - _dt.timedelta(days=1))
        .not_valid_after(_dt.datetime.now(_dt.UTC) + _dt.timedelta(days=30))
        .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
        .add_extension(
            x509.KeyUsage(
                digital_signature=False,
                content_commitment=False,
                key_encipherment=False,
                data_encipherment=False,
                key_agreement=False,
                key_cert_sign=True,
                crl_sign=False,
                encipher_only=False,
                decipher_only=False,
            ),
            critical=True,
        )
        .sign(ca_key, hashes.SHA256())
    )
    leaf_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    leaf_cert = (
        x509.CertificateBuilder()
        .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "localhost")]))
        .issuer_name(ca_name)
        .public_key(leaf_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(_dt.datetime.now(_dt.UTC) - _dt.timedelta(days=1))
        .not_valid_after(_dt.datetime.now(_dt.UTC) + _dt.timedelta(days=30))
        .add_extension(x509.SubjectAlternativeName([x509.DNSName("localhost")]), critical=False)
        .sign(ca_key, hashes.SHA256())
    )

    import tempfile
    from pathlib import Path

    tmp = Path(tempfile.mkdtemp())
    cert_path = tmp / "leaf.pem"
    key_path = tmp / "leaf-key.pem"
    ca_path = tmp / "ca.pem"
    cert_path.write_bytes(leaf_cert.public_bytes(serialization.Encoding.PEM))
    key_path.write_bytes(
        leaf_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    ca_path.write_bytes(ca_cert.public_bytes(serialization.Encoding.PEM))

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            payload = b"secure-ok"
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(str(cert_path), str(key_path))
    server.socket = ctx.wrap_socket(server.socket, server_side=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    client_ctx = ssl.create_default_context(cafile=str(ca_path))
    return server, client_ctx


def test_safe_request_pinned_ip_preserves_tls_hostname_verification():
    server, client_ctx = _make_tls_server()
    port = server.server_address[1]
    try:
        seen_hosts = []

        def gai(host, p, *a, **kw):
            seen_hosts.append(host)
            return socket.getaddrinfo("127.0.0.1", p, *a, **kw)

        resp = safe_request(
            "GET",
            f"https://localhost:{port}/secure",
            timeout=5,
            allow_private=True,
            ssl_context=client_ctx,
            _getaddrinfo=gai,
        )
        assert resp.status == 200
        assert resp.body == b"secure-ok"
        assert seen_hosts == ["localhost"]  # SNI/verification used the hostname, not the IP
    finally:
        server.shutdown()
```

## tests/unit/test_integrations.py

```py
import sys
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "examples"))

from integrations import CarrierClient, StripePaymentClient, WarehouseClient  # noqa: E402

from latch.domain import PermanentError, TransientError  # noqa: E402


def _client(handler):
    return httpx.MockTransport(handler)


@pytest.mark.asyncio
async def test_stripe_charge_sends_idempotency_and_auth():
    seen = {}

    def handler(request):
        seen["auth"] = request.headers.get("Authorization")
        seen["idem"] = request.headers.get("Idempotency-Key")
        seen["body"] = request.content.decode()
        return httpx.Response(200, json={"id": "ch_123", "status": "succeeded"})

    client = StripePaymentClient("https://api.stripe.com", "sk_test_x", transport=_client(handler))
    result = await client.charge(amount_cents=25999, currency="usd", idempotency_key="run-1:charge")
    assert result == {
        "charge_id": "ch_123",
        "status": "succeeded",
        "amount_cents": 25999,
        "currency": "USD",
    }
    assert seen["auth"] == "Bearer sk_test_x"
    assert seen["idem"] == "run-1:charge"
    assert "amount=25999" in seen["body"] and "currency=usd" in seen["body"]


@pytest.mark.asyncio
async def test_stripe_declined_is_permanent_5xx_is_transient():
    declined = StripePaymentClient(
        "https://api.stripe.com",
        "sk",
        transport=_client(lambda r: httpx.Response(402, json={"error": {"code": "card_declined"}})),
    )
    with pytest.raises(PermanentError):
        await declined.charge(amount_cents=100, currency="usd", idempotency_key="k1")

    down = StripePaymentClient(
        "https://api.stripe.com",
        "sk",
        transport=_client(lambda r: httpx.Response(503, text="down")),
    )
    with pytest.raises(TransientError):
        await down.charge(amount_cents=100, currency="usd", idempotency_key="k2")


@pytest.mark.asyncio
async def test_warehouse_reserve_and_stock():
    def handler(request):
        if request.url.path == "/reservations":
            return httpx.Response(201, json={"reservation_id": "RSV-9", "warehouse": "W2"})
        return httpx.Response(200, json={"available": True})

    client = WarehouseClient("https://warehouse.example", "key", transport=_client(handler))
    assert await client.check_stock("KB-78") is True
    out = await client.reserve(order_id="1001", items=[{"sku": "KB-78", "qty": 1}])
    assert out["reservation_id"] == "RSV-9" and out["order_id"] == "1001"


@pytest.mark.asyncio
async def test_carrier_shipment():
    client = CarrierClient(
        "https://carrier.example",
        "key",
        transport=_client(lambda r: httpx.Response(201, json={"tracking_code": "TRK-1", "carrier": "UPS"})),
    )
    out = await client.create_shipment(order_id="1001", parcel_id="P-1")
    assert out == {"tracking_code": "TRK-1", "carrier": "UPS"}
```

## tests/unit/test_versions.py

```py
"""Version metadata must agree everywhere (single source: pyproject)."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_versions_agree_everywhere():
    pyproject_version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "version"
    ]
    ts_version = json.loads((ROOT / "sdk" / "typescript" / "package.json").read_text(encoding="utf-8"))[
        "version"
    ]

    from latch import __version__ as latch_version
    from latch_sdk import __version__ as sdk_version

    assert latch_version == pyproject_version
    assert sdk_version == pyproject_version
    assert ts_version == pyproject_version
```

## THREAT_MODEL.md

```markdown
# Latch Threat Model

## Assets

Tenant workflow definitions and run payloads; credentials (passwords, session
tokens, API keys); execution integrity (no lost/duplicated/corrupted state);
availability of API, workers, and PostgreSQL.

## Actors

External unauthenticated attacker; authenticated low-privilege tenant user
(viewer/operator); malicious or buggy tenant workload (activity payloads);
compromised worker host; malicious insider with DB read access.

## Trust boundaries

1. Internet → reverse proxy/TLS → API (all input untrusted).
2. API → PostgreSQL (SQLAlchemy parameterized; DB credentials secret).
3. Worker → PostgreSQL (workers are trusted code; handlers are deployed by
   the operating team — definitions can never inject code).
4. Browser → API (HttpOnly session cookie + CSRF double-submit header;
   bearer tokens exist only for machine clients and are never stored in
   browser storage or returned to browser login responses).

## Threats and mitigations

| Threat | Mitigation |
|---|---|
| Credential stuffing / password guessing | PBKDF2 600k, generic 401s, DB-backed rate limiting, TLS at proxy |
| Session hijack persistence after password change | Change-password revokes all other sessions of the user |
| Schedule abuse (runaway cron spawning runs) | Cron expressions strictly validated; schedules are tenant-scoped, operator-only to create; firing is idempotent per slot and bounded by definition timeouts/attempt caps |
| Unauthorized signal injection | Signal endpoint requires operator role + tenant ownership of the run; only parked `WAITING_SIGNAL` activities can receive signals |
| Webhook forgery / SSRF / DNS rebinding | Global webhook URL is deployment env; tenant notification targets are admin-only. All outbound deliveries use a pinned-IP connector: one resolution, every IP validated (metadata/link-local always blocked; private only with explicit opt-in), TLS SNI + hostname verification preserved, no redirect following, bounded responses. Deliveries are HMAC-SHA256 signed when a secret is set (rotation: first secret signs); envelopes carry a stable event `id` + `timestamp` so receivers can deduplicate (at-least-once) |
| CSRF on cookie-authenticated mutations | Double-submit `X-CSRF-Token` bound to the session (403 without it), `SameSite=Lax` by default, Bearer/machine flows exempt by design (no ambient credentials) |
| OIDC account takeover via email matching | Identity resolution by `(issuer, subject)` only — email strings never link accounts; ID tokens verified against JWKS (iss/aud/exp/nonce/azp), PKCE S256 + one-time state |
| Destructive retention purge | Admin-only, tenant-scoped, terminal runs only, explicit day bound (1..3650); worker-side purge only when `LATCH_RETENTION_DAYS` is deliberately set |
| Token theft (plaintext at rest) | Only hashes stored; API keys shown once; revocation |
| Cross-tenant access (IDOR) | Tenant-scoped queries everywhere; 404 for foreign IDs; adversarial tests |
| Privilege escalation (viewer→operator) | Server-side role checks on all mutations; tests |
| SQL injection | Parameterized ORM queries; no raw user SQL |
| Malicious workflow definitions (cycles, huge payloads) | Structural validation, size caps, bounded activities/timeouts/attempts |
| Resource exhaustion (flood runs/claims) | Rate limiting, payload caps, bounded worker concurrency, per-tenant concurrency cap, connection pool bounds |
| Stale/compromised worker overwriting state | Leases + monotonically increasing fencing tokens checked on every write; DB-time lease checks |
| Duplicate submissions causing double effects | Idempotency keys with DB uniqueness; at-least-once documented — handlers must be idempotent for external effects |
| Secrets in logs | Structured-log redaction of sensitive keys; event payload redaction |
| Dependency compromise | Pinned dependencies, lockfile for web, pip-audit & CI scanning steps |
| DB unavailable / split-brain workers | PostgreSQL is the single source of truth; SKIP LOCKED claiming; reconciler recovery |

## Residual risks

- A compromised **worker host** can execute registered handlers with their
  ambient credentials; isolate workers and scope handler credentials minimally.
- **DB administrators** can read all payloads; treat DB access as production
  admin access, encrypt backups, and audit it.
- Rate limiting is database-backed by default (shared across replicas) and
  fails open if the limiter table is unreachable; still enforce limits at
  the edge for defense in depth.
- No exactly-once guarantee for external side effects is possible in general;
  idempotency on the handler side is the control.
```

## web/.env.example

```example
VITE_API_URL=http://localhost:8000
```

## web/index.html

```html
<!doctype html>
<html lang="en" data-theme="light">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Latch — Workflow Operations</title>
    <script>
      try {
        var t = localStorage.getItem("latch_theme");
        if (t === "light" || t === "dark") document.documentElement.dataset.theme = t;
      } catch (e) {}
    </script>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

## web/package.json

```json
{
  "name": "latch-web",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview",
    "typecheck": "tsc -b"
  },
  "dependencies": {
    "react": "18.3.1",
    "react-dom": "18.3.1",
    "react-router-dom": "6.28.0"
  },
  "devDependencies": {
    "@types/react": "18.3.12",
    "@types/react-dom": "18.3.1",
    "@vitejs/plugin-react": "4.3.4",
    "typescript": "5.7.2",
    "vite": "6.0.3"
  }
}
```

## web/src/api.ts

```ts
import type {
  ApiKey,
  Definition,
  Me,
  OutboxRow,
  Paged,
  QueueHealth,
  Run,
  RunEvent,
  Schedule,
  Usage,
  User,
  Worker,
} from "./types";

const ENV_BASE: string =
  (import.meta.env.VITE_API_URL as string | undefined) ?? "http://localhost:8000";
// Use the page's own hostname for the API origin so the session cookie is
// same-site (localhost page -> localhost API, 127.0.0.1 page -> 127.0.0.1 API).
const BASE: string = ENV_BASE.replace("://localhost", `://${window.location.hostname}`);

/**
 * Browser authentication is cookie-based: the server sets an HttpOnly
 * `latch_session` cookie at login; this module never stores bearer tokens
 * in web storage. Mutating requests echo the readable `latch_csrf` cookie
 * as X-CSRF-Token (double-submit pattern enforced server-side).
 */
function csrfTokenFromCookie(): string | null {
  const match = document.cookie.match(/(?:^|;\s*)latch_csrf=([^;]*)/);
  return match ? decodeURIComponent(match[1]) : null;
}

export class ApiError extends Error {
  status: number;
  code: string;
  details: unknown;
  constructor(status: number, code: string, message: string, details: unknown) {
    super(message);
    this.status = status;
    this.code = code;
    this.details = details;
  }
}

async function request<T>(method: string, path: string, body?: unknown): Promise<T> {
  const headers: Record<string, string> = {};
  if (method !== "GET" && method !== "HEAD") {
    const csrf = csrfTokenFromCookie();
    if (csrf) headers["X-CSRF-Token"] = csrf;
  }
  if (body !== undefined) headers["Content-Type"] = "application/json";
  let resp: Response;
  try {
    resp = await fetch(`${BASE}${path}`, {
      method,
      headers,
      credentials: "include", // send the HttpOnly session cookie
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
  } catch {
    throw new ApiError(0, "NETWORK_ERROR", `Cannot reach the Latch API at ${BASE}. Is the server running?`, null);
  }
  if (resp.status === 204) return undefined as T;
  const data: unknown = await resp.json().catch(() => ({}));
  if (!resp.ok) {
    const err = (data as { error?: { code?: string; message?: string; details?: unknown } }).error;
    if (resp.status === 401 && !path.includes("/auth/") && window.location.pathname !== "/login") {
      // Preserve ?tenant= deep-links through the hard redirect as well.
      const tenant = new URLSearchParams(window.location.search).get("tenant");
      window.location.replace(tenant ? `/login?tenant=${encodeURIComponent(tenant)}` : "/login");
    }
    throw new ApiError(resp.status, err?.code ?? "HTTP_ERROR", err?.message ?? resp.statusText, err?.details ?? null);
  }
  return data as T;
}

interface AuthResponse {
  tenant: Me["tenant"];
  user: User;
  access_token: string;
  token_type: string;
}

export const api = {
  base: BASE,
  healthLive: () => request<{ status: string }>("GET", "/health/live"),
  healthReady: () => request<{ status: string; database?: string }>("GET", "/health/ready"),
  bootstrap: (b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) =>
    request<AuthResponse>("POST", "/api/v1/auth/bootstrap", b),
  login: (b: { tenant_slug: string; email: string; password: string }) =>
    request<AuthResponse>("POST", "/api/v1/auth/login", b),
  logout: () => request<void>("POST", "/api/v1/auth/logout"),
  changePassword: (current: string, next: string) =>
    request<{ ok: boolean }>("POST", "/api/v1/auth/change-password", {
      current_password: current,
      new_password: next,
    }),
  me: () => request<Me>("GET", "/api/v1/me"),

  listUsers: (limit = 50, offset = 0) =>
    request<Paged<User>>("GET", `/api/v1/users?limit=${limit}&offset=${offset}`),
  createUser: (b: { email: string; password: string; role: string }) =>
    request<User>("POST", "/api/v1/users", b),

  listApiKeys: (limit = 50, offset = 0) =>
    request<Paged<ApiKey>>("GET", `/api/v1/api-keys?limit=${limit}&offset=${offset}`),
  createApiKey: (b: { name: string; role: string; expires_days?: number }) =>
    request<ApiKey>("POST", "/api/v1/api-keys", b),
  revokeApiKey: (id: string) => request<void>("DELETE", `/api/v1/api-keys/${id}`),

  listDefinitions: (workflowId: string | null, limit = 50, offset = 0) => {
    const q = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (workflowId) q.set("workflow_id", workflowId);
    return request<Paged<Definition>>("GET", `/api/v1/workflow-definitions?${q}`);
  },
  getDefinition: (id: string) => request<Definition>("GET", `/api/v1/workflow-definitions/${id}`),
  createDefinition: (b: unknown) => request<Definition>("POST", "/api/v1/workflow-definitions", b),

  listRuns: (status: string | null, workflowId: string | null, limit = 50, offset = 0) => {
    const q = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (status) q.set("status", status);
    if (workflowId) q.set("workflow_id", workflowId);
    return request<Paged<Run>>("GET", `/api/v1/runs?${q}`);
  },
  getRun: (id: string) => request<Run>("GET", `/api/v1/runs/${id}`),
  startRun: (b: { workflow_id: string; version?: number; input?: Record<string, unknown>; idempotency_key?: string }) =>
    request<Run>("POST", "/api/v1/runs", b),
  cancelRun: (id: string) => request<Run>("POST", `/api/v1/runs/${id}/cancel`),
  retryRun: (id: string) => request<Run>("POST", `/api/v1/runs/${id}/retry`),
  runEvents: (id: string, limit = 100, offset = 0) =>
    request<Paged<RunEvent>>("GET", `/api/v1/runs/${id}/events?limit=${limit}&offset=${offset}`),
  signalRun: (id: string, signal: string | null, payload: Record<string, unknown>) =>
    request<Run>("POST", `/api/v1/runs/${id}/signal`, {
      ...(signal ? { signal } : {}),
      payload,
    }),

  listSchedules: (limit = 50, offset = 0) =>
    request<Paged<Schedule>>("GET", `/api/v1/schedules?limit=${limit}&offset=${offset}`),
  createSchedule: (b: { workflow_id: string; cron: string; version?: number; input?: Record<string, unknown> }) =>
    request<Schedule>("POST", "/api/v1/schedules", b),
  setScheduleEnabled: (id: string, enabled: boolean) =>
    request<Schedule>("PATCH", `/api/v1/schedules/${id}`, { enabled }),
  deleteSchedule: (id: string) => request<void>("DELETE", `/api/v1/schedules/${id}`),
  runRetention: (days: number) =>
    request<{ deleted_runs: number; retention_days: number }>("POST", "/api/v1/admin/retention/run", { days }),
  rollbackWorkflow: (workflowId: string, version: number) =>
    request<Definition>("POST", `/api/v1/workflows/${workflowId}/rollback`, { version }),
  setQuotas: (b: { max_runs_per_day?: number; max_active_runs?: number }) =>
    request<{ tenant_slug: string; max_runs_per_day: number; max_active_runs: number }>(
      "PATCH",
      "/api/v1/tenants/me/quotas",
      b,
    ),

  listWorkers: (limit = 50, offset = 0) =>
    request<Paged<Worker>>("GET", `/api/v1/workers?limit=${limit}&offset=${offset}`),
  queueHealth: () => request<QueueHealth>("GET", "/api/v1/queue/health"),
  deadLetter: (limit = 50, offset = 0) =>
    request<Paged<import("./types").Activity>>("GET", `/api/v1/queue/dead-letter?limit=${limit}&offset=${offset}`),
  usage: () => request<Usage>("GET", "/api/v1/tenants/me/usage"),
  outbox: (status: string | null, limit = 50, offset = 0) => {
    const q = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (status) q.set("status", status);
    return request<Paged<OutboxRow>>("GET", `/api/v1/outbox?${q}`);
  },
  settings: () => request<Record<string, unknown>>("GET", "/api/v1/settings"),
  metrics: () => request<Record<string, unknown>>("GET", "/api/v1/metrics"),

  oidcConfigured: () => request<{ enabled: boolean }>("GET", "/api/v1/auth/oidc/configured"),
  oidcLoginUrl: (tenantSlug: string) =>
    `${BASE}/api/v1/auth/oidc/login?tenant_slug=${encodeURIComponent(tenantSlug)}`,
  mfaSetup: () => request<{ secret: string; otpauth_uri: string }>("POST", "/api/v1/auth/mfa/setup"),
  mfaConfirm: (code: string) => request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/confirm", { code }),
  mfaDisable: (password: string) => request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/disable", { password }),
  mfaVerify: (ticket: string, code: string) =>
    request<AuthResponse>("POST", "/api/v1/auth/mfa/verify", { ticket, code }),
  requestPasswordReset: (tenantSlug: string, email: string) =>
    request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/request", {
      tenant_slug: tenantSlug,
      email,
    }),
  confirmPasswordReset: (token: string, newPassword: string) =>
    request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/confirm", {
      token,
      new_password: newPassword,
    }),

  pendingSignals: (limit = 50, offset = 0) =>
    request<Paged<import("./types").Activity>>("GET", `/api/v1/signals/pending?limit=${limit}&offset=${offset}`),
  deliverSignal: (activityPk: string, payload: Record<string, unknown>) =>
    request<Run>("POST", `/api/v1/signals/activities/${activityPk}/deliver`, { payload }),

  listPlatformTenants: () => request<Paged<import("./types").TenantSummary>>("GET", "/api/v1/platform/tenants"),
  createPlatformTenant: (b: { name: string; slug: string; admin_email: string; admin_password: string }) =>
    request<import("./types").TenantSummary>("POST", "/api/v1/platform/tenants", b),
  setTenantSuspended: (id: string, suspended: boolean) =>
    request<import("./types").TenantSummary>("PATCH", `/api/v1/platform/tenants/${id}`, { suspended }),
  setPlatformQuotas: (id: string, b: { max_runs_per_day?: number; max_active_runs?: number }) =>
    request<import("./types").TenantSummary>("PATCH", `/api/v1/platform/tenants/${id}/quotas`, b),

  listNotifications: (limit = 50, offset = 0) =>
    request<Paged<import("./types").NotificationChannel>>("GET", `/api/v1/notifications?limit=${limit}&offset=${offset}`),
  createNotification: (b: { name: string; kind: string; target: string; secret?: string; events: string[] }) =>
    request<import("./types").NotificationChannel>("POST", "/api/v1/notifications", b),
  deleteNotification: (id: string) => request<void>("DELETE", `/api/v1/notifications/${id}`),
};
```

## web/src/App.tsx

```tsx
import type { ReactNode } from "react";
import { Navigate, Route, Routes, useLocation } from "react-router-dom";
import { useAuth } from "./auth";
import { Layout, Spinner } from "./components";
import LoginPage from "./pages/Login";
import ResetPasswordPage from "./pages/ResetPassword";
import OverviewPage from "./pages/Overview";
import DefinitionsPage from "./pages/Definitions";
import RunsPage from "./pages/Runs";
import SchedulesPage from "./pages/Schedules";
import ApprovalsPage from "./pages/Approvals";
import PlatformPage from "./pages/Platform";
import RunDetailPage from "./pages/RunDetail";
import { DeadLetterPage, QueuePage, WorkersPage } from "./pages/Ops";
import { CredentialsPage, HealthPage, SettingsPage } from "./pages/Admin";

function RequireAuth({ children }: { children: ReactNode }) {
  const { me, loading } = useAuth();
  const location = useLocation();
  if (loading) return <Spinner label="Restoring your session…" />;
  if (!me) {
    // Preserve ?tenant= deep-links (e.g. /?tenant=demo) through the redirect.
    const tenant = new URLSearchParams(location.search).get("tenant");
    const to = tenant ? `/login?tenant=${encodeURIComponent(tenant)}` : "/login";
    return <Navigate to={to} replace />;
  }
  return <>{children}</>;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/reset-password" element={<ResetPasswordPage />} />
      <Route
        element={
          <RequireAuth>
            <Layout />
          </RequireAuth>
        }
      >
        <Route index element={<OverviewPage />} />
        <Route path="definitions" element={<DefinitionsPage />} />
        <Route path="runs" element={<RunsPage />} />
        <Route path="runs/:id" element={<RunDetailPage />} />
        <Route path="schedules" element={<SchedulesPage />} />
        <Route path="approvals" element={<ApprovalsPage />} />
        <Route path="platform" element={<PlatformPage />} />
        <Route path="workers" element={<WorkersPage />} />
        <Route path="queue" element={<QueuePage />} />
        <Route path="dead-letter" element={<DeadLetterPage />} />
        <Route path="credentials" element={<CredentialsPage />} />
        <Route path="health" element={<HealthPage />} />
        <Route path="settings" element={<SettingsPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
```

## web/src/auth.tsx

```tsx
import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from "react";
import { api } from "./api";
import type { Me } from "./types";

interface AuthState {
  me: Me | null;
  loading: boolean;
  login: (
    tenantSlug: string,
    email: string,
    password: string,
  ) => Promise<{ mfaTicket: string } | null>;
  bootstrap: (b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) => Promise<void>;
  logout: () => Promise<void>;
  refresh: () => Promise<void>;
}

const Ctx = createContext<AuthState | null>(null);

/**
 * Browser auth is server-managed: the API sets an HttpOnly session cookie
 * at login. This module never sees or stores a bearer token — identity
 * comes from `GET /me` with the cookie attached by the browser.
 */
export function AuthProvider({ children }: { children: ReactNode }) {
  const [me, setMe] = useState<Me | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  const refresh = useCallback(async () => {
    try {
      const data = await api.me();
      setMe(data);
    } catch {
      setMe(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refresh();
  }, [refresh]);

  const login = useCallback(async (tenantSlug: string, email: string, password: string) => {
    const resp = (await api.login({ tenant_slug: tenantSlug, email, password })) as {
      access_token?: string;
      mfa_required?: boolean;
      mfa_ticket?: string;
      tenant?: Me["tenant"];
      user?: Me["user"];
    };
    if (resp.mfa_required && resp.mfa_ticket) {
      return { mfaTicket: resp.mfa_ticket };
    }
    if (!resp.tenant || !resp.user) {
      throw new Error("Unexpected login response");
    }
    setMe({ tenant: resp.tenant, user: resp.user });
    return null;
  }, []);

  const bootstrap = useCallback(async (b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) => {
    const resp = await api.bootstrap(b);
    setMe({ tenant: resp.tenant, user: resp.user });
  }, []);

  const logout = useCallback(async () => {
    try {
      await api.logout();
    } catch {
      /* local state is cleared regardless */
    }
    setMe(null);
  }, []);

  return <Ctx.Provider value={{ me, loading, login, bootstrap, logout, refresh }}>{children}</Ctx.Provider>;
}

export function useAuth(): AuthState {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}

export function useRole(): { role: string; isAdmin: boolean; canOperate: boolean } {
  const { me } = useAuth();
  const role = me?.user.role ?? "viewer";
  return { role, isAdmin: role === "admin", canOperate: role === "admin" || role === "operator" };
}
```

## web/src/components.tsx

```tsx
import { useEffect, useState, type ComponentType, type FormEvent, type ReactNode } from "react";
import { Link, NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "./auth";
import { api, ApiError } from "./api";
import {
  IconAlert,
  IconCheck,
  IconChevronLeft,
  IconChevronRight,
  IconClock,
  IconDashboard,
  IconKey,
  IconLayers,
  IconLogo,
  IconLogout,
  IconMonitor,
  IconMoon,
  IconPlay,
  IconPulse,
  IconSearch,
  IconSettings,
  IconSun,
  IconWorkflow,
} from "./icons";
import type { QueueHealth } from "./types";

export function usePolling(fn: () => void, ms: number, enabled = true) {
  useEffect(() => {
    if (!enabled) return;
    fn();
    const id = setInterval(fn, ms);
    return () => clearInterval(id);
  }, [enabled, ms]); // eslint-disable-line react-hooks/exhaustive-deps
}

export function StatusBadge({ status }: { status: string }) {
  const cls = `badge badge-${status.toLowerCase()}`;
  return <span className={cls}>{status}</span>;
}

export function Spinner({ label = "Loading…" }: { label?: string }) {
  return (
    <div className="state-box" role="status" aria-live="polite">
      <span className="spinner" aria-hidden="true" />
      <span>{label}</span>
    </div>
  );
}

export function ErrorState({ error, onRetry }: { error: unknown; onRetry?: () => void }) {
  const is403 = error instanceof ApiError && error.status === 403;
  const title = is403 ? "Permission denied" : "Something went wrong";
  const message =
    error instanceof ApiError
      ? `${error.message} (${error.code}${error.status ? `, HTTP ${error.status}` : ""})`
      : "An unexpected error occurred.";
  return (
    <div className="state-box error" role="alert">
      <strong>{title}</strong>
      <span>{message}</span>
      {onRetry && (
        <button type="button" className="btn btn-secondary" onClick={onRetry}>
          Retry
        </button>
      )}
    </div>
  );
}

export function EmptyState({ message }: { message: string }) {
  return (
    <div className="state-box" role="status">
      <span>{message}</span>
    </div>
  );
}

export function JsonView({ value }: { value: unknown }) {
  if (value === null || value === undefined) return <span className="muted">—</span>;
  return <pre className="json-view">{JSON.stringify(value, null, 2)}</pre>;
}

export function fmtDate(iso: string | null | undefined): string {
  if (!iso) return "—";
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso : d.toLocaleString();
}

export function Pager({
  total,
  limit,
  offset,
  onChange,
}: {
  total: number;
  limit: number;
  offset: number;
  onChange: (offset: number) => void;
}) {
  const page = Math.floor(offset / limit) + 1;
  const pages = Math.max(1, Math.ceil(total / limit));
  const from = total === 0 ? 0 : offset + 1;
  const to = Math.min(offset + limit, total);
  const windowPages: number[] = [];
  const start = Math.max(1, Math.min(page - 2, pages - 4));
  for (let p = start; p <= Math.min(pages, start + 4); p++) windowPages.push(p);
  return (
    <div className="pager">
      <span className="pager-info">
        Showing data {from} to {to} of {total.toLocaleString()} entries
      </span>
      <button
        type="button"
        className="pager-btn"
        aria-label="Previous page"
        disabled={offset <= 0}
        onClick={() => onChange(offset - limit)}
      >
        <IconChevronLeft size={15} />
      </button>
      {windowPages.map((p) => (
        <button
          key={p}
          type="button"
          className={`pager-btn${p === page ? " current" : ""}`}
          aria-label={`Page ${p}`}
          aria-current={p === page ? "page" : undefined}
          onClick={() => onChange((p - 1) * limit)}
        >
          {p}
        </button>
      ))}
      {pages > start + 4 && <span className="pager-ellipsis">…</span>}
      <button
        type="button"
        className="pager-btn"
        aria-label="Next page"
        disabled={offset + limit >= total}
        onClick={() => onChange(offset + limit)}
      >
        <IconChevronRight size={15} />
      </button>
    </div>
  );
}

export function Modal({ title, onClose, children }: { title: string; onClose: () => void; children: ReactNode }) {
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("keydown", handler);
    return () => document.removeEventListener("keydown", handler);
  }, [onClose]);
  return (
    <div className="modal-backdrop" role="presentation" onClick={onClose}>
      <div
        className="modal"
        role="dialog"
        aria-modal="true"
        aria-label={title}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="modal-header">
          <h2>{title}</h2>
          <button type="button" className="btn btn-ghost" onClick={onClose} aria-label="Close dialog">
            ×
          </button>
        </div>
        {children}
      </div>
    </div>
  );
}

export function Field({ label, children }: { label: string; children: ReactNode }) {
  return (
    <label className="field">
      <span>{label}</span>
      {children}
    </label>
  );
}

const NAV: { to: string; label: string; end: boolean; Icon: ComponentType<{ size?: number }> }[] = [
  { to: "/", label: "Overview", end: true, Icon: IconDashboard },
  { to: "/definitions", label: "Workflow definitions", end: false, Icon: IconWorkflow },
  { to: "/runs", label: "Runs", end: false, Icon: IconPlay },
  { to: "/schedules", label: "Schedules", end: false, Icon: IconClock },
  { to: "/approvals", label: "Approvals", end: false, Icon: IconCheck },
  { to: "/workers", label: "Workers", end: false, Icon: IconMonitor },
  { to: "/queue", label: "Queues & retries", end: false, Icon: IconLayers },
  { to: "/dead-letter", label: "Dead letter", end: false, Icon: IconAlert },
  { to: "/credentials", label: "Credentials", end: false, Icon: IconKey },
  { to: "/health", label: "System health", end: false, Icon: IconPulse },
  { to: "/settings", label: "Settings", end: false, Icon: IconSettings },
];

export function Layout() {
  const { me, logout } = useAuth();
  const navigate = useNavigate();
  const stored = (() => {
    try {
      return localStorage.getItem("latch_theme");
    } catch {
      return null;
    }
  })();
  const [theme, setTheme] = useState<string>(stored === "dark" ? "dark" : "light");
  const [queue, setQueue] = useState<QueueHealth | null>(null);
  const [pendingCount, setPendingCount] = useState(0);
  const [search, setSearch] = useState("");

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem("latch_theme", theme);
    } catch {
      /* ignore */
    }
  }, [theme]);

  useEffect(() => {
    let alive = true;
    const load = () => {
      api.queueHealth().then((q) => { if (alive) setQueue(q); }).catch(() => undefined);
      api.pendingSignals(1, 0).then((p) => { if (alive) setPendingCount(p.total); }).catch(() => undefined);
    };
    load();
    const id = setInterval(load, 15000);
    return () => { alive = false; clearInterval(id); };
  }, []);

  const onLogout = async () => {
    await logout();
    navigate("/login");
  };

  const onSearch = (e: FormEvent) => {
    e.preventDefault();
    const q = search.trim();
    navigate(q ? `/runs?workflow=${encodeURIComponent(q)}` : "/runs");
  };

  const greetingName = me?.tenant.name ?? me?.user.email?.split("@")[0] ?? "";
  const initials = (me?.tenant.name ?? "L").split(/\s+/).map((w) => w[0]).slice(0, 2).join("").toUpperCase();

  return (
    <div className="shell">
      <a className="skip-link" href="#main">
        Skip to content
      </a>
      <aside className="sidebar">
        <div className="brand">
          <IconLogo size={27} />
          <span className="brand-name">Latch</span>
          <span className="brand-version">v1.0</span>
        </div>
        <nav aria-label="Primary">
          {NAV.map(({ to, label, end, Icon }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) => `nav-link${isActive ? " active" : ""}`}
            >
              <span className="nav-icon"><Icon size={19} /></span>
              <span>{label}</span>
              {label === "Approvals" && pendingCount > 0 && (
                <span className="nav-count" aria-label={`${pendingCount} awaiting approval`}>{pendingCount}</span>
              )}
              <span className="nav-chevron"><IconChevronRight size={15} /></span>
            </NavLink>
          ))}
          {me?.user.is_platform_admin && (
            <NavLink
              to="/platform"
              className={({ isActive }) => `nav-link${isActive ? " active" : ""}`}
            >
              <span className="nav-icon"><IconSettings size={19} /></span>
              <span>Platform tenants</span>
              <span className="nav-chevron"><IconChevronRight size={15} /></span>
            </NavLink>
          )}
        </nav>

        <div className="sidebar-card">
          <div className="sidebar-card-title">Queue health</div>
          <div className="sidebar-card-sub">
            {queue
              ? `${queue.ready} ready · ${queue.running} running · ${queue.dead_letter} dead-letter`
              : "Loading live queue counts…"}
          </div>
          <Link to="/queue" className="sidebar-card-btn">View queue</Link>
        </div>

        <div className="profile">
          <span className="avatar" aria-hidden="true">{initials}</span>
          <span>
            <span className="profile-name">{me?.tenant.name ?? ""}</span>
            <br />
            <span className="profile-role">{me?.user.role ?? ""} · {me?.tenant.slug ?? ""}</span>
          </span>
          <button
            type="button"
            className="profile-signout"
            onClick={() => void onLogout()}
            aria-label="Sign out"
            title="Sign out"
          >
            <IconLogout size={18} />
          </button>
        </div>
        <div className="theme-row">
          <button
            type="button"
            className="theme-btn"
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            aria-label={`Switch to ${theme === "dark" ? "light" : "dark"} theme`}
          >
            {theme === "dark" ? <IconSun size={15} /> : <IconMoon size={15} />}
            {theme === "dark" ? "Light" : "Dark"}
          </button>
        </div>
      </aside>
      <main id="main" className="main" tabIndex={-1}>
        <div className="topbar">
          <p className="greeting">Hello, {greetingName}</p>
          <form className="topbar-search" onSubmit={onSearch} role="search">
            <IconSearch size={16} />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search workflows…"
              aria-label="Search workflows"
            />
          </form>
          <button
            type="button"
            className="topbar-icon-btn"
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            aria-label={`Switch to ${theme === "dark" ? "light" : "dark"} theme`}
          >
            {theme === "dark" ? <IconSun size={17} /> : <IconMoon size={17} />}
          </button>
        </div>
        <Outlet />
      </main>
    </div>
  );
}

export function ConfirmButton({
  label,
  confirmLabel,
  onConfirm,
  className = "btn btn-danger",
}: {
  label: string;
  confirmLabel: string;
  onConfirm: () => void;
  className?: string;
}) {
  const [confirming, setConfirming] = useState(false);
  if (!confirming) {
    return (
      <button type="button" className={className} onClick={() => setConfirming(true)}>
        {label}
      </button>
    );
  }
  return (
    <span className="confirm-inline">
      <button type="button" className={className} onClick={onConfirm}>
        {confirmLabel}
      </button>
      <button type="button" className="btn btn-ghost" onClick={() => setConfirming(false)}>
        Cancel
      </button>
    </span>
  );
}
```

## web/src/icons.tsx

```tsx
import type { ReactNode } from "react";

function Svg({ children, size = 20 }: { children: ReactNode; size?: number }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
    >
      {children}
    </svg>
  );
}

export function IconLogo({ size = 26 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" aria-hidden="true" focusable="false">
      <path
        d="M12 2.5 20.5 7.3v9.4L12 21.5 3.5 16.7V7.3L12 2.5Z"
        stroke="currentColor"
        strokeWidth="1.9"
        strokeLinejoin="round"
      />
      <path d="M12 8.2 15.8 10.4v3.5L12 16.1l-3.8-2.2v-3.5L12 8.2Z" fill="currentColor" opacity="0.85" />
    </svg>
  );
}

export const IconDashboard = (p: { size?: number }) => (
  <Svg {...p}>
    <rect x="3.5" y="3.5" width="7" height="7" rx="1.8" />
    <rect x="13.5" y="3.5" width="7" height="7" rx="1.8" />
    <rect x="3.5" y="13.5" width="7" height="7" rx="1.8" />
    <rect x="13.5" y="13.5" width="7" height="7" rx="1.8" />
  </Svg>
);

export const IconWorkflow = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 2.8 21 7.6v8.8l-9 4.8-9-4.8V7.6l9-4.8Z" />
    <path d="M3.2 7.6 12 12l8.8-4.4" />
    <path d="M12 12v9" />
  </Svg>
);

export const IconPlay = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="8.6" />
    <path d="M10.2 8.8 15.6 12l-5.4 3.2V8.8Z" fill="currentColor" stroke="none" />
  </Svg>
);

export const IconMonitor = (p: { size?: number }) => (
  <Svg {...p}>
    <rect x="3" y="4" width="18" height="12" rx="2" />
    <path d="M8.5 20.5h7M12 16v4.5" />
  </Svg>
);

export const IconLayers = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 3l9 5-9 5-9-5 9-5Z" />
    <path d="M3.5 12.5 12 17l8.5-4.5" />
    <path d="M3.5 16.8 12 21l8.5-4.2" />
  </Svg>
);

export const IconAlert = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M10.7 4.2 2.9 17.6A2.2 2.2 0 0 0 4.8 20.8h14.4a2.2 2.2 0 0 0 1.9-3.2L13.3 4.2a1.8 1.8 0 0 0-2.6 0Z" />
    <path d="M12 10v4.4M12 17.4h.01" />
  </Svg>
);

export const IconKey = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="8" cy="15.5" r="4.5" />
    <path d="m11.2 12.3 8.3-8.3M16 7l3 3M13.5 9.5l2 2" />
  </Svg>
);

export const IconPulse = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M2.5 12h4l2.7 7 4-14 2.8 7h5.5" />
  </Svg>
);

export const IconSettings = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M4 7h9M17 7h3M4 17h3M11 17h9M4 12h2M10 12h10" />
    <circle cx="15" cy="7" r="2.2" />
    <circle cx="9" cy="17" r="2.2" />
    <circle cx="8" cy="12" r="2.2" />
  </Svg>
);

export const IconChevronRight = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="m9 5 7 7-7 7" />
  </Svg>
);

export const IconChevronLeft = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="m15 5-7 7 7 7" />
  </Svg>
);

export const IconSearch = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="11" cy="11" r="7" />
    <path d="m20.5 20.5-4.6-4.6" />
  </Svg>
);

export const IconArrowUp = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 19V5M5.5 11.5 12 5l6.5 6.5" />
  </Svg>
);

export const IconArrowDown = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 5v14M18.5 12.5 12 19l-6.5-6.5" />
  </Svg>
);

export const IconUsers = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="9" cy="8.2" r="3.4" />
    <path d="M3 20c.5-3.4 2.9-5.4 6-5.4s5.5 2 6 5.4" />
    <path d="M15.6 5.3a3.4 3.4 0 0 1 0 5.9M17.8 14.9c1.9.8 3.1 2.5 3.4 5" />
  </Svg>
);

export const IconRun = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M6 4.5v15l13-7.5-13-7.5Z" fill="currentColor" stroke="none" opacity="0.9" />
  </Svg>
);

export const IconMoon = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M20.5 13.2A8.6 8.6 0 1 1 10.8 3.5a7 7 0 0 0 9.7 9.7Z" />
  </Svg>
);

export const IconSun = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="4" />
    <path d="M12 2.5v2M12 19.5v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2.5 12h2M19.5 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
  </Svg>
);

export const IconCheck = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="8.6" />
    <path d="m8.3 12.4 2.5 2.5 5-5.2" />
  </Svg>
);

export const IconClock = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="8.6" />
    <path d="M12 7.5V12l3 2" />
  </Svg>
);

export const IconLogout = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M9 21H6.5A2.5 2.5 0 0 1 4 18.5v-13A2.5 2.5 0 0 1 6.5 3H9" />
    <path d="m15 16 4-4-4-4M19 12H9.5M9.5 12 12 9.5M9.5 12 12 14.5" opacity="0" />
    <path d="m16 16 4-4-4-4M20 12H10" />
  </Svg>
);
```

## web/src/main.tsx

```tsx
import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import App from "./App";
import { AuthProvider } from "./auth";
import "./styles.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <BrowserRouter>
      <AuthProvider>
        <App />
      </AuthProvider>
    </BrowserRouter>
  </React.StrictMode>,
);
```

## web/src/pages/Admin.tsx

```tsx
import { useCallback, useState, type FormEvent } from "react";
import { api, ApiError } from "../api";
import { useAuth, useRole } from "../auth";
import { ConfirmButton, EmptyState, ErrorState, Field, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import type { ApiKey, User } from "../types";

export function CredentialsPage() {
  const { isAdmin } = useRole();
  const [keys, setKeys] = useState<ApiKey[] | null>(null);
  const [users, setUsers] = useState<User[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [newSecret, setNewSecret] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);

  const [keyName, setKeyName] = useState("");
  const [keyRole, setKeyRole] = useState("operator");
  const [userEmail, setUserEmail] = useState("");
  const [userPassword, setUserPassword] = useState("");
  const [userRole, setUserRole] = useState("viewer");
  const [formError, setFormError] = useState<string | null>(null);

  const load = useCallback(() => {
    if (!isAdmin) return;
    Promise.all([api.listApiKeys(50, 0), api.listUsers(50, 0)])
      .then(([k, u]) => { setKeys(k.items); setUsers(u.items); setError(null); })
      .catch(setError);
  }, [isAdmin]);
  usePolling(load, 15000, isAdmin);

  if (!isAdmin) {
    return (
      <div>
        <h1>Credentials</h1>
        <div className="state-box" role="alert">
          <strong>Admin role required</strong>
          <span>API keys and users are managed by tenant administrators. Your role: read-only for this page.</span>
        </div>
      </div>
    );
  }

  const createKey = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    try {
      const created = await api.createApiKey({ name: keyName.trim(), role: keyRole });
      setNewSecret(created.api_key ?? null);
      setCopied(false);
      setKeyName("");
      setNotice("API key created. Copy it now — it is shown only once.");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    }
  };

  const createUser = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    try {
      await api.createUser({ email: userEmail.trim(), password: userPassword, role: userRole });
      setUserEmail(""); setUserPassword("");
      setNotice("User created.");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    }
  };

  const copySecret = async () => {
    if (!newSecret) return;
    try {
      await navigator.clipboard.writeText(newSecret);
      setCopied(true);
    } catch {
      setCopied(false);
    }
  };

  return (
    <div>
      <h1>Credentials</h1>
      <p className="subtitle">API keys are hashed at rest and shown once. Revoking takes effect immediately.</p>
      {notice && <div className="banner" role="status">{notice}</div>}
      {formError && <p className="form-error" role="alert">{formError}</p>}
      {newSecret && (
        <div className="panel" role="alert">
          <strong>New API key — copy it now, it will not be shown again:</strong>
          <div className="row" style={{ marginTop: 10 }}>
            <span className="secret-box mono" style={{ flex: 1 }}>{newSecret}</span>
            <button type="button" className="btn btn-secondary" onClick={() => void copySecret()}>
              {copied ? "Copied" : "Copy"}
            </button>
            <button type="button" className="btn btn-ghost" onClick={() => setNewSecret(null)}>Dismiss</button>
          </div>
        </div>
      )}

      <form className="panel" onSubmit={createKey}>
        <h2>Create API key</h2>
        <div className="form-grid">
          <Field label="Name">
            <input required value={keyName} onChange={(e) => setKeyName(e.target.value)} placeholder="e.g. billing-service" />
          </Field>
          <Field label="Role">
            <select value={keyRole} onChange={(e) => setKeyRole(e.target.value)}>
              <option value="operator">operator</option>
              <option value="viewer">viewer</option>
              <option value="admin">admin</option>
            </select>
          </Field>
        </div>
        <button type="submit" className="btn">Create key</button>
      </form>

      {error && !keys ? (
        <ErrorState error={error} onRetry={load} />
      ) : !keys ? (
        <Spinner label="Loading credentials…" />
      ) : keys.length === 0 ? (
        <EmptyState message="No API keys yet." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Name</th><th>Prefix</th><th>Role</th><th>Created</th><th>Last used</th><th>Status</th><th>Actions</th></tr></thead>
            <tbody>
              {keys.map((k) => (
                <tr key={k.id}>
                  <td><strong>{k.name}</strong></td>
                  <td className="mono">latch_{k.prefix}_…</td>
                  <td>{k.role}</td>
                  <td>{fmtDate(k.created_at)}</td>
                  <td>{fmtDate(k.last_used_at)}</td>
                  <td><StatusBadge status={k.revoked ? "REVOKED" : "ACTIVE"} /></td>
                  <td>
                    {!k.revoked && (
                      <ConfirmButton
                        label="Revoke"
                        confirmLabel="Confirm revoke"
                        onConfirm={() => {
                          api.revokeApiKey(k.id).then(load).catch((err: unknown) =>
                            setFormError(err instanceof ApiError ? err.message : "Revoke failed."));
                        }}
                      />
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <h2 className="section-title">Users</h2>
      <form className="panel" onSubmit={createUser}>
        <h2>Create user</h2>
        <div className="form-grid">
          <Field label="Email">
            <input required type="email" value={userEmail} onChange={(e) => setUserEmail(e.target.value)} />
          </Field>
          <Field label="Password">
            <input required type="password" minLength={8} value={userPassword} onChange={(e) => setUserPassword(e.target.value)} autoComplete="new-password" />
          </Field>
          <Field label="Role">
            <select value={userRole} onChange={(e) => setUserRole(e.target.value)}>
              <option value="viewer">viewer</option>
              <option value="operator">operator</option>
              <option value="admin">admin</option>
            </select>
          </Field>
        </div>
        <button type="submit" className="btn">Create user</button>
      </form>
      {!users ? (
        <Spinner label="Loading users…" />
      ) : users.length === 0 ? (
        <EmptyState message="No users." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Email</th><th>Role</th><th>Active</th><th>Created</th></tr></thead>
            <tbody>
              {users.map((u) => (
                <tr key={u.id}>
                  <td>{u.email}</td>
                  <td>{u.role}</td>
                  <td>{u.is_active === false ? "No" : "Yes"}</td>
                  <td>{fmtDate(u.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export function HealthPage() {
  const [live, setLive] = useState<unknown>(null);
  const [ready, setReady] = useState<unknown>(null);
  const [metrics, setMetrics] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState<unknown>(null);

  const load = useCallback(() => {
    Promise.allSettled([api.healthLive(), api.healthReady(), api.metrics()]).then(([l, r, m]) => {
      setLive(l.status === "fulfilled" ? l.value : { status: "unreachable" });
      setReady(r.status === "fulfilled" ? r.value : { status: "unreachable" });
      if (m.status === "fulfilled") setMetrics(m.value);
      else setError(m.reason);
    });
  }, []);
  usePolling(load, 10000);

  const describe = (v: unknown): string => {
    if (v && typeof v === "object") return JSON.stringify(v);
    return String(v ?? "—");
  };

  return (
    <div>
      <h1>System health</h1>
      <p className="subtitle">Liveness, readiness (database), and live queue metrics for your tenant.</p>
      <div className="grid-cards">
        <div className="card">
          <div className="stat-label">Liveness</div>
          <div className="mono" style={{ marginTop: 6 }}>{describe(live)}</div>
        </div>
        <div className="card">
          <div className="stat-label">Readiness / database</div>
          <div className="mono" style={{ marginTop: 6 }}>{describe(ready)}</div>
        </div>
      </div>
      <h2 className="section-title">Metrics (tenant-scoped)</h2>
      {error && !metrics ? (
        <ErrorState error={error} onRetry={load} />
      ) : !metrics ? (
        <Spinner label="Loading metrics…" />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Metric</th><th>Value</th></tr></thead>
            <tbody>
              {Object.entries(metrics).map(([k, v]) => (
                <tr key={k}>
                  <td className="mono">{k}</td>
                  <td className="mono">{typeof v === "object" ? JSON.stringify(v) : String(v)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export function SettingsPage() {
  const { me } = useAuth();
  const { isAdmin } = useRole();
  const [settings, setSettings] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState<unknown>(null);

  const [currentPw, setCurrentPw] = useState("");
  const [newPw, setNewPw] = useState("");
  const [confirmPw, setConfirmPw] = useState("");
  const [pwBusy, setPwBusy] = useState(false);
  const [pwMsg, setPwMsg] = useState<string | null>(null);
  const [pwError, setPwError] = useState<string | null>(null);

  const [retentionDays, setRetentionDays] = useState("30");
  const [retBusy, setRetBusy] = useState(false);
  const [retMsg, setRetMsg] = useState<string | null>(null);

  const load = useCallback(() => {
    api.settings().then((s) => { setSettings(s); setError(null); }).catch(setError);
  }, []);
  usePolling(load, 30000);

  const onChangePassword = async (e: FormEvent) => {
    e.preventDefault();
    setPwMsg(null);
    setPwError(null);
    if (newPw !== confirmPw) {
      setPwError("New password and confirmation do not match.");
      return;
    }
    setPwBusy(true);
    try {
      await api.changePassword(currentPw, newPw);
      setPwMsg("Password updated. Other sessions were signed out.");
      setCurrentPw(""); setNewPw(""); setConfirmPw("");
    } catch (err) {
      setPwError(err instanceof ApiError ? `${err.message} (${err.code})` : "Password change failed.");
    } finally {
      setPwBusy(false);
    }
  };

  const onRunRetention = async (e: FormEvent) => {
    e.preventDefault();
    setRetMsg(null);
    setRetBusy(true);
    try {
      const result = await api.runRetention(Number(retentionDays));
      setRetMsg(`Deleted ${result.deleted_runs} terminal run(s) older than ${result.retention_days} day(s).`);
    } catch (err) {
      setRetMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Retention run failed.");
    } finally {
      setRetBusy(false);
    }
  };

  return (
    <div>
      <h1>Settings</h1>
      <p className="subtitle">Runtime configuration is environment-managed (12-factor). Values below are read-only.</p>

      <form className="panel" onSubmit={onChangePassword}>
        <h2>Change password</h2>
        {pwMsg && <div className="banner" role="status">{pwMsg}</div>}
        {pwError && <p className="form-error" role="alert">{pwError}</p>}
        <div className="form-grid">
          <Field label="Current password">
            <input required type="password" value={currentPw} onChange={(e) => setCurrentPw(e.target.value)} autoComplete="current-password" />
          </Field>
          <Field label="New password">
            <input required type="password" minLength={8} value={newPw} onChange={(e) => setNewPw(e.target.value)} autoComplete="new-password" />
          </Field>
          <Field label="Confirm new password">
            <input required type="password" minLength={8} value={confirmPw} onChange={(e) => setConfirmPw(e.target.value)} autoComplete="new-password" />
          </Field>
        </div>
        <button type="submit" className="btn" disabled={pwBusy}>
          {pwBusy ? "Updating…" : "Update password"}
        </button>
        <p className="muted small" style={{ marginBottom: 0 }}>
          Your other sessions are signed out when the password changes.
        </p>
      </form>

      {isAdmin && <QuotasPanel />}

      {isAdmin && (
        <form className="panel" onSubmit={onRunRetention}>
          <h2>Retention cleanup</h2>
          <p className="muted small" style={{ marginTop: 0 }}>
            Delete this tenant&apos;s terminal runs (completed / failed / cancelled / timed-out) older than the
            given number of days, together with their activities, events and outbox rows. This cannot be undone.
          </p>
          {retMsg && <div className="banner" role="status">{retMsg}</div>}
          <div className="form-grid">
            <Field label="Retention window (days)">
              <input required type="number" min={1} max={3650} value={retentionDays} onChange={(e) => setRetentionDays(e.target.value)} />
            </Field>
          </div>
          <button type="submit" className="btn btn-danger" disabled={retBusy}>
            {retBusy ? "Running…" : "Run cleanup now"}
          </button>
        </form>
      )}
      {error && !settings ? (
        <ErrorState error={error} onRetry={load} />
      ) : !settings ? (
        <Spinner label="Loading settings…" />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Setting</th><th>Value</th></tr></thead>
            <tbody>
              {Object.entries(settings).map(([k, v]) => (
                <tr key={k}>
                  <td className="mono">{k}</td>
                  <td className="mono">{String(v)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      <MfaPanel />
      {isAdmin && <NotificationsPanel />}

      <div className="panel">
        <h2>Session</h2>
        <dl className="kv-grid">
          <div><dt>Tenant</dt><dd>{me?.tenant.name} ({me?.tenant.slug})</dd></div>
          <div><dt>Signed in as</dt><dd>{me?.user.email} — {me?.user.role}</dd></div>
          <div><dt>API base</dt><dd className="mono">{api.base}</dd></div>
        </dl>
        <p className="muted small" style={{ marginBottom: 0 }}>
          To change lease, heartbeat, concurrency, CORS, or rate-limit settings, update the
          environment variables documented in <code>.env.example</code> and restart the API/workers.
        </p>
      </div>
    </div>
  );
}

function QuotasPanel() {
  const [perDay, setPerDay] = useState<string>("");
  const [active, setActive] = useState<string>("");
  const [usageLine, setUsageLine] = useState<string | null>(null);
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(() => {
    api.usage()
      .then((u) => {
        if (u.quotas) {
          setPerDay(String(u.quotas.max_runs_per_day));
          setActive(String(u.quotas.max_active_runs));
          setUsageLine(
            `Today: ${u.quotas.runs_today} run(s) started · ${u.quotas.active_runs} currently active`,
          );
        }
      })
      .catch(() => undefined);
  }, []);
  usePolling(load, 30000);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      const r = await api.setQuotas({
        max_runs_per_day: Number(perDay) || 0,
        max_active_runs: Number(active) || 0,
      });
      setMsg(`Quotas saved: at most ${r.max_runs_per_day || "∞"} run(s)/day and ${r.max_active_runs || "∞"} active run(s).`);
      load();
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Save failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <form className="panel" onSubmit={submit}>
      <h2>Usage limits (quotas)</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        Protect this tenant from runaway automation. Exceeding a limit returns HTTP 429
        when starting runs. <strong>0 = no limit.</strong>
        {usageLine ? <> {usageLine}.</> : null}
      </p>
      {msg && <div className="banner" role="status">{msg}</div>}
      <div className="form-grid">
        <Field label="Max runs per day (0 = unlimited)">
          <input type="number" min={0} value={perDay} onChange={(e) => setPerDay(e.target.value)} />
        </Field>
        <Field label="Max active runs at once (0 = unlimited)">
          <input type="number" min={0} value={active} onChange={(e) => setActive(e.target.value)} />
        </Field>
      </div>
      <button type="submit" className="btn" disabled={busy}>
        {busy ? "Saving…" : "Save limits"}
      </button>
    </form>
  );
}

function MfaPanel() {
  const [setup, setSetup] = useState<{ secret: string; otpauth_uri: string } | null>(null);
  const [code, setCode] = useState("");
  const [disablePassword, setDisablePassword] = useState("");
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const startSetup = async () => {
    setMsg(null);
    setBusy(true);
    try {
      const s = await api.mfaSetup();
      setSetup(s);
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Setup failed.");
    } finally {
      setBusy(false);
    }
  };

  const confirm = async (e: FormEvent) => {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      await api.mfaConfirm(code.trim());
      setMsg("Two-factor authentication is enabled. You'll be asked for a code at every sign-in.");
      setSetup(null);
      setCode("");
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Confirmation failed.");
    } finally {
      setBusy(false);
    }
  };

  const disable = async (e: FormEvent) => {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      await api.mfaDisable(disablePassword);
      setMsg("Two-factor authentication disabled.");
      setDisablePassword("");
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Disable failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel">
      <h2>Two-factor authentication (authenticator app)</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        Adds a 6-digit code from your authenticator app (Google/Microsoft Authenticator, 1Password…)
        after your password at sign-in.
      </p>
      {msg && <div className="banner" role="status">{msg}</div>}
      {!setup ? (
        <button type="button" className="btn btn-secondary" onClick={() => void startSetup()} disabled={busy}>
          {busy ? "Preparing…" : "Set up authenticator"}
        </button>
      ) : (
        <form onSubmit={confirm}>
          <Field label="Manual secret key (enter this in your authenticator app)">
            <input readOnly value={setup.secret} className="mono" onFocus={(e) => e.target.select()} />
          </Field>
          <Field label="Or paste this setup link">
            <input readOnly value={setup.otpauth_uri} className="mono" onFocus={(e) => e.target.select()} />
          </Field>
          <Field label="Enter the 6-digit code to enable">
            <input required inputMode="numeric" value={code} onChange={(e) => setCode(e.target.value)} placeholder="123456" />
          </Field>
          <button type="submit" className="btn" disabled={busy}>
            {busy ? "Enabling…" : "Enable two-factor"}
          </button>
        </form>
      )}
      <form onSubmit={disable} style={{ marginTop: 18 }}>
        <Field label="Turn off (confirm with your password)">
          <input type="password" value={disablePassword} onChange={(e) => setDisablePassword(e.target.value)} autoComplete="current-password" />
        </Field>
        <button type="submit" className="btn btn-ghost" disabled={busy || !disablePassword}>
          Disable two-factor
        </button>
      </form>
    </div>
  );
}

function NotificationsPanel() {
  const [items, setItems] = useState<import("../types").NotificationChannel[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [name, setName] = useState("");
  const [kind, setKind] = useState("webhook");
  const [target, setTarget] = useState("");
  const [secret, setSecret] = useState("");
  const [eventsText, setEventsText] = useState("run.completed,run.failed");
  const [formError, setFormError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(() => {
    api.listNotifications(50, 0)
      .then((p) => { setItems(p.items); setError(null); })
      .catch(setError);
  }, []);
  usePolling(load, 20000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setBusy(true);
    try {
      await api.createNotification({
        name: name.trim(),
        kind,
        target: target.trim(),
        ...(secret.trim() ? { secret: secret.trim() } : {}),
        events: eventsText.split(",").map((s) => s.trim()).filter(Boolean),
      });
      setName(""); setTarget(""); setSecret("");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel">
      <h2>Completion notifications</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        Get told when runs finish: POST to a webhook, ping a Slack channel, or receive an email.
        Events like <code>run.completed</code>, <code>run.failed</code>, <code>activity.completed</code> —
        empty list means all events.
      </p>
      {formError && <p className="form-error" role="alert">{formError}</p>}
      <form onSubmit={onCreate}>
        <div className="form-grid">
          <Field label="Name">
            <input required value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g. Ops Slack" />
          </Field>
          <Field label="Channel type">
            <select value={kind} onChange={(e) => setKind(e.target.value)}>
              <option value="webhook">Webhook (HTTP POST)</option>
              <option value="slack">Slack (incoming webhook)</option>
              <option value="email">Email</option>
            </select>
          </Field>
          <Field label={kind === "email" ? "Email address" : "Webhook URL"}>
            <input required value={target} onChange={(e) => setTarget(e.target.value)} placeholder={kind === "email" ? "ops@company.com" : "https://hooks.example.com/…"} />
          </Field>
          <Field label="Signing secret (webhook only, optional)">
            <input value={secret} onChange={(e) => setSecret(e.target.value)} placeholder="shared secret" />
          </Field>
          <Field label="Events (comma-separated, empty = all)">
            <input value={eventsText} onChange={(e) => setEventsText(e.target.value)} className="mono" />
          </Field>
        </div>
        <button type="submit" className="btn" disabled={busy}>
          {busy ? "Adding…" : "Add channel"}
        </button>
      </form>
      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading channels…" />
      ) : items.length === 0 ? (
        <p className="muted small">No notification channels yet.</p>
      ) : (
        <div className="table-wrap" style={{ marginTop: 14 }}>
          <table className="table">
            <thead><tr><th>Name</th><th>Type</th><th>Target</th><th>Events</th><th>Actions</th></tr></thead>
            <tbody>
              {items.map((c) => (
                <tr key={c.id}>
                  <td><strong>{c.name}</strong></td>
                  <td><StatusBadge status={c.kind.toUpperCase()} /></td>
                  <td className="mono small">{c.target}{c.has_secret ? " (signed)" : ""}</td>
                  <td className="mono small">{c.events.length ? c.events.join(", ") : "all"}</td>
                  <td>
                    <ConfirmButton
                      label="Delete"
                      confirmLabel="Confirm delete"
                      className="btn btn-danger btn-sm"
                      onConfirm={() => { void api.deleteNotification(c.id).then(load); }}
                    />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
```

## web/src/pages/Approvals.tsx

```tsx
import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { EmptyState, ErrorState, fmtDate, Spinner, usePolling } from "../components";
import type { Activity } from "../types";

export default function ApprovalsPage() {
  const { canOperate } = useRole();
  const [items, setItems] = useState<Activity[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [busyId, setBusyId] = useState<string | null>(null);

  const load = useCallback(() => {
    api.pendingSignals(50, 0)
      .then((p) => { setItems(p.items); setError(null); })
      .catch(setError);
  }, []);

  usePolling(load, 5000);

  const deliver = async (activity: Activity, decision: "approved" | "rejected") => {
    setActionError(null);
    setBusyId(activity.id);
    try {
      await api.deliverSignal(activity.id, { decision });
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Delivery failed.");
    } finally {
      setBusyId(null);
    }
  };

  return (
    <div>
      <h1>Approvals</h1>
      <p className="subtitle">Runs paused waiting for a signal. Approve to resume them, or reject to hand the decision to the workflow.</p>
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading waiting runs…" />
      ) : items.length === 0 ? (
        <EmptyState message="Nothing is waiting right now. Runs with a wait_signal step will appear here until someone responds." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead>
              <tr><th>Workflow</th><th>Waiting step</th><th>Signal</th><th>Waiting since</th><th>Deadline</th><th>Run</th><th>Decision</th></tr>
            </thead>
            <tbody>
              {items.map((a) => (
                <tr key={a.id}>
                  <td><strong>{a.workflow_id ?? "—"}</strong></td>
                  <td>{a.activity_id}<div className="muted small">{a.type}</div></td>
                  <td className="mono">{a.signal ?? "—"}</td>
                  <td>{fmtDate(a.updated_at)}</td>
                  <td>{a.signal_deadline_at ? fmtDate(a.signal_deadline_at) : <span className="muted">No deadline</span>}</td>
                  <td>
                    {a.run_id ? (
                      <Link to={`/runs/${a.run_id}`} className="mono">{a.run_id.slice(0, 8)}…</Link>
                    ) : (
                      "—"
                    )}
                  </td>
                  <td>
                    {canOperate ? (
                      <span className="row">
                        <button
                          type="button"
                          className="btn btn-sm"
                          disabled={busyId === a.id}
                          onClick={() => void deliver(a, "approved")}
                        >
                          Approve
                        </button>
                        <button
                          type="button"
                          className="btn btn-danger btn-sm"
                          disabled={busyId === a.id}
                          onClick={() => void deliver(a, "rejected")}
                        >
                          Reject
                        </button>
                      </span>
                    ) : (
                      <span className="muted small">Read-only</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
```

## web/src/pages/Definitions.tsx

```tsx
import { useCallback, useEffect, useMemo, useRef, useState, type FormEvent, type PointerEvent } from "react";
import { useNavigate } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import {
  ConfirmButton,
  EmptyState,
  ErrorState,
  Field,
  fmtDate,
  JsonView,
  Modal,
  Pager,
  Spinner,
  usePolling,
} from "../components";
import type { Definition } from "../types";
import { WorkflowCanvas, type Row } from "./workflow-canvas";

/* ------------------------------------------------------------------ */
/* Visual canvas builder                                              */
/* ------------------------------------------------------------------ */


let rowSeq = 0;
function newRow(partial: Partial<Row> = {}): Row {
  rowSeq += 1;
  return {
    key: rowSeq,
    id: partial.id ?? `step${rowSeq}`,
    type: partial.type ?? "echo",
    dependsOn: partial.dependsOn ?? [],
    timeout: partial.timeout ?? "60",
    maxAttempts: partial.maxAttempts ?? "3",
    inputJson: partial.inputJson ?? "{}",
    x: partial.x ?? 24,
    y: partial.y ?? 24,
  };
}


const HANDLER_HINTS: [string, string][] = [
  ["echo", "Copy the input back (demo)"],
  ["upper", "Shout the text (uppercase)"],
  ["sleep", "Wait some seconds"],
  ["flaky", "Demo: fails N times, then succeeds"],
  ["noop", "Do nothing, succeed"],
  ["wait_signal", "Pause until someone sends a signal"],
  ["greet", "Say hello"],
];

interface Template {
  name: string;
  workflowId: string;
  workflowName: string;
  rows: Partial<Row>[];
}

const TEMPLATES: Template[] = [
  {
    name: "Hello world",
    workflowId: "hello",
    workflowName: "Hello workflow",
    rows: [
      { id: "greet", type: "echo", inputJson: '{"text": "hello"}' },
      { id: "shout", type: "upper", inputJson: '{"text": "hello"}', dependsOn: ["greet"] },
    ],
  },
  {
    name: "Order fulfilment",
    workflowId: "order-fulfilment",
    workflowName: "Order fulfilment",
    rows: [
      { id: "validate", type: "echo", inputJson: '{"order": "1001"}' },
      { id: "charge", type: "flaky", inputJson: '{"fail_times": 1}', dependsOn: ["validate"], maxAttempts: "3" },
      { id: "ship", type: "sleep", inputJson: '{"seconds": 1}', dependsOn: ["charge"] },
    ],
  },
  {
    name: "Approval flow",
    workflowId: "approval-flow",
    workflowName: "Approval flow",
    rows: [
      { id: "approval", type: "wait_signal", inputJson: '{"signal": "approval"}' },
      { id: "done", type: "upper", inputJson: '{"text": "approved"}', dependsOn: ["approval"] },
    ],
  },
];

function validateRows(rows: Row[]): string[] {
  const errors: string[] = [];
  const ids = rows.map((r) => r.id.trim());
  if (rows.length === 0) errors.push("Add at least one step.");
  const seen = new Set<string>();
  for (const [i, id] of ids.entries()) {
    if (!id) errors.push(`Step ${i + 1} needs a name.`);
    else if (seen.has(id)) errors.push(`Duplicate step name: ${id}`);
    seen.add(id);
  }
  for (const row of rows) {
    if (!row.type.trim()) errors.push(`Step "${row.id || "?"}" needs a task type.`);
    for (const dep of row.dependsOn) {
      if (!seen.has(dep)) errors.push(`Step "${row.id}" runs after unknown step "${dep}".`);
      if (dep === row.id) errors.push(`Step "${row.id}" cannot run after itself.`);
    }
    try {
      const parsed: unknown = JSON.parse(row.inputJson || "{}");
      if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
        errors.push(`Step "${row.id}" input must be a JSON object.`);
      }
    } catch {
      errors.push(`Step "${row.id}" input is not valid JSON.`);
    }
  }
  const indegree = new Map<string, number>(ids.map((id) => [id, 0]));
  const outgoing = new Map<string, string[]>(ids.map((id) => [id, []]));
  for (const row of rows) {
    for (const dep of row.dependsOn) {
      if (outgoing.has(dep) && indegree.has(row.id)) {
        outgoing.get(dep)!.push(row.id);
        indegree.set(row.id, (indegree.get(row.id) ?? 0) + 1);
      }
    }
  }
  const queue = [...indegree.entries()].filter(([, d]) => d === 0).map(([id]) => id);
  let visited = 0;
  while (queue.length) {
    const node = queue.pop()!;
    visited += 1;
    for (const nxt of outgoing.get(node) ?? []) {
      const d = (indegree.get(nxt) ?? 0) - 1;
      indegree.set(nxt, d);
      if (d === 0) queue.push(nxt);
    }
  }
  if (visited < ids.length) errors.push("The steps form a cycle — check the connections.");
  return errors;
}

function autoLayout(rows: Row[]): Row[] {
  const byId = new Map(rows.map((r) => [r.id.trim(), r]));
  const levelOf = new Map<string, number>();
  const compute = (id: string, guard: Set<string>): number => {
    if (levelOf.has(id)) return levelOf.get(id)!;
    if (guard.has(id)) return 0;
    guard.add(id);
    let lvl = 0;
    for (const dep of byId.get(id)?.dependsOn ?? []) {
      if (byId.has(dep)) lvl = Math.max(lvl, compute(dep, guard) + 1);
    }
    guard.delete(id);
    levelOf.set(id, lvl);
    return lvl;
  };
  for (const r of rows) compute(r.id.trim(), new Set());
  const perLevel = new Map<number, number>();
  return rows.map((r) => {
    const lvl = levelOf.get(r.id.trim()) ?? 0;
    const idx = perLevel.get(lvl) ?? 0;
    perLevel.set(lvl, idx + 1);
    return { ...r, x: 24 + lvl * 220, y: 24 + idx * 110 };
  });
}

/* ------------------------------------------------------------------ */
/* Page                                                               */
/* ------------------------------------------------------------------ */

export default function DefinitionsPage() {
  const { canOperate } = useRole();
  const navigate = useNavigate();
  const [items, setItems] = useState<Definition[] | null>(null);
  const [total, setTotal] = useState(0);
  const [limit] = useState(20);
  const [offset, setOffset] = useState(0);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);

  const [workflowId, setWorkflowId] = useState("");
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [overallTimeout, setOverallTimeout] = useState("");
  const [rows, setRows] = useState<Row[]>(() => autoLayout(TEMPLATES[0].rows.map((r) => newRow(r))));
  const [selectedKey, setSelectedKey] = useState<number | null>(null);
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);

  const [viewing, setViewing] = useState<Definition | null>(null);
  const [starting, setStarting] = useState<Definition | null>(null);
  const [compareIds, setCompareIds] = useState<string[]>([]);

  const load = useCallback(() => {
    api.listDefinitions(null, limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset]);

  usePolling(load, 15000);

  const rowErrors = useMemo(() => validateRows(rows), [rows]);
  const selected = rows.find((r) => r.key === selectedKey) ?? rows[0] ?? null;

  const updateRow = (key: number, patch: Partial<Row>) => {
    setRows((rs) => rs.map((r) => (r.key === key ? { ...r, ...patch } : r)));
  };

  const applyTemplate = (t: Template) => {
    setWorkflowId(t.workflowId);
    setName(t.workflowName);
    const laid = autoLayout(t.rows.map((r) => newRow(r)));
    setRows(laid);
    setSelectedKey(laid[0]?.key ?? null);
    setFormError(null);
  };

  const addStep = () => {
    const r = newRow({ x: 24 + (rows.length % 4) * 190, y: 24 + (rows.length % 3) * 96 });
    setRows((rs) => [...rs, r]);
    setSelectedKey(r.key);
  };

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    if (rowErrors.length) {
      setFormError(rowErrors[0]);
      return;
    }
    const activities = rows.map((r) => ({
      id: r.id.trim(),
      type: r.type.trim(),
      depends_on: r.dependsOn,
      input: JSON.parse(r.inputJson || "{}") as Record<string, unknown>,
      timeout_seconds: Number(r.timeout) || 60,
      max_attempts: Number(r.maxAttempts) || 3,
    }));
    setCreating(true);
    try {
      const body: Record<string, unknown> = {
        workflow_id: workflowId.trim(),
        name: name.trim(),
        activities,
      };
      if (description.trim()) body.description = description.trim();
      if (overallTimeout.trim()) body.timeout_seconds = Number(overallTimeout);
      const created = await api.createDefinition(body);
      setNotice(`Created ${created.workflow_id} v${created.version}.`);
      setWorkflowId(""); setName(""); setDescription(""); setOverallTimeout("");
      setOffset(0);
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

  const onRollback = async (d: Definition) => {
    setNotice(null);
    setError(null);
    try {
      const created = await api.rollbackWorkflow(d.workflow_id, d.version);
      setNotice(`Rolled back ${d.workflow_id} to v${d.version} — published as new v${created.version}.`);
      setOffset(0);
      load();
    } catch (err) {
      setError(err instanceof ApiError ? err : new Error("Rollback failed."));
    }
  };

  const toggleCompare = (id: string) => {
    setCompareIds((ids) => {
      if (ids.includes(id)) return ids.filter((x) => x !== id);
      return [...ids.slice(-1), id];
    });
  };

  const comparePair = useMemo(() => {
    if (compareIds.length !== 2 || !items) return null;
    const a = items.find((d) => d.id === compareIds[0]);
    const b = items.find((d) => d.id === compareIds[1]);
    return a && b ? [a, b] as const : null;
  }, [compareIds, items]);

  const latestVersionByWorkflow = useMemo(() => {
    const map = new Map<string, number>();
    for (const d of items ?? []) {
      map.set(d.workflow_id, Math.max(map.get(d.workflow_id) ?? 0, d.version));
    }
    return map;
  }, [items]);

  return (
    <div>
      <h1>Workflow definitions</h1>
      <p className="subtitle">Build a workflow on the canvas — drag steps to arrange them, drag from a step’s right dot to another step to connect them. Publishing a new version never changes runs that already started.</p>
      {notice && <div className="banner" role="status">{notice}<button type="button" className="btn btn-ghost btn-sm" onClick={() => setNotice(null)}>Dismiss</button></div>}

      {canOperate && (
        <form className="panel" onSubmit={onCreate}>
          <div className="row" style={{ marginBottom: 12 }}>
            <h2 style={{ margin: 0 }}>Create a new version</h2>
            <span className="spacer" />
            <span className="muted small">Start from a template:</span>
            {TEMPLATES.map((t) => (
              <button key={t.name} type="button" className="btn btn-secondary btn-sm" onClick={() => applyTemplate(t)}>
                {t.name}
              </button>
            ))}
          </div>
          {formError && <p className="form-error" role="alert">{formError}</p>}
          <div className="form-grid">
            <Field label="Workflow ID">
              <input required value={workflowId} onChange={(e) => setWorkflowId(e.target.value)} placeholder="e.g. order-fulfilment" />
            </Field>
            <Field label="Name">
              <input required value={name} onChange={(e) => setName(e.target.value)} placeholder="Order fulfilment" />
            </Field>
            <Field label="Description (optional)">
              <input value={description} onChange={(e) => setDescription(e.target.value)} />
            </Field>
            <Field label="Overall time limit in seconds (optional)">
              <input type="number" min={1} value={overallTimeout} onChange={(e) => setOverallTimeout(e.target.value)} placeholder="e.g. 3600" />
            </Field>
          </div>

          <div className="row" style={{ marginTop: 6, marginBottom: 8 }}>
            <h2 style={{ margin: 0 }}>Canvas</h2>
            <span className="spacer" />
            <button type="button" className="btn btn-secondary btn-sm" onClick={() => setRows((rs) => autoLayout(rs))}>
              Auto-arrange
            </button>
            <button type="button" className="btn btn-secondary btn-sm" onClick={addStep}>
              + Add step
            </button>
          </div>

          <div className="wf-layout">
            <WorkflowCanvas
              rows={rows}
              selectedKey={selected?.key ?? null}
              onSelect={setSelectedKey}
              onMove={(key, x, y) => updateRow(key, { x, y })}
              onConnect={(fromId, toKey) =>
                updateRow(toKey, {
                  dependsOn: [...new Set([...(rows.find((r) => r.key === toKey)?.dependsOn ?? []), fromId])],
                })
              }
            />
            <div className="wf-inspector">
              {selected ? (
                <>
                  <div className="row" style={{ marginBottom: 8 }}>
                    <strong>Step settings</strong>
                    <span className="spacer" />
                    <button
                      type="button"
                      className="btn btn-ghost btn-sm"
                      aria-label={`Remove step ${selected.id || ""}`}
                      onClick={() => {
                        setRows((rs) => rs.filter((r) => r.key !== selected.key).map((r) => ({
                          ...r,
                          dependsOn: r.dependsOn.filter((d) => d !== selected.id.trim()),
                        })));
                        setSelectedKey(null);
                      }}
                    >
                      Remove step
                    </button>
                  </div>
                  <Field label="Step name">
                    <input
                      required
                      value={selected.id}
                      onChange={(e) => updateRow(selected.key, { id: e.target.value })}
                      placeholder="e.g. charge-payment"
                    />
                  </Field>
                  <Field label="What should it do? (task type)">
                    <input
                      required
                      value={selected.type}
                      onChange={(e) => updateRow(selected.key, { type: e.target.value })}
                      list="handler-hints"
                      placeholder="echo"
                    />
                  </Field>
                  <div className="form-grid">
                    <Field label="Seconds allowed">
                      <input type="number" min={1} max={3600} value={selected.timeout} onChange={(e) => updateRow(selected.key, { timeout: e.target.value })} />
                    </Field>
                    <Field label="Attempts allowed">
                      <input type="number" min={1} max={20} value={selected.maxAttempts} onChange={(e) => updateRow(selected.key, { maxAttempts: e.target.value })} />
                    </Field>
                  </div>
                  <Field label="Runs after (empty = start immediately)">
                    <span className="row">
                      {rows.filter((r) => r.key !== selected.key && r.id.trim()).map((other) => (
                        <label key={other.key} className="row" style={{ gap: 5, fontWeight: 500, fontSize: 13 }}>
                          <input
                            type="checkbox"
                            style={{ width: "auto", minHeight: 0 }}
                            checked={selected.dependsOn.includes(other.id.trim())}
                            onChange={(e) =>
                              updateRow(selected.key, {
                                dependsOn: e.target.checked
                                  ? [...selected.dependsOn, other.id.trim()]
                                  : selected.dependsOn.filter((d) => d !== other.id.trim()),
                              })
                            }
                          />
                          {other.id.trim()}
                        </label>
                      ))}
                      {rows.filter((r) => r.key !== selected.key && r.id.trim()).length === 0 && (
                        <span className="muted small">No other steps yet</span>
                      )}
                    </span>
                  </Field>
                  <Field label="Input (JSON — the step’s data)">
                    <textarea
                      className="mono"
                      value={selected.inputJson}
                      onChange={(e) => updateRow(selected.key, { inputJson: e.target.value })}
                      rows={3}
                      spellCheck={false}
                    />
                  </Field>
                </>
              ) : (
                <p className="muted small">Select a step on the canvas to edit it, or add a new step.</p>
              )}
            </div>
          </div>
          <datalist id="handler-hints">
            {HANDLER_HINTS.map(([value, label]) => (
              <option key={value} value={value} label={label} />
            ))}
          </datalist>

          {rowErrors.length > 0 && (
            <div className="banner banner-error" role="alert" style={{ marginTop: 10 }}>
              {rowErrors[0]}
            </div>
          )}

          <div style={{ marginTop: 14 }}>
            <button type="submit" className="btn" disabled={creating || rowErrors.length > 0}>
              {creating ? "Creating…" : "Create definition version"}
            </button>
          </div>
        </form>
      )}

      {comparePair && <DiffPanel a={comparePair[0]} b={comparePair[1]} />}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading definitions…" />
      ) : items.length === 0 ? (
        <EmptyState message="No workflow definitions yet. Create your first one above — try a template to get started in seconds." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Workflow</th><th>Version</th><th>Steps</th><th>Created</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {items.map((d) => (
                  <tr key={d.id}>
                    <td>
                      <strong>{d.workflow_id}</strong>
                      <div className="muted small">{d.name}</div>
                    </td>
                    <td>v{d.version}</td>
                    <td>{d.activity_count}</td>
                    <td>{fmtDate(d.created_at)}</td>
                    <td>
                      <span className="row">
                        <button type="button" className="btn btn-secondary btn-sm" onClick={() => setViewing(d)}>View</button>
                        {canOperate && (
                          <button type="button" className="btn btn-sm" onClick={() => setStarting(d)}>Start run</button>
                        )}
                        <label className="row" style={{ gap: 5, fontWeight: 500, fontSize: 12.5 }}>
                          <input
                            type="checkbox"
                            style={{ width: "auto", minHeight: 0 }}
                            checked={compareIds.includes(d.id)}
                            onChange={() => toggleCompare(d.id)}
                          />
                          Compare
                        </label>
                        {canOperate && d.version < (latestVersionByWorkflow.get(d.workflow_id) ?? d.version) && (
                          <ConfirmButton
                            label="Rollback"
                            confirmLabel={`Publish v${d.version} as latest`}
                            className="btn btn-secondary btn-sm"
                            onConfirm={() => void onRollback(d)}
                          />
                        )}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}

      {viewing && (
        <Modal title={`${viewing.workflow_id} v${viewing.version}`} onClose={() => setViewing(null)}>
          <dl className="kv-grid">
            <div><dt>Name</dt><dd>{viewing.name}</dd></div>
            <div><dt>Definition ID</dt><dd className="mono">{viewing.id}</dd></div>
            <div><dt>Hash</dt><dd className="mono">{viewing.hash.slice(0, 16)}…</dd></div>
            <div><dt>Overall timeout</dt><dd>{viewing.timeout_seconds ?? "—"}s</dd></div>
          </dl>
          <h2 style={{ marginTop: 18 }}>Definition</h2>
          <JsonView value={viewing.definition} />
        </Modal>
      )}

      {starting && (
        <StartRunModal
          definition={starting}
          onClose={() => setStarting(null)}
          onStarted={(runId) => { setStarting(null); navigate(`/runs/${runId}`); }}
        />
      )}
    </div>
  );
}

function DiffPanel({ a, b }: { a: Definition; b: Definition }) {
  const actsA = new Map((a.definition.activities ?? []).map((x) => [x.id, x]));
  const actsB = new Map((b.definition.activities ?? []).map((x) => [x.id, x]));
  const lines: { kind: string; text: string }[] = [];
  for (const id of actsB.keys()) {
    if (!actsA.has(id)) lines.push({ kind: "added", text: `Added step “${id}” (${actsB.get(id)?.type})` });
  }
  for (const id of actsA.keys()) {
    if (!actsB.has(id)) lines.push({ kind: "removed", text: `Removed step “${id}” (${actsA.get(id)?.type})` });
  }
  for (const [id, actB] of actsB.entries()) {
    const actA = actsA.get(id);
    if (!actA) continue;
    const fields = ["type", "depends_on", "timeout_seconds", "max_attempts"] as const;
    for (const f of fields) {
      const va = JSON.stringify(actA[f] ?? (f === "depends_on" ? [] : undefined));
      const vb = JSON.stringify(actB[f] ?? (f === "depends_on" ? [] : undefined));
      if (va !== vb) lines.push({ kind: "changed", text: `Step “${id}” ${f}: ${va} → ${vb}` });
    }
    if (JSON.stringify(actA.input ?? {}) !== JSON.stringify(actB.input ?? {})) {
      lines.push({ kind: "changed", text: `Step “${id}” input changed` });
    }
  }
  if (a.timeout_seconds !== b.timeout_seconds) {
    lines.push({ kind: "changed", text: `Overall timeout: ${a.timeout_seconds ?? "—"} → ${b.timeout_seconds ?? "—"}` });
  }
  return (
    <div className="panel">
      <h2>Comparing {a.workflow_id} v{a.version} → v{b.version}</h2>
      {lines.length === 0 ? (
        <p className="muted">No differences in steps or settings between these versions.</p>
      ) : (
        <ul style={{ margin: 0, paddingLeft: 18 }}>
          {lines.map((l, i) => (
            <li key={i} style={{ padding: "3px 0" }}>
              <strong>[{l.kind}]</strong> {l.text}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

function StartRunModal({ definition, onClose, onStarted }: { definition: Definition; onClose: () => void; onStarted: (id: string) => void }) {
  const [inputJson, setInputJson] = useState("{}");
  const [idem, setIdem] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    let input: Record<string, unknown>;
    try {
      input = JSON.parse(inputJson) as Record<string, unknown>;
    } catch {
      setError("Run input must be a JSON object.");
      return;
    }
    setBusy(true);
    try {
      const run = await api.startRun({
        workflow_id: definition.workflow_id,
        version: definition.version,
        input,
        ...(idem.trim() ? { idempotency_key: idem.trim() } : {}),
      });
      onStarted(run.id);
    } catch (err) {
      setError(err instanceof ApiError ? `${err.message} (${err.code})` : "Start failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal title={`Start ${definition.workflow_id} v${definition.version}`} onClose={onClose}>
      <form onSubmit={submit}>
        {error && <p className="form-error" role="alert">{error}</p>}
        <Field label="Run input (JSON object)">
          <textarea className="mono" value={inputJson} onChange={(e) => setInputJson(e.target.value)} rows={5} spellCheck={false} />
        </Field>
        <Field label="Idempotency key (optional)">
          <input value={idem} onChange={(e) => setIdem(e.target.value)} placeholder="e.g. order-12345" />
        </Field>
        <p className="muted small">
          Re-submitting with the same idempotency key returns the existing run instead of creating a duplicate.
        </p>
        <div className="row">
          <button type="submit" className="btn" disabled={busy}>{busy ? "Starting…" : "Start run"}</button>
          <button type="button" className="btn btn-ghost" onClick={onClose}>Cancel</button>
        </div>
      </form>
    </Modal>
  );
}
```

## web/src/pages/Login.tsx

```tsx
import { useEffect, useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { api, ApiError } from "../api";
import { useAuth } from "../auth";
import { Field } from "../components";
import { IconLogo } from "../icons";

export default function LoginPage() {
  const { login, bootstrap, refresh } = useAuth();
  const navigate = useNavigate();
  const [mode, setMode] = useState<"login" | "bootstrap">("login");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [oidcEnabled, setOidcEnabled] = useState(false);

  // Deep-link support: /?tenant=demo prefills the slug (e.g. portfolio demo bookmark).
  const [tenantSlug, setTenantSlug] = useState(
    () => new URLSearchParams(window.location.search).get("tenant") ?? "",
  );
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [tenantName, setTenantName] = useState("");

  const [mfaTicket, setMfaTicket] = useState<string | null>(null);
  const [mfaCode, setMfaCode] = useState("");
  const [showReset, setShowReset] = useState(false);
  const [resetSent, setResetSent] = useState(false);

  useEffect(() => {
    api.oidcConfigured().then((c) => setOidcEnabled(c.enabled)).catch(() => setOidcEnabled(false));
  }, []);

  const handle = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    setBusy(true);
    try {
      if (mode === "login") {
        const result = await login(tenantSlug, email, password);
        if (result?.mfaTicket) {
          setMfaTicket(result.mfaTicket);
          setBusy(false);
          return;
        }
      } else {
        await bootstrap({ tenant_name: tenantName, tenant_slug: tenantSlug, admin_email: email, password });
      }
      navigate("/");
    } catch (err) {
      if (err instanceof ApiError && err.code === "BOOTSTRAP_CLOSED") {
        setError("Bootstrap is closed — a tenant already exists. Switch to Sign in.");
        setMode("login");
      } else if (err instanceof ApiError) {
        setError(`${err.message} (${err.code})`);
      } else {
        setError("Sign-in failed. Please try again.");
      }
    } finally {
      setBusy(false);
    }
  };

  const handleMfa = async (e: FormEvent) => {
    e.preventDefault();
    if (!mfaTicket) return;
    setError(null);
    setBusy(true);
    try {
      await api.mfaVerify(mfaTicket, mfaCode.trim()); // server sets the session cookie
      await refresh();
      navigate("/");
    } catch (err) {
      setError(err instanceof ApiError ? `${err.message} (${err.code})` : "Verification failed.");
    } finally {
      setBusy(false);
    }
  };

  if (mfaTicket) {
    return (
      <div className="login-wrap">
        <div className="login-card">
          <div className="brand" style={{ padding: 0, marginBottom: 6 }}>
            <IconLogo size={26} />
            <span className="brand-name">Latch</span>
          </div>
          <p className="muted" style={{ marginTop: 0 }}>
            Two-factor authentication: enter the 6-digit code from your authenticator app.
          </p>
          {error && (
            <p className="form-error" role="alert">{error}</p>
          )}
          <form onSubmit={handleMfa}>
            <Field label="Verification code">
              <input
                required
                inputMode="numeric"
                autoComplete="one-time-code"
                value={mfaCode}
                onChange={(e) => setMfaCode(e.target.value)}
                placeholder="123456"
              />
            </Field>
            <button type="submit" className="btn btn-block" disabled={busy}>
              {busy ? "Verifying…" : "Verify and sign in"}
            </button>
            <button
              type="button"
              className="btn btn-ghost btn-block"
              style={{ marginTop: 8 }}
              onClick={() => { setMfaTicket(null); setMfaCode(""); setError(null); }}
            >
              Back to sign in
            </button>
          </form>
        </div>
      </div>
    );
  }

  return (
    <div className="login-wrap">
      <div className="login-card">
        <div className="brand" style={{ padding: 0, marginBottom: 6 }}>
          <IconLogo size={26} />
          <span className="brand-name">Latch</span>
        </div>
        <p className="muted" style={{ marginTop: 0 }}>
          Durable workflow operations. Sign in with your tenant credentials.
        </p>
        <div className="tabs" role="tablist" aria-label="Authentication">
          <button
            type="button"
            role="tab"
            aria-selected={mode === "login"}
            className={`tab-btn${mode === "login" ? " active" : ""}`}
            onClick={() => { setMode("login"); setError(null); }}
          >
            Sign in
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={mode === "bootstrap"}
            className={`tab-btn${mode === "bootstrap" ? " active" : ""}`}
            onClick={() => { setMode("bootstrap"); setError(null); }}
          >
            First-run setup
          </button>
        </div>
        {error && (
          <p className="form-error" role="alert">
            {error}
          </p>
        )}
        <form onSubmit={handle}>
          {mode === "bootstrap" && (
            <>
              <Field label="Tenant name">
                <input required value={tenantName} onChange={(e) => setTenantName(e.target.value)} autoComplete="organization" placeholder="Acme Inc" />
              </Field>
              <Field label="Tenant slug">
                <input required value={tenantSlug} onChange={(e) => setTenantSlug(e.target.value)} autoComplete="off" placeholder="acme" pattern="[a-z0-9][a-z0-9_-]*" title="Lowercase letters, digits, hyphens and underscores" />
              </Field>
              <Field label="Admin email">
                <input required type="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" />
              </Field>
            </>
          )}
          {mode === "login" && (
            <>
              <Field label="Tenant slug">
                <input required value={tenantSlug} onChange={(e) => setTenantSlug(e.target.value)} autoComplete="off" />
              </Field>
              <Field label="Email">
                <input required type="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" />
              </Field>
            </>
          )}
          <Field label="Password">
            <input required type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete={mode === "login" ? "current-password" : "new-password"} minLength={8} />
          </Field>
          <button type="submit" className="btn btn-block" disabled={busy}>
            {busy ? "Please wait…" : mode === "login" ? "Sign in" : "Create tenant & admin"}
          </button>
        </form>

        {mode === "login" && !showReset && (
          <p style={{ marginTop: 12, marginBottom: 0 }}>
            <button
              type="button"
              className="btn btn-ghost btn-sm"
              onClick={() => { setShowReset(true); setError(null); }}
            >
              Forgot password?
            </button>
          </p>
        )}
        {mode === "login" && showReset && (
          resetSent ? (
            <p role="status" style={{ marginTop: 14 }}>
              If an account exists for that tenant and email, a reset link is on its way.
              Check your inbox (it expires in 30 minutes).
            </p>
          ) : (
            <form
              style={{ marginTop: 14 }}
              onSubmit={(e) => {
                e.preventDefault();
                setError(null);
                api.requestPasswordReset(tenantSlug, email)
                  .then(() => setResetSent(true))
                  .catch(() => setResetSent(true)); // generic response either way
              }}
            >
              <p className="muted small" style={{ marginTop: 0 }}>
                Enter your tenant slug and email above, then request a reset link.
                (Uses the Tenant slug / Email fields from the sign-in form.)
              </p>
              <button type="submit" className="btn btn-secondary btn-block">
                Email me a reset link
              </button>
            </form>
          )
        )}

        {oidcEnabled && mode === "login" && (
          <div style={{ marginTop: 18 }}>
            <div className="muted small" style={{ textAlign: "center", marginBottom: 10 }}>or</div>
            <a
              className="btn btn-secondary btn-block"
              href={api.oidcLoginUrl(tenantSlug.trim() || "default")}
              onClick={(e) => {
                if (!tenantSlug.trim()) {
                  e.preventDefault();
                  setError("Enter your tenant slug above first, then continue with SSO.");
                }
              }}
            >
              Continue with SSO
            </a>
          </div>
        )}

        <p className="muted small" style={{ marginTop: 16, marginBottom: 0 }}>
          Session tokens and API keys are stored server-side hashed. First-run setup is available
          only while no tenant exists.
        </p>
      </div>
    </div>
  );
}
```

## web/src/pages/Ops.tsx

```tsx
import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { EmptyState, ErrorState, fmtDate, JsonView, Pager, Spinner, StatusBadge, usePolling } from "../components";
import type { Activity, OutboxRow, Paged, QueueHealth, Worker } from "../types";

export function WorkersPage() {
  const [data, setData] = useState<Paged<Worker> | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [offset, setOffset] = useState(0);
  const limit = 20;

  const load = useCallback(() => {
    api.listWorkers(limit, offset).then((p) => { setData(p); setError(null); }).catch(setError);
  }, [limit, offset]);
  usePolling(load, 5000);

  return (
    <div>
      <h1>Workers</h1>
      <p className="subtitle">Registered worker processes. “Stale” means no heartbeat within the configured window.</p>
      {error && !data ? <ErrorState error={error} onRetry={load} /> : !data ? <Spinner label="Loading workers…" /> : data.items.length === 0 ? (
        <EmptyState message="No workers have registered yet. Start one with `latch-worker` or `python examples/sample_worker.py`." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead><tr><th>Worker</th><th>Tenant</th><th>Host</th><th>Status</th><th>Concurrency</th><th>Last heartbeat</th><th>Handlers</th></tr></thead>
              <tbody>
                {data.items.map((w) => (
                  <tr key={w.worker_id}>
                    <td className="mono">{w.worker_id}<div className="muted small">pid {w.pid}</div></td>
                    <td>{w.tenant_id ? <span className="mono small">{w.tenant_id.slice(0, 8)}…</span> : <span className="muted">global</span>}</td>
                    <td>{w.host}</td>
                    <td><StatusBadge status={w.status} /></td>
                    <td>{w.concurrency}</td>
                    <td>{fmtDate(w.last_heartbeat_at)}</td>
                    <td className="small muted">{Array.isArray(w.metadata.handlers) ? (w.metadata.handlers as string[]).join(", ") : "—"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={data.total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}

export function QueuePage() {
  const [queue, setQueue] = useState<QueueHealth | null>(null);
  const [outbox, setOutbox] = useState<Paged<OutboxRow> | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [outboxStatus, setOutboxStatus] = useState("");
  const [offset, setOffset] = useState(0);
  const limit = 20;

  const load = useCallback(() => {
    Promise.all([api.queueHealth(), api.outbox(outboxStatus || null, limit, offset)])
      .then(([q, o]) => { setQueue(q); setOutbox(o); setError(null); })
      .catch(setError);
  }, [limit, offset, outboxStatus]);
  usePolling(load, 5000);

  if (error && !queue) return <ErrorState error={error} onRetry={load} />;
  if (!queue) return <Spinner label="Loading queue health…" />;

  return (
    <div>
      <h1>Queues &amp; retries</h1>
      <p className="subtitle">PostgreSQL-backed durable queue. Activities in RETRYING are scheduled with exponential backoff and jitter.</p>

      <div className="grid-cards">
        {Object.entries(queue.counts).map(([status, n]) => (
          <div className="card" key={status}>
            <div className="stat-value">{n}</div>
            <div className="stat-label"><StatusBadge status={status} /></div>
          </div>
        ))}
        {Object.keys(queue.counts).length === 0 && (
          <div className="card"><div className="stat-value">0</div><div className="stat-label">Activities</div></div>
        )}
      </div>

      <div className="panel" style={{ marginTop: 16 }}>
        <dl className="kv-grid">
          <div><dt>Oldest ready activity</dt><dd>{fmtDate(queue.oldest_ready_at)}</dd></div>
          <div><dt>Retry scheduled</dt><dd>{queue.retrying}</dd></div>
          <div><dt>Running</dt><dd>{queue.running}</dd></div>
          <div><dt>Dead letter</dt><dd>{queue.dead_letter}</dd></div>
        </dl>
      </div>

      <h2 className="section-title">Per-tenant breakdown (yours)</h2>
      <div className="panel table-wrap" style={{ padding: 0 }}>
        <table className="table">
          <thead><tr><th>Tenant</th><th>Ready</th><th>Running</th><th>Dead letter</th></tr></thead>
          <tbody>
            {queue.tenants.map((t) => (
              <tr key={t.tenant_id}>
                <td className="mono">{t.tenant_id.slice(0, 8)}…</td>
                <td>{t.ready}</td><td>{t.running}</td><td>{t.dead_letter}</td>
              </tr>
            ))}
            {queue.tenants.length === 0 && <tr><td colSpan={4} className="muted">No activity yet.</td></tr>}
          </tbody>
        </table>
      </div>

      <h2 className="section-title">Transactional outbox</h2>
      <p className="muted small">Events are written in the same transaction as the state change they describe, then published by workers.</p>
      <div className="filters">
        <label className="field">
          <span>Status</span>
          <select value={outboxStatus} onChange={(e) => { setOutboxStatus(e.target.value); setOffset(0); }} aria-label="Filter outbox by status">
            <option value="">All</option>
            <option value="PENDING">PENDING</option>
            <option value="PUBLISHED">PUBLISHED</option>
          </select>
        </label>
      </div>
      {!outbox || outbox.items.length === 0 ? (
        <EmptyState message="No outbox events match." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead><tr><th>Event</th><th>Aggregate</th><th>Status</th><th>Attempts</th><th>Created</th><th>Payload</th></tr></thead>
              <tbody>
                {outbox.items.map((o) => (
                  <tr key={o.id}>
                    <td className="mono">{o.event_type}</td>
                    <td className="small">{o.aggregate_type}<div className="mono muted">{o.aggregate_id.slice(0, 12)}…</div></td>
                    <td><StatusBadge status={o.status} /></td>
                    <td>{o.attempts}</td>
                    <td>{fmtDate(o.created_at)}</td>
                    <td><details className="json-details"><summary>Payload</summary><JsonView value={o.payload} /></details></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={outbox.total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}

export function DeadLetterPage() {
  const [data, setData] = useState<Paged<Activity> | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [offset, setOffset] = useState(0);
  const limit = 20;

  const load = useCallback(() => {
    api.deadLetter(limit, offset).then((p) => { setData(p); setError(null); }).catch(setError);
  }, [limit, offset]);
  usePolling(load, 8000);

  return (
    <div>
      <h1>Dead letter</h1>
      <p className="subtitle">Activities that exhausted their attempts. Retry the parent run from its detail page once the underlying problem is fixed.</p>
      {error && !data ? <ErrorState error={error} onRetry={load} /> : !data ? <Spinner label="Loading dead-letter activities…" /> : data.items.length === 0 ? (
        <EmptyState message="Nothing in the dead-letter queue. Failed runs will appear here after exhausting retries." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead><tr><th>Activity</th><th>Type</th><th>Workflow</th><th>Attempts</th><th>Last worker</th><th>Error</th><th>Updated</th></tr></thead>
              <tbody>
                {data.items.map((a) => (
                  <tr key={a.id}>
                    <td>
                      <strong>{a.activity_id}</strong>
                      {a.run_id && <div><Link to={`/runs/${a.run_id}`} className="mono small">run {a.run_id.slice(0, 8)}…</Link></div>}
                    </td>
                    <td className="mono">{a.type}</td>
                    <td>{a.workflow_id ?? "—"}</td>
                    <td>{a.attempt}/{a.max_attempts}</td>
                    <td className="mono small">{a.worker_id ?? "—"}</td>
                    <td><span className="mono small">{a.error_code ?? ""}</span> {a.error ?? "—"}</td>
                    <td>{fmtDate(a.updated_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={data.total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}
```

## web/src/pages/Overview.tsx

```tsx
import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { ErrorState, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import { IconArrowDown, IconArrowUp, IconMonitor, IconPlay, IconUsers } from "../icons";
import type { QueueHealth, Run, Usage } from "../types";

export default function OverviewPage() {
  const [usage, setUsage] = useState<Usage | null>(null);
  const [queue, setQueue] = useState<QueueHealth | null>(null);
  const [runs, setRuns] = useState<Run[] | null>(null);
  const [error, setError] = useState<unknown>(null);

  const load = useCallback(() => {
    Promise.all([api.usage(), api.queueHealth(), api.listRuns(null, null, 10, 0)])
      .then(([u, q, r]) => {
        setUsage(u);
        setQueue(q);
        setRuns(r.items);
        setError(null);
      })
      .catch(setError);
  }, []);

  usePolling(load, 8000);

  if (error && !usage) return <ErrorState error={error} onRetry={load} />;
  if (!usage || !queue || !runs) return <Spinner label="Loading overview from the API…" />;

  const totalRuns = Object.values(usage.runs_by_status).reduce((a, b) => a + b, 0);
  const completed = usage.runs_by_status.COMPLETED ?? 0;

  return (
    <div>
      <h1>Overview</h1>
      <p className="subtitle">
        Tenant <strong>{usage.tenant.name}</strong> ({usage.tenant.slug}) · {usage.definitions} workflow
        definitions · {usage.api_keys_active} API keys
      </p>
      {error ? <ErrorState error={error} onRetry={load} /> : null}

      {usage.definitions === 0 && (
        <div className="panel">
          <h2>Getting started</h2>
          <ol style={{ margin: "0 0 4px", paddingLeft: 20, lineHeight: 1.9 }}>
            <li>
              <Link to="/definitions">Create your first workflow</Link> — pick a template, it takes a minute.
            </li>
            <li>Start a run from the definitions list and watch it complete.</li>
            <li>Check the <Link to="/workers">Workers</Link> page to confirm a worker is online.</li>
          </ol>
        </div>
      )}

      <div className="grid-cards" role="list" aria-label="Tenant summary">
        <div className="stat-card" role="listitem">
          <span className="stat-icon"><IconUsers size={26} /></span>
          <span>
            <span className="stat-label">Total runs</span>
            <div className="stat-value">{totalRuns.toLocaleString()}</div>
            <span className={`stat-delta ${completed > 0 ? "up" : "flat"}`}>
              {completed > 0 ? <IconArrowUp size={13} /> : null}
              {completed.toLocaleString()} completed
            </span>
          </span>
        </div>
        <div className="stat-card" role="listitem">
          <span className="stat-icon"><IconPlay size={24} /></span>
          <span>
            <span className="stat-label">Activities running</span>
            <div className="stat-value">{queue.running.toLocaleString()}</div>
            <span className="stat-delta flat">{queue.ready.toLocaleString()} ready to claim</span>
          </span>
        </div>
        <div className="stat-card" role="listitem">
          <span className="stat-icon"><IconMonitor size={26} /></span>
          <span>
            <span className="stat-label">Workers</span>
            <div className="stat-value">{usage.workers_active.toLocaleString()}</div>
            {usage.dead_letter > 0 ? (
              <span className="stat-delta down">
                <IconArrowDown size={13} />
                {usage.dead_letter.toLocaleString()} dead-letter
              </span>
            ) : (
              <span className="stat-delta up">
                <IconArrowUp size={13} />
                No dead-letter
              </span>
            )}
          </span>
        </div>
      </div>

      <div className="panel">
        <div className="panel-head">
          <div>
            <h2>Runs by status</h2>
            <div className="panel-sub">All executions</div>
          </div>
        </div>
        <div className="row">
          {Object.entries(usage.runs_by_status).length === 0 && <span className="muted">No runs yet.</span>}
          {Object.entries(usage.runs_by_status).map(([status, n]) => (
            <span key={status} className="row" style={{ gap: 6 }}>
              <StatusBadge status={status} /> <strong>{n}</strong>
            </span>
          ))}
        </div>
      </div>

      <div className="panel" style={{ paddingBottom: 8 }}>
        <div className="panel-head">
          <div>
            <h2>Recent runs</h2>
            <div className="panel-sub">Live executions</div>
          </div>
          <span className="spacer" />
          <Link to="/runs">View all runs</Link>
        </div>
        {runs.length === 0 ? (
          <div className="state-box">
            <span>No runs yet. Define a workflow, then start a run from the definitions page.</span>
            <Link className="btn btn-secondary" to="/definitions">Go to definitions</Link>
          </div>
        ) : (
          <div className="table-wrap">
            <table className="table">
              <thead>
                <tr>
                  <th>Run</th><th>Workflow</th><th>Status</th><th>Created</th><th>Finished</th>
                </tr>
              </thead>
              <tbody>
                {runs.map((r) => (
                  <tr key={r.id}>
                    <td>
                      <Link to={`/runs/${r.id}`} className="mono">{r.id.slice(0, 8)}…</Link>
                    </td>
                    <td>{r.workflow_id} <span className="muted">v{r.version}</span></td>
                    <td><StatusBadge status={r.status} /></td>
                    <td>{fmtDate(r.created_at)}</td>
                    <td>{fmtDate(r.finished_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
```

## web/src/pages/Platform.tsx

```tsx
import { useCallback, useState, type FormEvent } from "react";
import { api, ApiError } from "../api";
import { ConfirmButton, EmptyState, ErrorState, Field, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import type { TenantSummary } from "../types";

export default function PlatformPage() {
  const [items, setItems] = useState<TenantSummary[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  const [name, setName] = useState("");
  const [slug, setSlug] = useState("");
  const [adminEmail, setAdminEmail] = useState("");
  const [adminPassword, setAdminPassword] = useState("");
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);
  const [quotaDrafts, setQuotaDrafts] = useState<Record<string, { perDay: string; active: string }>>({});

  const load = useCallback(() => {
    api.listPlatformTenants()
      .then((p) => { setItems(p.items); setError(null); })
      .catch(setError);
  }, []);

  usePolling(load, 20000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    setCreating(true);
    try {
      const t = await api.createPlatformTenant({
        name: name.trim(), slug: slug.trim(), admin_email: adminEmail.trim(), admin_password: adminPassword,
      });
      setNotice(`Tenant ${t.slug} created with admin ${adminEmail.trim()}.`);
      setName(""); setSlug(""); setAdminEmail(""); setAdminPassword("");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

  const act = async (fn: () => Promise<unknown>, msg: string) => {
    setActionError(null);
    try {
      await fn();
      setNotice(msg);
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  if (error && !items) return <ErrorState error={error} onRetry={load} />;

  return (
    <div>
      <h1>Platform tenants</h1>
      <p className="subtitle">Super-admin view across every tenant on this deployment. Changes here apply platform-wide.</p>
      {notice && <div className="banner" role="status">{notice}</div>}
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}

      <form className="panel" onSubmit={onCreate}>
        <h2>New tenant</h2>
        {formError && <p className="form-error" role="alert">{formError}</p>}
        <div className="form-grid">
          <Field label="Tenant name">
            <input required value={name} onChange={(e) => setName(e.target.value)} />
          </Field>
          <Field label="Tenant slug">
            <input required value={slug} onChange={(e) => setSlug(e.target.value)} pattern="[a-z0-9][a-z0-9_-]*" />
          </Field>
          <Field label="Admin email">
            <input required type="email" value={adminEmail} onChange={(e) => setAdminEmail(e.target.value)} />
          </Field>
          <Field label="Admin password">
            <input required type="password" minLength={8} value={adminPassword} onChange={(e) => setAdminPassword(e.target.value)} autoComplete="new-password" />
          </Field>
        </div>
        <button type="submit" className="btn" disabled={creating}>
          {creating ? "Creating…" : "Create tenant"}
        </button>
      </form>

      {!items ? (
        <Spinner label="Loading tenants…" />
      ) : items.length === 0 ? (
        <EmptyState message="No tenants yet." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead>
              <tr><th>Tenant</th><th>Status</th><th>Users</th><th>Runs</th><th>Limits (runs/day · active)</th><th>Created</th><th>Actions</th></tr>
            </thead>
            <tbody>
              {items.map((t) => {
                const draft = quotaDrafts[t.id] ?? { perDay: String(t.max_runs_per_day), active: String(t.max_active_runs) };
                return (
                  <tr key={t.id}>
                    <td>
                      <strong>{t.name}</strong>
                      <div className="muted small mono">{t.slug}</div>
                    </td>
                    <td><StatusBadge status={t.suspended ? "CANCELLED" : "ACTIVE"} />{t.suspended ? <span className="muted small"> suspended</span> : null}</td>
                    <td>{t.user_count}</td>
                    <td>{t.run_count}</td>
                    <td>
                      <span className="row" style={{ flexWrap: "nowrap" }}>
                        <input
                          aria-label={`Max runs per day for ${t.slug}`}
                          type="number" min={0} style={{ width: 76 }}
                          value={draft.perDay}
                          onChange={(e) => setQuotaDrafts((d) => ({ ...d, [t.id]: { ...draft, perDay: e.target.value } }))}
                        />
                        <span className="muted">/</span>
                        <input
                          aria-label={`Max active runs for ${t.slug}`}
                          type="number" min={0} style={{ width: 76 }}
                          value={draft.active}
                          onChange={(e) => setQuotaDrafts((d) => ({ ...d, [t.id]: { ...draft, active: e.target.value } }))}
                        />
                        <button
                          type="button"
                          className="btn btn-secondary btn-sm"
                          onClick={() => void act(() => api.setPlatformQuotas(t.id, {
                            max_runs_per_day: Number(draft.perDay) || 0,
                            max_active_runs: Number(draft.active) || 0,
                          }), `Limits updated for ${t.slug}.`)}
                        >
                          Save
                        </button>
                      </span>
                    </td>
                    <td>{fmtDate(t.created_at)}</td>
                    <td>
                      {t.suspended ? (
                        <button type="button" className="btn btn-secondary btn-sm" onClick={() => void act(() => api.setTenantSuspended(t.id, false), `${t.slug} resumed.`)}>
                          Resume
                        </button>
                      ) : (
                        <ConfirmButton
                          label="Suspend"
                          confirmLabel="Confirm suspend"
                          className="btn btn-danger btn-sm"
                          onConfirm={() => void act(() => api.setTenantSuspended(t.id, true), `${t.slug} suspended — its users can no longer sign in.`)}
                        />
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
```

## web/src/pages/ResetPassword.tsx

```tsx
import { useEffect, useState, type FormEvent } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { api, ApiError } from "../api";
import { Field } from "../components";
import { IconLogo } from "../icons";

export default function ResetPasswordPage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const [token] = useState(() => params.get("token") ?? "");
  const [newPassword, setNewPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [done, setDone] = useState(false);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    // Scrub the one-time token from the address bar immediately.
    if (token) window.history.replaceState({}, "", "/reset-password");
  }, [token]);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    if (newPassword !== confirm) {
      setError("New password and confirmation do not match.");
      return;
    }
    setBusy(true);
    try {
      await api.confirmPasswordReset(token, newPassword);
      setDone(true);
    } catch (err) {
      setError(err instanceof ApiError ? `${err.message} (${err.code})` : "Reset failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="login-wrap">
      <div className="login-card">
        <div className="brand" style={{ padding: 0, marginBottom: 6 }}>
          <IconLogo size={26} />
          <span className="brand-name">Latch</span>
        </div>
        {done ? (
          <>
            <h1>Password updated</h1>
            <p className="muted">Your password has been reset and all other sessions were signed out.</p>
            <button type="button" className="btn btn-block" onClick={() => navigate("/login")}>
              Back to sign in
            </button>
          </>
        ) : (
          <>
            <h1>Reset your password</h1>
            <p className="muted">Choose a new password for your account.</p>
            {error && <p className="form-error" role="alert">{error}</p>}
            {!token && <p className="form-error" role="alert">This link is missing its reset token. Request a new one from the sign-in page.</p>}
            <form onSubmit={submit}>
              <Field label="New password">
                <input required type="password" minLength={8} value={newPassword} onChange={(e) => setNewPassword(e.target.value)} autoComplete="new-password" />
              </Field>
              <Field label="Confirm new password">
                <input required type="password" minLength={8} value={confirm} onChange={(e) => setConfirm(e.target.value)} autoComplete="new-password" />
              </Field>
              <button type="submit" className="btn btn-block" disabled={busy || !token}>
                {busy ? "Resetting…" : "Set new password"}
              </button>
            </form>
          </>
        )}
      </div>
    </div>
  );
}
```

## web/src/pages/RunDetail.tsx

```tsx
import { useCallback, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { ErrorState, Field, fmtDate, JsonView, Spinner, StatusBadge, usePolling } from "../components";
import type { Run, RunEvent } from "../types";

const TERMINAL = new Set(["COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"]);

export default function RunDetailPage() {
  const { id = "" } = useParams();
  const { canOperate } = useRole();
  const [run, setRun] = useState<Run | null>(null);
  const [events, setEvents] = useState<RunEvent[]>([]);
  const [error, setError] = useState<unknown>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [actionMsg, setActionMsg] = useState<string | null>(null);

  const load = useCallback(() => {
    Promise.all([api.getRun(id), api.runEvents(id, 200, 0)])
      .then(([r, e]) => { setRun(r); setEvents(e.items); setError(null); })
      .catch(setError);
  }, [id]);

  const terminal = run ? TERMINAL.has(run.status) : false;
  // Always poll (also performs the initial load); slow down once terminal.
  usePolling(load, terminal ? 30000 : 3000, true);

  if (error && !run) return <ErrorState error={error} onRetry={load} />;
  if (!run) return <Spinner label="Loading run…" />;

  const waitingActivity = (run.activities ?? []).find((a) => a.status === "WAITING_SIGNAL");

  const act = async (label: string, fn: () => Promise<unknown>) => {
    setActionError(null);
    setActionMsg(null);
    try {
      await fn();
      setActionMsg(label);
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  return (
    <div>
      <p className="muted small" style={{ marginTop: 0 }}>
        <Link to="/runs">← All runs</Link>
      </p>
      <h1>
        {run.workflow_id} <span className="muted">v{run.version}</span>
      </h1>
      <p className="subtitle">
        Run <span className="mono">{run.id}</span> · <StatusBadge status={run.status} />
        {run.cancel_requested && !terminal ? <span className="muted"> (cancellation requested — workers abort cooperatively)</span> : null}
      </p>
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}
      {actionMsg && <div className="banner" role="status">{actionMsg}</div>}

      <div className="row" style={{ marginBottom: 18 }}>
        {canOperate && !terminal && (
          <button type="button" className="btn btn-danger" onClick={() => void act("Cancellation requested.", () => api.cancelRun(run.id))}>
            Cancel run
          </button>
        )}
        {canOperate && (run.status === "FAILED" || run.status === "TIMED_OUT") && (
          <button type="button" className="btn" onClick={() => void act("Run queued for retry.", () => api.retryRun(run.id))}>
            Retry failed activities
          </button>
        )}
        <button type="button" className="btn btn-secondary" onClick={load}>Refresh</button>
        {!terminal && <span className="muted small">Auto-refreshing every 3s while active.</span>}
      </div>

      {canOperate && waitingActivity && (
        <SignalForm
          runId={run.id}
          activityId={waitingActivity.activity_id}
          defaultSignal={typeof waitingActivity.input.signal === "string" ? waitingActivity.input.signal : ""}
          onSent={() => void act("Signal delivered — the waiting activity will resume.", () => Promise.resolve())}
          onError={(msg) => setActionError(msg)}
        />
      )}

      <div className="panel">
        <dl className="kv-grid">
          <div><dt>Status</dt><dd><StatusBadge status={run.status} /></dd></div>
          <div><dt>Definition</dt><dd className="mono">{run.definition_id.slice(0, 8)}…</dd></div>
          <div><dt>Created</dt><dd>{fmtDate(run.created_at)}</dd></div>
          <div><dt>Started</dt><dd>{fmtDate(run.started_at)}</dd></div>
          <div><dt>Finished</dt><dd>{fmtDate(run.finished_at)}</dd></div>
          <div><dt>Deadline</dt><dd>{fmtDate(run.deadline_at)}</dd></div>
          <div><dt>Idempotency key</dt><dd className="mono">{run.idempotency_key ?? "—"}</dd></div>
          <div><dt>Error</dt><dd>{run.error ?? "—"}</dd></div>
        </dl>
      </div>

      <div className="panel">
        <h2>Input</h2>
        <JsonView value={run.input} />
        <h2 style={{ marginTop: 18 }}>Output</h2>
        {run.output ? <JsonView value={run.output} /> : <span className="muted">No output yet.</span>}
      </div>

      <h2 className="section-title">Activities</h2>
      <div className="panel table-wrap" style={{ padding: 0 }}>
        <table className="table">
          <thead>
            <tr>
              <th>Activity</th><th>Type</th><th>Status</th><th>Attempt</th><th>Worker</th><th>Fencing</th><th>Next attempt</th><th>Details</th>
            </tr>
          </thead>
          <tbody>
            {(run.activities ?? []).map((a) => (
              <tr key={a.id}>
                <td>
                  <strong>{a.activity_id}</strong>
                  {a.depends_on.length > 0 && <div className="muted small">after {a.depends_on.join(", ")}</div>}
                </td>
                <td className="mono">{a.type}</td>
                <td><StatusBadge status={a.status} /></td>
                <td>{a.attempt}/{a.max_attempts}</td>
                <td className="mono small">{a.worker_id ?? "—"}</td>
                <td>{a.fencing_token}</td>
                <td>{fmtDate(a.next_attempt_at)}</td>
                <td>
                  <details className="json-details">
                    <summary>Input / output / error</summary>
                    {a.error && <p className="form-error" role="note">{a.error_code ? `${a.error_code}: ` : ""}{a.error}</p>}
                    <div className="small muted">Input</div>
                    <JsonView value={a.input} />
                    <div className="small muted" style={{ marginTop: 8 }}>Output</div>
                    <JsonView value={a.output} />
                  </details>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <h2 className="section-title">Execution timeline</h2>
      <div className="panel">
        {events.length === 0 ? (
          <span className="muted">No events recorded yet.</span>
        ) : (
          <ol className="timeline">
            {events.map((e) => (
              <li key={e.id}>
                <span className="dot" aria-hidden="true" />
                <div>
                  <strong>{e.type}</strong>{" "}
                  {e.from_status || e.to_status ? (
                    <span className="muted">
                      {e.from_status ?? "∅"} → {e.to_status ?? "∅"}
                    </span>
                  ) : null}
                  {e.activity_id && <span className="muted"> · activity {e.activity_id}</span>}
                  <div className="muted small">
                    {e.actor}
                    {e.worker_id ? ` · ${e.worker_id}` : ""}
                    {e.message ? ` · ${e.message}` : ""}
                  </div>
                </div>
                <span className="spacer" />
                <span className="when">{fmtDate(e.created_at)}</span>
              </li>
            ))}
          </ol>
        )}
      </div>
    </div>
  );
}

function SignalForm({
  runId,
  activityId,
  defaultSignal,
  onSent,
  onError,
}: {
  runId: string;
  activityId: string;
  defaultSignal: string;
  onSent: () => void;
  onError: (msg: string) => void;
}) {
  const [signal, setSignal] = useState(defaultSignal);
  const [payloadJson, setPayloadJson] = useState("{}");
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    let payload: Record<string, unknown>;
    try {
      payload = JSON.parse(payloadJson) as Record<string, unknown>;
    } catch {
      onError("Signal payload must be a JSON object.");
      return;
    }
    setBusy(true);
    try {
      await api.signalRun(runId, signal.trim() || null, payload);
      onSent();
    } catch (err) {
      onError(err instanceof ApiError ? `${err.message} (${err.code})` : "Signal failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <form className="panel" onSubmit={submit}>
      <h2>Waiting for signal — {activityId}</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        This activity is parked. Deliver a signal to resume it; the payload becomes available to the activity.
      </p>
      <div className="form-grid">
        <Field label="Signal name (optional)">
          <input value={signal} onChange={(e) => setSignal(e.target.value)} placeholder="e.g. approval" />
        </Field>
      </div>
      <Field label="Signal payload (JSON object)">
        <textarea className="mono" value={payloadJson} onChange={(e) => setPayloadJson(e.target.value)} rows={4} spellCheck={false} />
      </Field>
      <button type="submit" className="btn" disabled={busy}>
        {busy ? "Sending…" : "Send signal"}
      </button>
    </form>
  );
}
```

## web/src/pages/Runs.tsx

```tsx
import { useCallback, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { EmptyState, ErrorState, fmtDate, Pager, Spinner, StatusBadge, usePolling } from "../components";
import type { Run } from "../types";

const STATUSES = ["", "PENDING", "RUNNING", "WAITING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"];
const TERMINAL = new Set(["COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"]);

export default function RunsPage() {
  const { canOperate } = useRole();
  const [items, setItems] = useState<Run[] | null>(null);
  const [total, setTotal] = useState(0);
  const [limit] = useState(20);
  const [offset, setOffset] = useState(0);
  const [searchParams] = useSearchParams();
  const [status, setStatus] = useState("");
  const [workflowId, setWorkflowId] = useState(() => searchParams.get("workflow") ?? "");
  const [error, setError] = useState<unknown>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  const load = useCallback(() => {
    api.listRuns(status || null, workflowId.trim() || null, limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset, status, workflowId]);

  usePolling(load, 5000);

  const act = async (fn: () => Promise<unknown>) => {
    setActionError(null);
    try {
      await fn();
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  return (
    <div>
      <h1>Runs</h1>
      <p className="subtitle">Every workflow execution, live from the database. Refreshed every 5 seconds.</p>
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}
      <form className="filters" onSubmit={(e) => { e.preventDefault(); setOffset(0); load(); }}>
        <label className="field">
          <span>Status</span>
          <select value={status} onChange={(e) => { setStatus(e.target.value); setOffset(0); }} aria-label="Filter by status">
            {STATUSES.map((s) => (
              <option key={s || "all"} value={s}>{s || "All statuses"}</option>
            ))}
          </select>
        </label>
        <label className="field">
          <span>Workflow ID</span>
          <input value={workflowId} onChange={(e) => setWorkflowId(e.target.value)} placeholder="Filter by workflow" />
        </label>
        <button type="submit" className="btn btn-secondary">Apply</button>
      </form>

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading runs…" />
      ) : items.length === 0 ? (
        <EmptyState message="No runs match. Start one from the workflow definitions page." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Run</th><th>Workflow</th><th>Status</th><th>Created</th><th>Finished</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {items.map((r) => (
                  <tr key={r.id}>
                    <td><Link to={`/runs/${r.id}`} className="mono">{r.id.slice(0, 8)}…</Link></td>
                    <td>{r.workflow_id} <span className="muted">v{r.version}</span></td>
                    <td><StatusBadge status={r.status} />{r.cancel_requested && !TERMINAL.has(r.status) ? <span className="muted small"> (cancelling)</span> : null}</td>
                    <td>{fmtDate(r.created_at)}</td>
                    <td>{fmtDate(r.finished_at)}</td>
                    <td>
                      {canOperate && (
                        <span className="row">
                          {!TERMINAL.has(r.status) && (
                            <button type="button" className="btn btn-danger btn-sm" onClick={() => void act(() => api.cancelRun(r.id))}>
                              Cancel
                            </button>
                          )}
                          {(r.status === "FAILED" || r.status === "TIMED_OUT") && (
                            <button type="button" className="btn btn-secondary btn-sm" onClick={() => void act(() => api.retryRun(r.id))}>
                              Retry
                            </button>
                          )}
                        </span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}
```

## web/src/pages/Schedules.tsx

```tsx
import { useCallback, useState, type FormEvent } from "react";
import { Link } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { ConfirmButton, EmptyState, ErrorState, Field, fmtDate, Pager, Spinner, StatusBadge, usePolling } from "../components";
import type { Schedule } from "../types";

export default function SchedulesPage() {
  const { canOperate } = useRole();
  const [items, setItems] = useState<Schedule[] | null>(null);
  const [total, setTotal] = useState(0);
  const [limit] = useState(20);
  const [offset, setOffset] = useState(0);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  const [workflowId, setWorkflowId] = useState("");
  const [cron, setCron] = useState("*/15 * * * *");
  const [version, setVersion] = useState("");
  const [inputJson, setInputJson] = useState("{}");
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);

  const load = useCallback(() => {
    api.listSchedules(limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset]);

  usePolling(load, 15000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    let input: Record<string, unknown>;
    try {
      input = JSON.parse(inputJson) as Record<string, unknown>;
    } catch {
      setFormError("Input must be a JSON object.");
      return;
    }
    setCreating(true);
    try {
      const created = await api.createSchedule({
        workflow_id: workflowId.trim(),
        cron: cron.trim(),
        input,
        ...(version.trim() ? { version: Number(version) } : {}),
      });
      setNotice(`Schedule created for ${created.workflow_id} — next run ${fmtDate(created.next_run_at)}.`);
      setWorkflowId("");
      setOffset(0);
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

  const act = async (fn: () => Promise<unknown>) => {
    setActionError(null);
    try {
      await fn();
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  return (
    <div>
      <h1>Schedules</h1>
      <p className="subtitle">Cron-triggered workflow runs. Firing is idempotent — a schedule slot can never start the same run twice.</p>
      {notice && <div className="banner" role="status">{notice}<button type="button" className="btn btn-ghost btn-sm" onClick={() => setNotice(null)}>Dismiss</button></div>}
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}

      {canOperate && (
        <form className="panel" onSubmit={onCreate}>
          <h2>New schedule</h2>
          {formError && <p className="form-error" role="alert">{formError}</p>}
          <div className="form-grid">
            <Field label="Workflow ID">
              <input required value={workflowId} onChange={(e) => setWorkflowId(e.target.value)} placeholder="e.g. nightly-report" />
            </Field>
            <Field label="Cron expression (minute hour day month weekday)">
              <input required value={cron} onChange={(e) => setCron(e.target.value)} className="mono" placeholder="*/15 * * * *" />
            </Field>
            <Field label="Version (optional — latest if empty)">
              <input type="number" min={1} value={version} onChange={(e) => setVersion(e.target.value)} />
            </Field>
          </div>
          <Field label="Run input (JSON object)">
            <textarea className="mono" value={inputJson} onChange={(e) => setInputJson(e.target.value)} rows={4} spellCheck={false} />
          </Field>
          <button type="submit" className="btn" disabled={creating}>
            {creating ? "Creating…" : "Create schedule"}
          </button>
        </form>
      )}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading schedules…" />
      ) : items.length === 0 ? (
        <EmptyState message="No schedules yet. Create one above — it will start runs on its cron cadence." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Workflow</th><th>Cron</th><th>Status</th><th>Next run</th><th>Last run</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {items.map((s) => (
                  <tr key={s.id}>
                    <td>
                      <strong>{s.workflow_id}</strong>
                      {s.version ? <span className="muted"> v{s.version}</span> : null}
                      {s.last_error && <div className="form-error small" style={{ margin: 2 }}>{s.last_error}</div>}
                    </td>
                    <td className="mono">{s.cron}</td>
                    <td><StatusBadge status={s.enabled ? "ACTIVE" : "PAUSED"} /></td>
                    <td>{fmtDate(s.next_run_at)}</td>
                    <td>
                      {s.last_run_id ? (
                        <Link to={`/runs/${s.last_run_id}`} className="mono">{s.last_run_id.slice(0, 8)}…</Link>
                      ) : (
                        <span className="muted">—</span>
                      )}
                      <div className="muted small">{fmtDate(s.last_run_at)}</div>
                    </td>
                    <td>
                      {canOperate && (
                        <span className="row">
                          <button
                            type="button"
                            className="btn btn-secondary btn-sm"
                            onClick={() => void act(() => api.setScheduleEnabled(s.id, !s.enabled))}
                          >
                            {s.enabled ? "Pause" : "Resume"}
                          </button>
                          <ConfirmButton
                            label="Delete"
                            confirmLabel="Confirm delete"
                            onConfirm={() => void act(() => api.deleteSchedule(s.id))}
                          />
                        </span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}
```

## web/src/pages/workflow-canvas.tsx

```tsx
import { useEffect, useRef, useState, type PointerEvent } from "react";

export const NODE_W = 176;
export const PORT_Y = 40;

export interface Row {
  key: number;
  id: string;
  type: string;
  dependsOn: string[];
  timeout: string;
  maxAttempts: string;
  inputJson: string;
  x: number;
  y: number;
}

interface CanvasProps {
  rows: Row[];
  selectedKey: number | null;
  onSelect: (key: number) => void;
  onMove: (key: number, x: number, y: number) => void;
  onConnect: (fromId: string, toKey: number) => void;
}

export function WorkflowCanvas({ rows, selectedKey, onSelect, onMove, onConnect }: CanvasProps) {
  const ref = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState({ w: 860, h: 340 });
  const [drag, setDrag] = useState<{ key: number; dx: number; dy: number } | null>(null);
  const [connect, setConnect] = useState<{ fromKey: number; x: number; y: number } | null>(null);

  useEffect(() => {
    const measure = () => {
      if (ref.current) setSize({ w: ref.current.clientWidth, h: ref.current.clientHeight });
    };
    measure();
    window.addEventListener("resize", measure);
    return () => window.removeEventListener("resize", measure);
  }, []);

  const toCanvas = (clientX: number, clientY: number) => {
    const rect = ref.current?.getBoundingClientRect();
    if (!rect) return { x: 0, y: 0 };
    return { x: clientX - rect.left, y: clientY - rect.top };
  };

  const onNodePointerDown = (e: PointerEvent, row: Row) => {
    if ((e.target as HTMLElement).dataset.port) return;
    onSelect(row.key);
    const p = toCanvas(e.clientX, e.clientY);
    setDrag({ key: row.key, dx: p.x - row.x, dy: p.y - row.y });
    (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
  };

  const onPointerMove = (e: PointerEvent) => {
    const p = toCanvas(e.clientX, e.clientY);
    if (drag) {
      onMove(drag.key, Math.max(0, Math.min(size.w - NODE_W, p.x - drag.dx)), Math.max(0, Math.min(size.h - 70, p.y - drag.dy)));
    }
    if (connect) setConnect({ ...connect, x: p.x, y: p.y });
  };

  const onPointerUp = (e: PointerEvent) => {
    if (connect) {
      const target = (e.target as HTMLElement).closest<HTMLElement>("[data-input-key]");
      if (target) {
        const from = rows.find((r) => r.key === connect.fromKey);
        const toKey = Number(target.dataset.inputKey);
        if (from && toKey !== connect.fromKey) onConnect(from.id.trim(), toKey);
      }
      setConnect(null);
    }
    setDrag(null);
  };

  const byId = new Map(rows.map((r) => [r.id.trim(), r]));
  const edges: { x1: number; y1: number; x2: number; y2: number; key: string }[] = [];
  for (const row of rows) {
    for (const dep of row.dependsOn) {
      const src = byId.get(dep);
      if (src) edges.push({ x1: src.x + NODE_W, y1: src.y + PORT_Y, x2: row.x, y2: row.y + PORT_Y, key: `${dep}->${row.id}` });
    }
  }
  const connectRow = connect ? rows.find((r) => r.key === connect.fromKey) : undefined;

  return (
    <div
      ref={ref}
      className="wf-canvas"
      onPointerMove={onPointerMove}
      onPointerUp={onPointerUp}
      role="application"
      aria-label="Workflow canvas. Drag steps to move them. Drag from a step's right dot to another step to connect them."
    >
      <svg className="wf-canvas-svg" viewBox={`0 0 ${size.w} ${size.h}`} preserveAspectRatio="none" aria-hidden="true">
        <defs>
          <marker id="wf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M0 0L10 5L0 10z" fill="var(--border-strong)" />
          </marker>
        </defs>
        {edges.map((e) => (
          <line key={e.key} x1={e.x1} y1={e.y1} x2={e.x2} y2={e.y2} stroke="var(--border-strong)" strokeWidth="1.6" markerEnd="url(#wf-arrow)" />
        ))}
        {connect && connectRow && (
          <line
            x1={connectRow.x + NODE_W} y1={connectRow.y + PORT_Y} x2={connect.x} y2={connect.y}
            stroke="var(--primary)" strokeWidth="1.8" strokeDasharray="5 4"
          />
        )}
      </svg>
      {rows.map((row) => (
        <div
          key={row.key}
          data-node-key={row.key}
          className="wf-node"
          style={{
            left: row.x,
            top: row.y,
            width: NODE_W,
            borderColor: selectedKey === row.key ? "var(--primary)" : undefined,
            boxShadow: selectedKey === row.key ? "0 0 0 2px var(--primary-soft)" : undefined,
          }}
          onPointerDown={(e) => onNodePointerDown(e, row)}
        >
          <div
            data-input-key={row.key}
            data-testid={`port-in-${row.key}`}
            className="wf-port wf-port-in"
            title="Drop connection here"
          />
          <div className="wf-node-title">{row.id.trim() || "unnamed step"}</div>
          <div className="wf-node-type">{row.type.trim() || "—"}</div>
          <div
            data-port="out"
            data-testid={`port-out-${row.key}`}
            className="wf-port wf-port-out"
            title="Drag to connect to another step"
            onPointerDown={(e) => {
              e.stopPropagation();
              onSelect(row.key);
              const p = toCanvas(e.clientX, e.clientY);
              setConnect({ fromKey: row.key, x: p.x, y: p.y });
            }}
          />
        </div>
      ))}
      {rows.length === 0 && (
        <p className="muted" style={{ position: "absolute", left: 16, top: 12 }}>Add a step to begin.</p>
      )}
    </div>
  );
}
```

## web/src/styles.css

```css
/*
 * Latch UI — Enterprise SaaS design system.
 * Centralized tokens (light + dark). No gradients, no violet.
 * 80% neutrals / 15% primary / 5% semantic. Hairline borders, flat surfaces.
 */

:root,
[data-theme="light"] {
  /* Neutrals (Slate) */
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-2: #f1f5f9;
  --surface-3: #e2e8f0;
  --sidebar-bg: #f1f5f9;
  --sidebar-card: #0f172a;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;
  --text: #0f172a;
  --muted: #64748b;
  --faint: #94a3b8;

  /* Primary (blue) */
  --primary: #2563eb;
  --primary-hover: #1d4ed8;
  --primary-ink: #ffffff;
  --primary-soft: rgba(37, 99, 235, 0.09);

  /* Semantic */
  --critical: #dc2626;
  --critical-bg: #fdecec;
  --warning: #d97706;
  --warning-bg: #fef3c7;
  --success: #15803d;
  --success-bg: #e4f6ec;
  --info: #0284c7;
  --info-bg: #e0f2fe;
  --neutral: #64748b;
  --neutral-bg: #f1f5f9;

  --radius: 8px;
  --panel-radius: 12px;
}

[data-theme="dark"] {
  --bg: #0b1220;
  --surface: #111827;
  --surface-2: #1e293b;
  --surface-3: #263244;
  --sidebar-bg: #0f172a;
  --sidebar-card: #1e293b;
  --border: #263244;
  --border-strong: #334155;
  --text: #f1f5f9;
  --muted: #94a3b8;
  --faint: #64748b;

  --primary: #60a5fa;
  --primary-hover: #93c5fd;
  --primary-ink: #0b1220;
  --primary-soft: rgba(96, 165, 250, 0.14);

  --critical: #f87171;
  --critical-bg: rgba(220, 38, 38, 0.16);
  --warning: #fbbf24;
  --warning-bg: rgba(217, 119, 6, 0.16);
  --success: #4ade80;
  --success-bg: rgba(21, 128, 61, 0.18);
  --info: #38bdf8;
  --info-bg: rgba(2, 132, 199, 0.16);
  --neutral: #94a3b8;
  --neutral-bg: rgba(100, 116, 139, 0.16);
}

* { box-sizing: border-box; }
html, body, #root { height: 100%; }

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: ui-sans-system, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
    "Helvetica Neue", Arial, sans-serif;
  font-size: 14.5px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}

code, pre, .mono {
  font-family: ui-monospace, "SF Mono", "Cascadia Code", Consolas, monospace;
  font-size: 12.5px;
}

a { color: var(--primary); text-underline-offset: 3px; }
a:hover { color: var(--primary-hover); }

::selection { background: var(--primary); color: var(--primary-ink); }
:focus-visible { outline: 2px solid var(--primary); outline-offset: 2px; }

.skip-link {
  position: absolute; left: -9999px; top: 0;
  background: var(--primary); color: var(--primary-ink);
  padding: 8px 14px; z-index: 50; border-radius: 0 0 8px 0;
}
.skip-link:focus { left: 0; top: 0; }

/* ---------- Sidebar ---------- */
.shell { display: flex; min-height: 100vh; width: 100%; }

.sidebar {
  width: 260px;
  flex: 0 0 260px;
  background: var(--sidebar-bg);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 22px 16px 16px;
  position: sticky;
  top: 0;
  height: 100vh;
}

.brand { display: flex; align-items: center; gap: 10px; padding: 0 8px 20px; color: var(--text); }
.brand-name { font-size: 20px; font-weight: 700; letter-spacing: -0.02em; }
.brand-version { color: var(--faint); font-size: 11px; font-weight: 500; margin-top: 4px; }

.sidebar nav { display: flex; flex-direction: column; gap: 2px; }
.nav-link {
  display: flex;
  align-items: center;
  gap: 12px;
  color: var(--muted);
  text-decoration: none;
  padding: 10px 12px;
  border-radius: var(--radius);
  font-size: 14px;
  font-weight: 500;
  transition: background-color 0.12s ease, color 0.12s ease;
}
.nav-link .nav-icon { display: inline-flex; opacity: 0.8; }
.nav-link .nav-chevron { margin-left: auto; display: inline-flex; opacity: 0.4; }
.nav-link:hover { color: var(--text); background: var(--surface); }
.nav-link.active { color: var(--primary-ink); background: var(--primary); font-weight: 600; }
.nav-link.active .nav-icon, .nav-link.active .nav-chevron { opacity: 1; }
.nav-link.active:hover { color: var(--primary-ink); background: var(--primary-hover); }

.sidebar-card {
  margin-top: auto;
  background: var(--sidebar-card);
  border-radius: var(--panel-radius);
  padding: 18px;
  color: #f8fafc;
}
.sidebar-card-title { font-size: 14px; font-weight: 650; line-height: 1.4; }
.sidebar-card-sub { font-size: 12.5px; color: #94a3b8; margin-top: 4px; line-height: 1.5; font-variant-numeric: tabular-nums; }
.sidebar-card-btn {
  display: inline-block;
  margin-top: 14px;
  background: #ffffff;
  color: #0f172a;
  text-decoration: none;
  font-size: 12.5px;
  font-weight: 650;
  padding: 7px 16px;
  border-radius: 999px;
  transition: background-color 0.12s ease;
}
.sidebar-card-btn:hover { background: #e2e8f0; color: #0f172a; text-decoration: none; }

.profile {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 14px 8px 2px;
  border-top: 1px solid var(--border);
  margin-top: 16px;
}
.avatar {
  flex: 0 0 auto;
  width: 38px; height: 38px;
  border-radius: 50%;
  background: var(--primary-soft);
  color: var(--primary);
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 13px; font-weight: 700;
}
.profile-name { font-size: 13.5px; font-weight: 650; line-height: 1.25; }
.profile-role { font-size: 12px; color: var(--muted); line-height: 1.3; text-transform: capitalize; }
.profile-signout {
  margin-left: auto;
  background: none; border: none; cursor: pointer;
  color: var(--faint); padding: 6px; border-radius: var(--radius);
  display: inline-flex;
}
.profile-signout:hover { color: var(--text); background: var(--surface); }
.theme-row { display: flex; gap: 8px; padding: 10px 8px 0; }
.theme-btn {
  flex: 1;
  display: inline-flex; align-items: center; justify-content: center; gap: 7px;
  background: var(--surface); color: var(--muted);
  border: 1px solid var(--border); border-radius: var(--radius);
  padding: 7px 10px; font: inherit; font-size: 12.5px; font-weight: 550; cursor: pointer;
}
.theme-btn:hover { color: var(--text); border-color: var(--border-strong); }

/* ---------- Main / topbar (full width) ---------- */
.main { flex: 1; min-width: 0; width: 100%; padding: 22px 28px 44px; }
.topbar { display: flex; align-items: center; gap: 14px; margin-bottom: 22px; }
.greeting { font-size: 23px; font-weight: 700; letter-spacing: -0.02em; margin: 0; color: var(--text); }
.topbar-search { margin-left: auto; position: relative; width: 280px; max-width: 44vw; }
.topbar-search svg { position: absolute; left: 12px; top: 50%; transform: translateY(-50%); color: var(--faint); pointer-events: none; }
.topbar-search input {
  width: 100%;
  height: 38px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface);
  padding: 8px 16px 8px 38px;
  font-size: 13.5px;
  min-height: 0;
}
.topbar-search input:hover { border-color: var(--border-strong); }
.topbar-search input:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-soft);
  outline: none;
}
.topbar-icon-btn {
  flex: 0 0 auto;
  width: 38px; height: 38px; border-radius: 999px;
  border: 1px solid var(--border); background: var(--surface);
  color: var(--muted); cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center;
}
.topbar-icon-btn:hover { color: var(--text); border-color: var(--border-strong); }

@media (max-width: 820px) {
  .shell { flex-direction: column; }
  .sidebar { width: auto; flex: none; height: auto; position: static; }
  .sidebar nav { flex-direction: row; flex-wrap: wrap; }
  .sidebar-card { display: none; }
  .main { padding: 16px 14px 40px; }
  .topbar-search { max-width: 36vw; }
}

/* ---------- Typography & panels ---------- */
h1 { font-size: 22px; margin: 0 0 4px; font-weight: 700; letter-spacing: -0.02em; color: var(--text); }
h2 { font-size: 16px; margin: 0 0 10px; font-weight: 700; letter-spacing: -0.01em; }
.subtitle { color: var(--muted); margin: 0 0 20px; font-size: 14px; }
.section-title { margin-top: 28px; }
.muted { color: var(--muted); }
.small { font-size: 12.5px; }
.row { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
.spacer { flex: 1; }

.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--panel-radius);
  padding: 20px 22px;
  margin-bottom: 16px;
}
.panel-head { display: flex; align-items: flex-start; gap: 12px; margin-bottom: 12px; }
.panel-head h2 { margin: 0; }
.panel-head .panel-sub { color: var(--primary); font-size: 12.5px; font-weight: 600; }
.panel-head a { font-size: 13px; font-weight: 600; text-decoration: none; }
.panel-head a:hover { text-decoration: underline; }

/* Stat cards */
.grid-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 16px; margin-bottom: 18px; }
.stat-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--panel-radius);
  padding: 18px 20px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.stat-icon {
  flex: 0 0 auto;
  width: 52px; height: 52px;
  border-radius: 50%;
  background: var(--primary-soft);
  color: var(--primary);
  display: inline-flex; align-items: center; justify-content: center;
}
.stat-label { color: var(--muted); font-size: 13px; font-weight: 500; }
.stat-value { font-size: 25px; font-weight: 750; letter-spacing: -0.02em; line-height: 1.2; font-variant-numeric: tabular-nums; color: var(--text); }
.stat-delta { display: inline-flex; align-items: center; gap: 4px; font-size: 12px; font-weight: 600; margin-top: 2px; }
.stat-delta.up { color: var(--success); }
.stat-delta.down { color: var(--critical); }
.stat-delta.flat { color: var(--muted); font-weight: 500; }

/* Tables */
table.table { width: 100%; border-collapse: collapse; font-size: 14px; }
.table th, .table td {
  text-align: left;
  padding: 12px 12px;
  border-bottom: 1px solid var(--border);
  vertical-align: middle;
  font-variant-numeric: tabular-nums;
}
.table th { color: var(--muted); font-weight: 500; font-size: 12.5px; border-bottom: none; padding-bottom: 8px; }
.table tbody tr:last-child td { border-bottom: none; }
.table tbody tr:hover { background: var(--surface-2); }
.table-wrap { overflow-x: auto; }

/* Semantic status badges (tinted backgrounds, text always present) */
.badge {
  display: inline-flex;
  align-items: center;
  padding: 3px 11px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  background: var(--neutral-bg);
  color: var(--neutral);
}
.badge-completed, .badge-online, .badge-published, .badge-active { background: var(--success-bg); color: var(--success); }
.badge-failed, .badge-dead_letter, .badge-revoked { background: var(--critical-bg); color: var(--critical); }
.badge-running, .badge-ready { background: var(--info-bg); color: var(--info); }
.badge-retrying, .badge-waiting, .badge-pending { background: var(--warning-bg); color: var(--warning); }
.badge-cancelled, .badge-timed_out, .badge-stale, .badge-offline { background: var(--neutral-bg); color: var(--neutral); }

/* ---------- Buttons & forms ---------- */
.btn {
  appearance: none;
  border: 1px solid var(--primary);
  border-radius: var(--radius);
  padding: 8px 16px;
  min-height: 36px;
  font: inherit;
  font-size: 13.5px;
  font-weight: 600;
  cursor: pointer;
  background: var(--primary);
  color: var(--primary-ink);
  display: inline-flex; align-items: center; justify-content: center; gap: 6px;
  transition: background-color 0.12s ease, border-color 0.12s ease, color 0.12s ease;
}
.btn:hover:not(:disabled) { background: var(--primary-hover); border-color: var(--primary-hover); }
.btn:disabled { opacity: 0.45; cursor: not-allowed; }
.btn-secondary {
  background: var(--surface);
  color: var(--text);
  border-color: var(--border-strong);
}
.btn-secondary:hover:not(:disabled) { background: var(--surface-2); border-color: var(--border-strong); }
.btn-ghost { background: transparent; color: var(--muted); border-color: transparent; }
.btn-ghost:hover:not(:disabled) { color: var(--text); background: var(--surface-2); }
.btn-danger {
  background: var(--surface);
  color: var(--critical);
  border-color: var(--border-strong);
}
.btn-danger:hover:not(:disabled) { background: var(--critical-bg); border-color: transparent; }
.btn-block { width: 100%; }
.btn-sm { padding: 4px 11px; min-height: 29px; font-size: 12.5px; }
.confirm-inline { display: inline-flex; gap: 6px; align-items: center; }

.field { display: flex; flex-direction: column; gap: 5px; margin-bottom: 12px; font-size: 13.5px; font-weight: 550; color: var(--text); }
input, select, textarea {
  font: inherit;
  font-size: 13.5px;
  background: var(--surface);
  color: var(--text);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius);
  padding: 8px 11px;
  min-height: 36px;
  width: 100%;
  transition: border-color 0.12s ease, box-shadow 0.12s ease;
}
input:hover, select:hover, textarea:hover { border-color: var(--faint); }
input:focus, select:focus, textarea:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-soft);
}
textarea { min-height: 120px; resize: vertical; }
.form-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 0 14px; }

/* ---------- States ---------- */
.state-box {
  border: 1px dashed var(--border-strong);
  border-radius: var(--panel-radius);
  padding: 26px;
  display: flex; flex-direction: column; gap: 9px; align-items: flex-start;
  color: var(--muted);
  background: var(--surface);
  font-size: 14px;
}
.state-box.error { border: 1px solid var(--critical); color: var(--text); }
.spinner {
  width: 18px; height: 18px; border-radius: 50%;
  border: 2px solid var(--primary-soft); border-top-color: var(--primary);
  animation: spin 0.8s linear infinite;
  display: inline-block;
}
@keyframes spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .spinner { animation: none; } }

.banner {
  border: 1px solid var(--border);
  border-left: 4px solid var(--success);
  border-radius: var(--radius);
  padding: 11px 15px;
  margin-bottom: 16px;
  background: var(--surface);
  display: flex; gap: 10px; align-items: center; flex-wrap: wrap;
  font-size: 13.5px; font-weight: 550;
}
.banner-error { border-left-color: var(--critical); }
.form-error { color: var(--critical); font-weight: 600; margin: 0 0 12px; font-size: 13.5px; }

/* ---------- Login ---------- */
.login-wrap { min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px; background: var(--bg); }
.login-card {
  width: min(400px, 100%);
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--panel-radius);
  padding: 32px;
}
.login-card h1 { font-size: 21px; }
.tabs { display: flex; gap: 2px; margin: 18px 0 22px; border-bottom: 1px solid var(--border); }
.tab-btn {
  background: none; border: none; color: var(--muted); font: inherit; font-size: 14px; cursor: pointer;
  padding: 9px 12px; border-bottom: 2px solid transparent; font-weight: 600; margin-bottom: -1px;
}
.tab-btn:hover { color: var(--text); }
.tab-btn.active { color: var(--primary); border-bottom-color: var(--primary); }

/* ---------- Timeline ---------- */
.timeline { list-style: none; margin: 0; padding: 0; }
.timeline li { padding: 10px 0; border-bottom: 1px solid var(--border); display: flex; gap: 12px; font-size: 13.5px; }
.timeline li:last-child { border-bottom: none; }
.timeline .dot { flex: 0 0 auto; width: 8px; height: 8px; border-radius: 50%; background: var(--primary); margin-top: 8px; }
.timeline .when { color: var(--faint); font-size: 12px; white-space: nowrap; font-variant-numeric: tabular-nums; }

/* ---------- Modal ---------- */
.modal-backdrop {
  position: fixed; inset: 0; background: rgba(15, 23, 42, 0.45);
  display: flex; align-items: flex-start; justify-content: center;
  padding: 40px 16px; z-index: 40; overflow-y: auto;
}
.modal {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--panel-radius);
  width: min(740px, 100%); padding: 22px 24px;
}
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }

.json-view {
  margin: 0; padding: 12px 14px; background: var(--surface-2); border: 1px solid var(--border);
  border-radius: var(--radius); overflow-x: auto; max-height: 320px; overflow-y: auto; white-space: pre; font-size: 12.5px;
}
details.json-details summary { cursor: pointer; color: var(--primary); font-size: 12.5px; font-weight: 600; }

.kv-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px 26px; }
.kv-grid dt { color: var(--muted); font-size: 12.5px; font-weight: 500; }
.kv-grid dd { margin: 2px 0 0; font-weight: 600; font-size: 14px; word-break: break-word; }

/* Pagination */
.pager { display: flex; gap: 6px; align-items: center; justify-content: flex-end; margin-top: 16px; flex-wrap: wrap; }
.pager .pager-info { margin-right: auto; color: var(--muted); font-size: 13px; }
.pager-btn {
  min-width: 34px; height: 34px; padding: 0 10px;
  border-radius: var(--radius); border: 1px solid var(--border);
  background: var(--surface); color: var(--muted);
  font: inherit; font-size: 13px; font-weight: 550; cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center;
  font-variant-numeric: tabular-nums;
}
.pager-btn:hover:not(:disabled) { color: var(--text); border-color: var(--border-strong); }
.pager-btn:disabled { opacity: 0.4; cursor: not-allowed; }
.pager-btn.current { background: var(--primary); color: var(--primary-ink); border-color: var(--primary); font-weight: 650; }
.pager-ellipsis { color: var(--faint); padding: 0 2px; }

.filters { display: flex; gap: 10px; align-items: flex-end; flex-wrap: wrap; margin-bottom: 14px; }
.filters .field { margin-bottom: 0; min-width: 170px; }

.secret-box {
  background: var(--surface-2); border: 1px solid var(--border-strong); border-radius: var(--radius);
  padding: 9px 11px; word-break: break-all;
}

/* ---------- Workflow canvas ---------- */
.wf-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 340px;
  gap: 16px;
  align-items: start;
}
@media (max-width: 980px) {
  .wf-layout { grid-template-columns: 1fr; }
}
.wf-canvas {
  position: relative;
  height: 360px;
  border: 1px solid var(--border);
  border-radius: var(--panel-radius);
  background-color: var(--surface);
  background-image: radial-gradient(circle, var(--border) 1px, transparent 1px);
  background-size: 22px 22px;
  overflow: hidden;
  touch-action: none;
}
.wf-canvas-svg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}
.wf-node {
  position: absolute;
  background: var(--surface);
  border: 1.5px solid var(--border-strong);
  border-radius: 10px;
  padding: 9px 12px 11px;
  cursor: grab;
  user-select: none;
  touch-action: none;
}
.wf-node:active { cursor: grabbing; }
.wf-node-title { font-size: 13px; font-weight: 650; color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.wf-node-type { font-size: 11.5px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.wf-port {
  position: absolute;
  top: 34px;
  width: 13px;
  height: 13px;
  border-radius: 50%;
  background: var(--surface);
  border: 2px solid var(--primary);
  transform: translateY(-50%);
  z-index: 2;
}
.wf-port-in { left: -8px; cursor: crosshair; }
.wf-port-out { right: -8px; cursor: crosshair; }
.wf-port:hover { background: var(--primary); }
.wf-inspector {
  border: 1px solid var(--border);
  border-radius: var(--panel-radius);
  padding: 16px 18px;
  background: var(--surface);
  max-height: 560px;
  overflow-y: auto;
}
.nav-count {
  margin-left: auto;
  background: var(--warning-bg);
  color: var(--warning);
  font-size: 11px;
  font-weight: 700;
  border-radius: 999px;
  padding: 1px 8px;
  font-variant-numeric: tabular-nums;
}
.nav-link.active .nav-count { background: rgba(255, 255, 255, 0.25); color: #fff; }
```

## web/src/types.ts

```ts
export interface Tenant {
  id: string;
  name: string;
  slug: string;
  created_at: string | null;
}

export interface User {
  id: string;
  tenant_id: string;
  email: string;
  role: "admin" | "operator" | "viewer";
  is_active?: boolean;
  is_platform_admin?: boolean;
  created_at?: string | null;
}

export interface Me {
  tenant: Tenant;
  user: User;
  via?: string;
}

export interface Paged<T> {
  items: T[];
  total: number;
  limit: number;
  offset: number;
}

export interface ActivitySpec {
  id: string;
  type: string;
  depends_on?: string[];
  input?: Record<string, unknown>;
  timeout_seconds?: number;
  max_attempts?: number;
  retry?: Record<string, unknown>;
}

export interface Definition {
  id: string;
  tenant_id: string;
  workflow_id: string;
  version: number;
  name: string;
  description: string | null;
  timeout_seconds: number | null;
  definition: { activities: ActivitySpec[]; [k: string]: unknown };
  hash: string;
  activity_count: number;
  created_at: string | null;
}

export interface Activity {
  id: string;
  activity_id: string;
  type: string;
  status: string;
  attempt: number;
  max_attempts: number;
  depends_on: string[];
  input: Record<string, unknown>;
  output: Record<string, unknown> | null;
  error: string | null;
  error_code: string | null;
  worker_id: string | null;
  fencing_token: number;
  next_attempt_at: string | null;
  lease_expires_at: string | null;
  created_at: string | null;
  updated_at: string | null;
  started_at: string | null;
  finished_at: string | null;
  run_id?: string;
  workflow_id?: string | null;
  signal?: string | null;
  signal_deadline_at?: string | null;
}

export interface Run {
  id: string;
  tenant_id: string;
  definition_id: string;
  workflow_id: string;
  version: number;
  status: string;
  input: Record<string, unknown>;
  output: Record<string, unknown> | null;
  error: string | null;
  idempotency_key: string | null;
  cancel_requested: boolean;
  deadline_at: string | null;
  created_at: string | null;
  started_at: string | null;
  finished_at: string | null;
  updated_at: string | null;
  activities?: Activity[];
  activity_count?: number;
}

export interface RunEvent {
  id: number;
  run_id: string;
  activity_id: string | null;
  type: string;
  from_status: string | null;
  to_status: string | null;
  actor: string;
  worker_id: string | null;
  message: string | null;
  payload: Record<string, unknown>;
  created_at: string | null;
}

export interface Worker {
  worker_id: string;
  tenant_id: string | null;
  host: string;
  pid: number;
  concurrency: number;
  status: string;
  metadata: Record<string, unknown>;
  last_heartbeat_at: string | null;
  started_at: string | null;
  heartbeat_age_seconds: number | null;
}

export interface QueueHealth {
  counts: Record<string, number>;
  dead_letter: number;
  retrying: number;
  running: number;
  ready: number;
  oldest_ready_at: string | null;
  tenants: { tenant_id: string; ready: number; running: number; dead_letter: number }[];
}

export interface Usage {
  tenant: Tenant;
  definitions: number;
  runs_by_status: Record<string, number>;
  workers_active: number;
  api_keys_active: number;
  dead_letter: number;
  quotas?: {
    max_runs_per_day: number;
    max_active_runs: number;
    runs_today: number;
    active_runs: number;
  };
}

export interface ApiKey {
  id: string;
  name: string;
  prefix: string;
  role: string;
  created_at: string | null;
  last_used_at: string | null;
  expires_at: string | null;
  revoked_at: string | null;
  revoked: boolean;
  api_key?: string;
}

export interface TenantSummary {
  id: string;
  name: string;
  slug: string;
  created_at: string | null;
  suspended: boolean;
  suspended_at: string | null;
  max_runs_per_day: number;
  max_active_runs: number;
  user_count: number;
  run_count: number;
}

export interface NotificationChannel {
  id: string;
  tenant_id: string;
  name: string;
  kind: string;
  target: string;
  events: string[];
  enabled: boolean;
  has_secret: boolean;
  created_at: string | null;
}

export interface Schedule {
  id: string;
  tenant_id: string;
  workflow_id: string;
  version: number | null;
  cron: string;
  input: Record<string, unknown>;
  enabled: boolean;
  next_run_at: string | null;
  last_run_at: string | null;
  last_run_id: string | null;
  last_error: string | null;
  created_at: string | null;
  updated_at: string | null;
}

export interface OutboxRow {
  id: string;
  aggregate_type: string;
  aggregate_id: string;
  event_type: string;
  payload: Record<string, unknown>;
  status: string;
  attempts: number;
  created_at: string | null;
  published_at: string | null;
}
```

## web/src/vite-env.d.ts

```ts
/// <reference types="vite/client" />
```

## web/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "skipLibCheck": true,
    "noEmit": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src", "vite.config.ts"]
}
```

## web/vite.config.ts

```ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: { host: "127.0.0.1", port: 5173 },
  preview: { host: "0.0.0.0", port: 4173 },
});
```


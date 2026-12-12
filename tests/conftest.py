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

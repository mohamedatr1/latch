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

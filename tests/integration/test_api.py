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

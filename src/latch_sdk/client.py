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

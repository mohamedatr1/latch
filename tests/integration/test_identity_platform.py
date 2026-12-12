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

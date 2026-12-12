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

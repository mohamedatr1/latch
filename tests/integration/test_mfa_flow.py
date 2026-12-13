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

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

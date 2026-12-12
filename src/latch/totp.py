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

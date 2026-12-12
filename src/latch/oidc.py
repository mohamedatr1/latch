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

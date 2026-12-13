# Latch — Final Closure Audit (Round 3)

Baseline: `b6c53f4`. Method: direct code inspection before any modification this round. Each finding names the exact location and the test that must prove its correction.

## Confirmed defects

### C1 — Rate limiter fails open on database errors (HIGH)
`src/latch/api.py` `_db_rate_limited()` (~line 179): `except Exception: log...; return False` — a database outage silently disables **all** rate limiting including login/token/MFA/reset abuse protection, and the log line includes raw `str(exc)` (connection details). No failure metrics.
**Proof required:** auth-sensitive paths return 503 `RATE_LIMIT_UNAVAILABLE` when the limiter DB is unavailable; non-sensitive paths fail open with a counter; two app instances sharing the DB enforce one shared limit; concurrent increments are exact. Tests: `tests/integration/test_rate_limiting.py`.

### C2 — `/health/ready` leaks exception text (MEDIUM)
`src/latch/api.py:544`: readiness error response includes `"detail": str(exc)` — database hostnames/DSN fragments/SQL errors to unauthenticated callers.
**Fix:** controlled `{status, database}` body only; detail logged server-side with type-only classification. Test: broken-DB readiness returns 503 with no internal markers.

### C3 — MFA client-type reclassification (HIGH)
`src/latch/api.py:712` (mfa_verify): `machine = request.headers.get("X-Latch-Client") == "machine"` — anyone holding a *browser* MFA ticket can self-declare machine flow and receive a bearer token. The ticket is not bound to the flow that issued it.
**Fix:** `mfa_tickets.flow` column set at issuance (`browser` from /auth/login, `machine` from /auth/token); verify enforces the bound flow (browser tickets never yield tokens; machine tickets require the machine header). Tests: cross-flow attempts in `test_identity_platform.py`.

### C4 — No password-reset flow (MEDIUM, spec gap)
No reset endpoints exist; accounts with forgotten passwords require DB surgery. Spec §12 expects reset tests.
**Fix:** request (always generic 200) → single-use hashed token (30 min) delivered only via configured SMTP → confirm (revokes all sessions). Tests with captured SMTP.

### C5 — Outbound HTTP lacks an overall deadline and header bounds (MEDIUM)
`src/latch/httpsec.py` `safe_request`: per-operation timeout exists, but there is no monotonic overall deadline across DNS/connect/TLS/write/read, no header-size bound, and chunked framing is treated as raw body. A slow-drip server can hold a worker thread far beyond the configured timeout.
**Fix:** monotonic deadline shared by all phases, header block cap, bounded body (already), slow/oversized socket tests in `tests/unit/test_httpsec.py`.

### C6 — Version drift (MEDIUM)
`pyproject.toml` = 1.4.0, `src/latch/__init__.py` = 1.0.0, `src/latch_sdk/__init__.py` = 1.0.0, FastAPI title version hard-coded `1.0.0` (`api.py:159`), TS package = 1.4.0. `scripts/check_versions.py` + CI step will fail on drift; single source = importlib metadata from pyproject.

### C7 — Unauthenticated `/metrics` (LOW)
Prometheus exposition is aggregate-only but unauthenticated. Restrict to a configured metrics token (`LATCH_METRICS_TOKEN`) or any authenticated principal; document scraper auth.

### C8 — Production startup validation gaps (MEDIUM)
Refusal exists for cookie/CORS/OIDC-HTTPS, but not for: `memory` rate-limit backend in production, session TTL > 30 days in production, or invalid `LATCH_ENVIRONMENT`. Fix + startup tests.

## Already-verified areas (regression-guarded, no change planned)
Fencing on complete/fail/heartbeat/park writes; SKIP LOCKED claiming; lease expiry + reconciler; transactional outbox with stable event IDs; tenant isolation across all routers; OIDC PKCE/nonce/JWKS/iss-aud-exp-azp checks; SSRF pinned-IP connector (round 2); cookie+CSRF browser auth (round 2).

## Documentation inconsistencies found
- `FINAL_RELEASE_REPORT.md` gate table predates round-3 fixes (rewritten this round).
- `SECURITY.md` known-limitations mentioned limiter fail-open for all paths (now auth-sensitive fail-closed).
- No password-reset documentation existed (feature absent).

## Remediation order
Rate-limit policy + module extraction → health/metrics hardening → MFA flow binding (+migration) → password reset (+migration) → httpsec deadline/headers → version unification + CI drift check → production config refusal → tests → docs (`FINAL_RELEASE_REPORT.md`, `REMAINING_RISKS.md`) → full verification → release v1.5.0.

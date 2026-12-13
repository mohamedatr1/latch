# Latch — Final Release Report (v1.5.0, identity/session/network closure)

Supersedes the previous round's report. Audit trail: `FINAL_CLOSURE_AUDIT.md`. Residual risks: `REMAINING_RISKS.md`. Statuses: **VERIFIED** · **PARTIALLY VERIFIED** · **NOT VERIFIED** · **BLOCKED**.

## Acceptance gates

| Gate | Status | Evidence |
|---|---|---|
| Browser responses contain no session bearer tokens | **VERIFIED** | Browser login/bootstrap/MFA-verify return tenant/user only (`include_token=False` default); tests assert `"access_token" not in` browser responses (`test_browser_auth.py`, `test_identity_platform.py`, `test_api.py`). Machine flow is a separate contract: `POST /api/v1/auth/token`. |
| No token in browser storage or URLs | **VERIFIED** | Frontend grep-clean for token storage (theme pref only); OIDC callback redirects to clean `frontend_url/` with HttpOnly cookie, no query token (asserted in tests). |
| Production cookie config fails closed | **VERIFIED** | Startup raises `RuntimeError` for insecure cookie/CORS/OIDC-HTTPS/session-TTL/memory-limiter configs; tests cover each refusal + one valid production config. |
| Sensitive rate limiting fails safely | **VERIFIED** | `latch/ratelimit.py`: auth-sensitive paths → 503 `RATE_LIMIT_UNAVAILABLE` when the store is down; other paths fail open with failure counters (`/metrics` exposes them). Tests: outage during login (503, no leak), non-sensitive route still answered, shared limit across two app instances, exact concurrent increments (16 threads → 10 allow / 6 limited). |
| Health endpoints disclose no internals | **VERIFIED** | `/health/ready` returns only `{status, database}` (test asserts no DSN/host/detail leakage with a broken factory); `/health/live` is limiter-exempt and returns `{status, version}`; `/metrics` requires metrics-token or authenticated principal (401 unauthenticated — tested). |
| MFA cannot be reclassified by headers | **VERIFIED** | Tickets bound to issuing flow (`mfa_tickets.flow`); browser ticket + machine header still yields cookie-only response; machine ticket without header → 403 `FLOW_MISMATCH` and survives for correct retry; concurrent verify consumes atomically (exactly one winner). Tests in `test_mfa_flow.py`. |
| Password reset secure | **VERIFIED** | Generic 200s (no enumeration), hashed single-use 30-min tokens, SMTP-only delivery, confirm revokes all sessions; full flow + replay + old-password-dead tested with captured SMTP. |
| OIDC identity mapping correct | **VERIFIED** (stub IdP) | (issuer, subject) only — email linking removed; tampered signature, wrong nonce, unverified-email takeover, state reuse all rejected; PKCE S256 + code_verifier asserted at the token endpoint. Hosted-provider interop: **NOT VERIFIED** (no external IdP credentials in this environment). |
| Webhook SSRF enforced at connection boundary | **VERIFIED** | `latch/httpsec.py` pinned-IP connector: single resolution (rebinding flip test counts exactly one `getaddrinfo`), metadata/link-local always blocked, redirect-to-metadata not followed, oversized headers rejected, overall monotonic deadline (slow-body test), bounded response bodies, pinned-TLS test with local CA proves SNI/hostname verification survives IP pinning. |
| Webhook delivery contract | **VERIFIED** | Envelope carries stable `id` + `timestamp`; HMAC signing with rotation list (first secret signs); retries→FAILED visible; delivery tests assert signature + stable id across attempts. |
| Fencing protects all writes | **VERIFIED** | Complete/fail/heartbeat/park all guarded by (worker, fencing, lease); impersonation test (forged worker/wrong token → `lease_lost` on complete *and* fail); stale-worker-after-reclaim test from earlier rounds still green. |
| Worker recovery under real PostgreSQL | **VERIFIED** | Failure-injection subprocess kill → lease expiry → replacement worker completes (attempt 2, fencing 2). Claim rollback test proves no phantom attempts. |
| Tenant isolation | **VERIFIED** | Adversarial cross-tenant tests across runs/definitions/schedules/signals/quotas/notifications/platform. |
| Migrations | **VERIFIED** | 0001→0006 additive; up/down/up on scratch DBs locally and in CI; previous-release DB upgraded in place locally with data preserved. |
| Version consistency | **VERIFIED** | Single source (pyproject) → runtime `__version__` via importlib.metadata, FastAPI metadata, health payload, CLI `--version`, Python SDK, TS package. `scripts/check_versions.py` + unit test + CI step fail on drift. |
| LICENSE present | **VERIFIED** | MIT text at repo root matching pyproject declaration. |
| Clean deployment & backup restoration | **VERIFIED** (native) | `scripts/clean_install_test.py`: fresh venv + fresh DB + migrations + live workflow COMPLETED. Backup drill (seed→dump→restore→row counts) passes locally and in CI. |
| Docker deployment | **BLOCKED** | No Docker in this environment; Compose/Dockerfiles were intentionally removed earlier per owner direction — native deployment is the supported path. |
| systemd / Windows installer execution | **PARTIALLY VERIFIED** | `bash -n` in CI + PowerShell parser locally; not executed on a systemd host or a fresh Windows logon session here. |
| Full CI | **VERIFIED** | Backend (version consistency, lint/format/mypy, migrations, 113 tests, seed+backup drill, pip-audit, bash -n) + frontend (typecheck/build, TS SDK build) green on the release commit after the repo was made public: https://github.com/mohamedatr1/latch/actions/runs/49048796081 (an earlier infra outage — runners failing at provisioning with BlobNotFound log storage — recovered; see git history). Deployment-verification round (2026-12-13, commit `7a87699`): run 49132954680 success, frontend + backend — see `FINAL_DEPLOYMENT_REPORT.md`. |

## Commands run (final pass)

```
pytest tests -q                                   → 113 passed, 1 skipped
ruff check/format, mypy src/latch src/latch_sdk   → clean
pip-audit --strict                                → no known vulnerabilities
scripts/check_versions.py                         → all surfaces agree (1.5.0)
python scripts/browser_e2e.py                     → 8/8 steps (canvas drag/connect incl.)
python scripts/failure_injection.py               → recovered, attempt 2, fencing 2
python scripts/clean_install_test.py              → passed=true (fresh venv+DB+workflow)
python scripts/backup_restore_test.py             → PASS (seeded, local + CI)
node sdk/typescript/examples/demo.mjs             → COMPLETED (live API, /auth/token flow)
```

## Bugs found by this round's live testing (all fixed + regression-tested)

1. **204 responses rolled back transactions under uvicorn** (`JSONResponse(content=None)` emits a `null` body; uvicorn aborts mid-stream through BaseHTTPMiddleware *after* headers reached the client, so the DB commit never ran — deletes silently didn't persist). All 204s now use empty `Response`. Caught by the live SDK contract test; TestClient could not see it.
2. **CORS preflight rejected `X-CSRF-Token`** (header missing from allow-list → every browser POST failed in real browsers while tests passed). Regression test added.
3. **Session commit race**: auth session row committed only in dependency cleanup, which can run after the response reaches the client — the next request could 401. `_auth_response` now commits explicitly.
4. **Rate-limiter session-factory resolution** happened outside the failure-policy try block; resolution now occurs inside `ratelimit.check` so outages classify and fail closed correctly.

## Release decision

**READY** for native production deployment (HTTPS proxy, managed PostgreSQL, secrets via environment, backups tested). Remaining PARTIALLY/BLOCKED/NOT VERIFIED items are environmental (live provider credentials, systemd host execution, Docker), listed in `REMAINING_RISKS.md` — not code defects.

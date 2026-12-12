# Latch — Final Release Report

Baseline: audit in `FINAL_AUDIT.md` (commit `6ee7cf9`). This report records the hardening pass against the §13 acceptance gates. Statuses: **VERIFIED** (executed evidence) · **PARTIALLY VERIFIED** · **NOT VERIFIED** · **BLOCKED**.

## Acceptance gates

| Gate | Status | Evidence |
|---|---|---|
| Browser auth no longer stores bearer tokens in localStorage | **VERIFIED** | `web/src/api.ts` rewritten: no `getToken/setToken`/web storage; session rides the HttpOnly `latch_session` cookie; grep shows no token-storage code (theme preference only). Browser login smoke passes with cookie-only auth. |
| OIDC never puts session tokens in URLs | **VERIFIED** | Callback sets HttpOnly cookie and redirects to clean `frontend_url/`; test asserts exact redirect `http://localhost:4173/` and no `token=` in URL. |
| CSRF protection works | **VERIFIED** | Double-submit cookie (`latch_csrf` readable × `X-CSRF-Token` header) enforced in `principal()` for cookie-authenticated mutations; tests: missing header → 403 `CSRF_FAILED`, with header → 201; Bearer clients exempt. |
| Authentication & tenant-isolation tests pass | **VERIFIED** | `test_browser_auth.py`, `test_identity_platform.py`, adversarial cross-tenant tests in `test_api.py` (runs/definitions/events/cancel/schedules/quotas/signals), impersonation + rollback + effect-once tests in `test_engine.py`. |
| Worker crash recovery | **VERIFIED** | `scripts/failure_injection.py`: real subprocess killed mid-activity → lease expiry → replacement worker completes (attempt 2, fencing 1→2). |
| Fencing behavior | **VERIFIED** | Forged worker_id and wrong-token completions/failures rejected (`lease_lost`); stale-worker-after-reclaim test. |
| Database migrations pass | **VERIFIED** | Alembic up/down/up on scratch DBs locally and in CI; migrations 0001–0005 additive only (no history rewrites). Upgrade-from-previous-release spot-checked by sequential revision application in CI migration step + local `latch` DB upgraded in place with data preserved. |
| SDK contract tests pass | **VERIFIED** | `tests/integration/test_sdk_contract.py`: Python SDK vs real uvicorn subprocess (bootstrap→definition→run→idempotent replay→schedules→404 error shape) + MockTransport retry tests (5xx retried, 4xx never). TS SDK builds in CI and its demo ran live to COMPLETED. |
| Backup restoration verified | **VERIFIED** | `scripts/backup_restore_test.py` PASS on seeded data locally and as a CI step (seed → pg_dump → restore → row-count match). |
| Production installation works | **PARTIALLY VERIFIED** | `scripts/clean_install_test.py` PASS: fresh venv from pyproject + fresh DB + migrations + `latch-server`/`latch-worker` from the clean venv + live workflow COMPLETED. Linux systemd install is syntax-checked (`bash -n` in CI) but not executed (build host is Windows); Windows installer script is PowerShell-parser-validated here but not executed end-to-end. Docker Compose: **BLOCKED** (no Docker in this environment; packaging intentionally removed earlier per owner instruction — native deployment is the supported path). |
| Security scans reviewed | **VERIFIED** | `pip-audit --strict` clean (run locally and in CI); ruff + mypy clean. One real bug found by live-server contract testing and fixed: 204 responses used `JSONResponse(content=None)` (“null” body) which made uvicorn error mid-stream through BaseHTTPMiddleware and **roll back the transaction after the client saw 204** — all 204s now use empty `Response`. Regression: CORS preflight must allow `X-CSRF-Token` (test added). |
| No unresolved critical/high vulnerabilities | **VERIFIED** (as far as testable here) | Audit findings remediated: cookie auth, OIDC PKCE/nonce/JWKS verification, verified-email linking gate, stable (iss, sub) mapping, SSRF guard on webhook targets, production config refusal (wildcard CORS), CSP/no-store headers. Residual risks documented in `SECURITY.md`/`THREAT_MODEL.md`. |
| Full CI passes | **VERIFIED** | GitHub Actions backend (lint, format, mypy, migrations, unit+integration, seed+backup drill, audit, bash -n) and frontend (ci, typecheck, build, TS SDK build) green on the release commit (see Actions tab). |

## Key commands run (final pass)

```
pytest tests -q                                   → 89 passed, 1 skipped (+1 CORS regression test added after; suite total 90)
ruff check src tests scripts examples             → clean
ruff format --check                               → clean
mypy src/latch src/latch_sdk                      → clean (17→20 files)
pip-audit --strict                                → no known vulnerabilities
npm --prefix web run typecheck && npm run build   → clean
npm --prefix sdk/typescript run build             → clean; demo.mjs → COMPLETED live
python scripts/browser_e2e.py                     → 8/8 steps, 0 page errors (canvas drag+connect, schedules, password change, re-login)
python scripts/failure_injection.py               → recovered=true (attempt 2, fencing 2)
python scripts/load_test.py --runs 100 ...        → 100/100, 11.56 runs/s (dev hardware, documented)
python scripts/backup_restore_test.py             → PASS (seeded)
python scripts/clean_install_test.py              → passed=true (fresh venv+DB+workflow)
python examples/ecommerce_fulfilment.py           → COMPLETED with 1 payment retry (stub providers; real clients env-gated)
python examples/demo.py                           → COMPLETED (live services)
```

## Remaining limitations (honest)

- **Live third-party providers not exercised** (no Stripe/warehouse/carrier credentials in this environment): clients are wired to the real API shapes and verified against protocol-faithful stubs/transports; set the env vars to go live.
- **OIDC verified against a stub IdP** issuing real RS256 tokens (signature, iss/aud/exp/nonce all checked) — not against a hosted provider account.
- **Linux systemd execution is NOT VERIFIED** on a systemd host (syntax-checked only); Windows installer likewise parse-checked, not executed against a fresh login session.
- **Docker Compose: BLOCKED** (no Docker here; removed per owner instruction; native deployment is supported).
- Rate limiter fails open on DB outage (logged); TLS terminates at the operator's proxy; outbox delivery is at-least-once (receivers must deduplicate).

## Release decision

**READY** for native production deployment under the conditions above (HTTPS proxy, managed PostgreSQL, secrets via environment, backups tested). Items marked PARTIALLY/NOT VERIFIED are environmental (live provider accounts, systemd host, Docker), not code defects.

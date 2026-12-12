# Latch — Final Security & Architecture Audit

Date: 2026-12-12 · Baseline commit: `6ee7cf9` · Auditor role: independent principal security/distributed-systems review (pre-remediation snapshot; remediation tracked in `FINAL_RELEASE_REPORT.md`).

## Verified strengths (keep)

- Engine correctness core (`src/latch/engine.py`, `domain.py`): SKIP LOCKED claiming, DB-time leases, fencing tokens on every write, transactional outbox, idempotency unique constraints, reconciler recovery. Covered by integration tests incl. concurrent claiming, lease-expiry/fencing rejection, kill-and-recover subprocess test.
- Tenant isolation: every tenant-owned query scoped by principal `tenant_id`; cross-tenant IDs → 404; adversarial tests exist.
- Credential storage: PBKDF2-600k passwords, SHA-256 hashed sessions/API keys, redacted structured logs.
- Migrations: 4 revisions, up/down/up verified; new changes must add revisions, never edit applied ones.
- CI: backend (lint/type/migrations/tests/audit/backup drill) + frontend + TS SDK build — green at baseline.

## Confirmed defects (prioritized)

### CRITICAL — browser session token in localStorage + OIDC URL token
- `web/src/api.ts`: `getToken()/setToken()` persist the bearer session token in `localStorage` (`latch_token`); any XSS reads it. `web/src/auth.tsx`, `web/src/pages/Login.tsx` depend on it.
- `web/src/App.tsx` `AuthCallbackPage` + `src/latch/api.py` OIDC callback: session token transported in redirect **query string** (browser history, logs, Referer).
- No CSRF protection exists because auth is header-based.

### HIGH — OIDC flow incomplete
`src/latch/api.py` §OIDC (pre-fix): no PKCE, no `nonce`, no ID-token signature/issuer/audience/expiry validation (userinfo trusted blindly), account association by unverified email (account-takeover risk if the IdP asserts unverified emails), no stable `(issuer, sub)` mapping, discovery cached forever without rotation handling, no production HTTPS-issuer requirement.

### HIGH — production config guardrails missing
No startup refusal of unsafe production defaults (wildcard CORS origins, missing secrets only warned per-feature).

### MEDIUM — webhook/notification SSRF surface
Tenant admins can configure arbitrary webhook/Slack targets (`src/latch/api.py` notifications, global webhook env). A tenant admin could aim deliveries at link-local/cloud-metadata addresses. Needs private-IP blocking by default.

### MEDIUM — missing adversarial/contract coverage
No tests for: worker impersonation (forged worker_id completion), cross-tenant retry/schedule patch (partially covered), transaction rollback of claims, effect-once-after-crash handler pattern, SDK retry behavior, DB-backed rate-limit under real HTTP, cookie/CSRF behavior (feature did not exist).

### MEDIUM — oversized modules
`src/latch/api.py` (~1600 lines, all routers inline in one factory), `web/src/pages/Definitions.tsx` (~740 lines). Extraction candidates: serializers/schemas, OIDC service, canvas component.

### LOW — documentation inconsistencies
- `SECURITY.md` “known limitations” still described aspects superseded by DB-backed rate limiting (partially fixed previously).
- No `CHANGELOG.md`, no `LICENSE` file (pyproject declares MIT).
- Test counts in docs drift between files.

## Architectural risks (accepted, documented)

- At-least-once delivery: external side effects require handler idempotency (documented honestly in ARCHITECTURE/DECISIONS).
- Outbox webhook delivery holds row locks during HTTP calls (bounded timeout, documented).
- Rate limiter fails open on DB errors (availability over strictness, logged).
- Single PostgreSQL primary is the scaling ceiling (measured; documented).

## Production limitations at baseline

- Browser auth pattern (above) is the release blocker.
- No TLS termination in-repo (reverse proxy required, documented).
- Docker packaging intentionally absent (native only, per owner instruction) — Docker Compose verification is **BLOCKED** in this environment (no Docker available).

## Remediation plan (this release)

1. HttpOnly+Secure+SameSite session cookies; JS-readable CSRF double-submit cookie; Bearer auth retained for SDK/CLI. Remove all frontend token storage and URL-token callback. (§2)
2. OIDC hardening: PKCE S256, nonce, one-time expiring state, strict redirect URI (configured exact match), discovery validation, JWKS RS256 ID-token verification (iss/aud/exp/nonce/azp), `email_verified` gate, stable `(iss, sub)` mapping, viewer-only auto-provisioning. (§2)
3. Authorization adversarial tests: impersonation, cross-tenant retry/schedule/signal, revoked credentials, privilege escalation. (§3)
4. Correctness tests: rollback, effect-once handler pattern, existing kill/recovery suite re-run. (§4)
5. Migration 0005 (OIDC identity columns, PKCE/nonce state, signal fields already present); AB upgrade from previous release verified on scratch DBs. (§5)
6. Extract `serializers.py`/`schemas.py`/`oidc.py` from `api.py`; extract `WorkflowCanvas` from Definitions page. No public API changes. (§6)
7. SSRF guard for webhook/Slack targets, security headers incl. CSP on API, production config refusal (wildcard CORS), no-store on auth responses. (§7)
8. SDK retry (Python + TS) + live contract tests (Python SDK against a real uvicorn subprocess). (§8)
9. Metrics: queue-age fields; alerts already shipped, extended docs. (§9)
10. Clean-install verification script (fresh venv + fresh DB + live workflow); backup restore re-verified. (§10)
11. Docs: CHANGELOG, LICENSE, count fixes; FINAL_RELEASE_REPORT with per-gate VERIFIED/PARTIALLY/NOT/BLOCKED. (§12–14)

## Baseline evidence

- `pytest`: 75 passed, 1 skipped (pre-audit run, this machine, PostgreSQL 16.2)
- Browser E2E: 8/8 steps · Failure injection: recovered · Backup restore: PASS
- GitHub CI at `6ee7cf9`: success (backend + frontend)

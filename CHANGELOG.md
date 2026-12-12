# Changelog

All notable changes to Latch are documented here. SemVer-ish versioning:
minor releases add features with backward-compatible APIs; the browser auth
transport change in 1.4.0 is the one deliberate contract change (see below).

## [1.4.0] — Identity & network hardening

### Security (breaking for browser clients only)
- Browser authentication is now **cookie-only**: login/bootstrap/MFA-verify
  set an HttpOnly `latch_session` cookie and return **no bearer token** in
  JSON. JWT-style token storage in `localStorage` is gone from the frontend.
- Machine clients (SDK/CLI) use the new explicit contract:
  `POST /api/v1/auth/token` returns a bearer `access_token` for API calls.
  Python and TypeScript SDK `login()` methods now use it.
- CSRF: cookie-authenticated mutations require the `X-CSRF-Token`
  double-submit header; Bearer-authenticated requests are exempt.
- Production startup **fails closed** on unsafe config (insecure cookie
  settings, wildcard CORS, non-HTTPS OIDC issuer).
- OIDC: PKCE S256, nonce, one-time state, JWKS RS256 ID-token verification
  (iss/aud/exp/nonce/azp), stable `(issuer, subject)` identity mapping,
  verified-email linking removed (no email-based account attachment).
- Outbound webhooks/notifications go through a pinned-IP connector
  (`latch/httpsec.py`): single resolution, validated IPs, TLS SNI/hostname
  verification preserved, no redirect following, bounded responses,
  metadata/link-local always blocked. Envelopes carry a stable event `id`
  + `timestamp` for receiver-side deduplication; signing secrets support
  comma-separated rotation (first secret signs).
- Fixed: 204 responses used `JSONResponse(content=None)` ("null" body),
  which made uvicorn abort mid-stream and silently roll back transactions
  after the client saw success. All 204s now use empty `Response`.

### Added
- TOTP MFA (enroll from Settings; Fernet-encrypted secrets), OIDC SSO,
  platform super-admin tenant management (create/suspend/quotas),
  approvals inbox, notification channels (webhook/Slack/email),
  per-tenant quotas, version compare/rollback, signal timeouts,
  Prometheus `/metrics`, OpenTelemetry OTLP exporters, clean-install
  verification script, systemd/Windows deployment packaging.

### Changed
- `api.py` refactored: serializers/schemas/OIDC/httpsec/TOTP extracted to
  modules; public API and SDK surface preserved except the browser auth
  transport described above.

## [1.3.0] — Enterprise design system release
Slate/Blue token redesign (light `#F8FAFC`/`#2563EB`, designed dark palette),
full-width layout, semantic status tints; canvas workflow editor introduced
in 1.2.0 line. See git history.

## [1.2.0] — Canvas editor & identity features
Visual DAG editor, approvals inbox, TypeScript SDK, OIDC+MFA (initial),
platform tenants, notifications, real provider clients in the example.

## [1.1.0] — Production feature set
Schedules, signals, signed webhook outbox, retention, DB-backed rate
limiting, Prometheus metrics, CI backup drill.

## [1.0.0] — Initial production release
Durable PostgreSQL workflow engine: leases/fencing, retries/dead-letter,
transactional outbox, tenant isolation, FastAPI + workers + React UI,
Python SDK + CLI, Alembic migrations, failure-injection/load/backup drills.

# Latch Security

## Authentication contracts (browser ≠ machine)

Latch deliberately separates browser authentication from machine authentication:

- **Browser (web UI):** password/OIDC login creates a server-side session and
  sets it as an **HttpOnly cookie** (`latch_session`, `SameSite=Lax` by
  default, `Secure` in production, explicit `Path=/` and expiry). Browser
  login/bootstrap/MFA responses contain **no bearer token** — only tenant/user
  data. The frontend stores no tokens in `localStorage`/`sessionStorage` and
  never receives tokens in URLs. Cookie-authenticated mutations require the
  double-submit `X-CSRF-Token` header (the readable `latch_csrf` cookie).
- **Machine clients (SDK/CLI):** `POST /api/v1/auth/token` returns a bearer
  `access_token` for `Authorization` headers, or use API keys. Bearer flows
  are exempt from CSRF (no ambient credentials). The two flows never mix:
  a browser session token obtained via the token endpoint is still a session
  row server-side, but browsers are never handed one.

## Authentication details

- **Passwords:** PBKDF2-HMAC-SHA256, 600k iterations, per-password salt
  (`latch.security`), constant-time verification.
- **Sessions:** opaque tokens, only SHA-256 hashes stored, expiry
  (`LATCH_SESSION_TTL_DAYS`, default 7) and revocation on logout/password
  change. Changing a password revokes the user's other sessions.
- **API keys:** `latch_<prefix>_<secret>`; only the SHA-256 hash is stored.
  Plaintext is returned **once** at creation. Keys support roles, expiry, and
  immediate revocation; revoked/expired keys are rejected everywhere.
- **Bootstrap:** the first tenant/admin (also platform admin) may be created
  only while no tenant exists (`BOOTSTRAP_CLOSED` afterwards).

## MFA and SSO

- **TOTP MFA** is opt-in per user (Settings). Secrets are Fernet-encrypted
  at rest with `LATCH_TOTP_ENCRYPTION_KEY`; enrollment refuses to run
  without a configured key. Password login for MFA users returns a
  short-lived ticket; a session is issued only after a valid code.
  Changing/disabling MFA requires the account password.
- **OIDC SSO** (when configured) uses the authorization-code flow with
  PKCE (S256), `nonce`, and a one-time, expiring state row.
  ID tokens are verified against the issuer's JWKS (RS256: signature,
  issuer, audience, expiry, nonce, authorized party). Identity resolution
  is by **stable `(issuer, subject)` pair only** — email strings are never
  used to attach an external identity to an existing account. New subjects
  are provisioned (when `OIDC_AUTO_PROVISION=true`) as least-privilege
  **viewer** users. In production the issuer must be HTTPS; startup refuses
  an insecure issuer.
- **Platform admins** (`is_platform_admin`, granted to the first bootstrap
  admin) administer all tenants (create/suspend/quotas). Suspended tenants
  are rejected at authentication for both sessions and API keys.

## Authorization

Roles per tenant: `admin` (users + API keys + operations), `operator`
(definitions, runs, cancel/retry, signals), `viewer` (read-only). Enforced
server-side on every endpoint; the web UI hiding controls is cosmetic only
(403 `FORBIDDEN`). CSRF is enforced server-side for cookie mutations.

## Tenant isolation

Every tenant-owned query filters by the principal's `tenant_id`. Foreign IDs
return 404 (no existence leak). Adversarial cross-tenant tests cover runs,
definitions, events, cancel/retry, schedules, signals, quotas, notifications,
and platform endpoints (`tests/integration/`).

## Input & data protection

- Pydantic validation on all request bodies; definition graphs are validated
  for cycles, unknown/duplicate dependencies, bounds, and payload size caps.
- SQLAlchemy parameterized queries everywhere (no string SQL with user data).
- Activity inputs/outputs are size-capped (`LATCH_MAX_PAYLOAD_BYTES`).
- Logs and stored event payloads redact keys named
  password/secret/token/api_key/authorization/access_token. Auth responses
  are `Cache-Control: no-store`.
- Security headers: `nosniff`, frame deny, referrer policy,
  `Content-Security-Policy: default-src 'none'` on API responses. CORS is an
  explicit allowlist (`LATCH_CORS_ORIGINS`); wildcard origins are refused at
  startup in production.
- Per-IP rate limiting (`LATCH_RATE_LIMIT_PER_MINUTE`) backed by PostgreSQL
  fixed-window counters (`LATCH_RATE_LIMIT_BACKEND=database`, the default),
  shared correctly across API replicas; `memory` remains available for
  single-process deployments. The limiter fails open (logged) if its table
  is unreachable.
- **Outbound SSRF guard:** webhook/Slack targets are validated at connection
  time by a pinned-IP connector (`latch/httpsec.py`): one resolution,
  every resolved IP checked, connection made to the validated IP with TLS
  SNI + hostname verification intact, redirects never followed, response
  bodies bounded. Link-local/reserved/metadata ranges are always blocked;
  private/loopback require `LATCH_WEBHOOK_ALLOW_PRIVATE=true` (development).
  Webhook payloads are HMAC-SHA256 signed when a secret is configured
  (comma-separated lists support rotation: the first secret signs).

## Production startup refusal

With `LATCH_ENVIRONMENT=production` the API refuses to start when: cookie
`Secure` is off, cookie `SameSite` is not `lax`/`strict`, CORS contains a
wildcard, or a configured OIDC issuer is not HTTPS. Missing MFA/webhook
secrets log loud warnings. Local development (`development`) keeps the
relaxed defaults (plain-HTTP cookies) without weakening production.

## Secrets management

Never commit `.env`. Use `.env.example` as the template; inject real secrets
via your platform's secret manager. The database password lives only inside
`DATABASE_URL`.

## Known limitations

- TLS must be terminated at your reverse proxy in production; Latch serves
  plain HTTP itself and never trusts `X-Forwarded-*` headers.
- Rate limiting **fails closed for authentication-sensitive operations**
  (login, token issuance, MFA, password reset/change, bootstrap): if the
  limiter store is unavailable they return 503 instead of proceeding
  uncounted; other routes fail open (logged + counted). Keep PostgreSQL
  highly available and also enforce limits at the edge.
- Bearer tokens (API keys / token-endpoint sessions) must be protected in
  transit (TLS) and at rest by clients; XSS in a *different* origin cannot
  read the HttpOnly cookie, but remains a reason to keep the UI patched.
- Workflow inputs may contain sensitive business data: restrict DB access,
  back up securely, and apply retention policies (see OPERATIONS.md).

## Reporting

Report vulnerabilities privately to the maintainers; do not open public
issues with exploit details for unpatched flaws.

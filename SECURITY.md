# Latch Security

## Authentication

- **Passwords:** PBKDF2-HMAC-SHA256, 600k iterations, per-password salt
  (`latch.security`). Verified with constant-time comparison.
- **Sessions:** opaque bearer tokens (`latch_sess_…`), only SHA-256 hashes
  stored, with expiry (default 7 days) and revocation on logout.
- **API keys:** `latch_<prefix>_<secret>`; only the SHA-256 hash is stored.
  Plaintext is returned **once** at creation. Keys support roles, expiry, and
  immediate revocation.
- **Bootstrap:** the first tenant/admin may be created only while no tenant
  exists (`BOOTSTRAP_CLOSED` afterwards). Provision the first admin, then
  consider issuing scoped API keys for automation.

## Authorization

Roles per tenant: `admin` (users + API keys + operations), `operator`
(definitions, runs, cancel/retry), `viewer` (read-only). Enforced server-side
on every endpoint; the web UI hides actions it expects to fail, but the API
is authoritative (403 `FORBIDDEN`).

## Tenant isolation

Every tenant-owned query filters by the principal's `tenant_id`. Foreign IDs
return 404 (no existence leak). Adversarial cross-tenant tests cover runs,
definitions, events, cancel, and listings (`tests/integration/test_api.py`).

## Input & data protection

- Pydantic validation on all request bodies; definition graphs are validated
  for cycles, unknown/duplicate dependencies, bounds, and payload size caps.
- SQLAlchemy parameterized queries everywhere (no string SQL with user data).
- Activity inputs/outputs are size-capped (`LATCH_MAX_PAYLOAD_BYTES`).
- Logs and stored event payloads redact keys named
  password/secret/token/api_key/authorization/access_token.
- Security headers: `nosniff`, frame deny, referrer policy. CORS is an
  explicit allowlist (`LATCH_CORS_ORIGINS`).
- Per-IP rate limiting (`LATCH_RATE_LIMIT_PER_MINUTE`) backed by PostgreSQL
  fixed-window counters (`LATCH_RATE_LIMIT_BACKEND=database`, the default),
  so limits are shared correctly across API replicas. `memory` remains
  available for single-process deployments. Webhook payloads are
  HMAC-SHA256 signed when `LATCH_WEBHOOK_SECRET` is set.

## Secrets management

Never commit `.env`. Use `.env.example` as the template; inject real secrets
via your platform's secret manager. Database passwords are supplied via
`DATABASE_URL` / `LATCH_DB_PASSWORD` (Compose).

## Known limitations

- TLS must be terminated at your reverse proxy in production; Latch serves
  plain HTTP itself.
- Rate limiting fails open if the limiter table is unreachable (logged);
  keep PostgreSQL highly available and also enforce limits at the edge.
- Session/API-key tokens in `Authorization` headers must be protected in
  transit (TLS) and at rest by clients; the web UI stores the session token
  in `localStorage`.
- Workflow inputs may contain sensitive business data: restrict DB access,
  back up securely, and apply retention policies (see OPERATIONS.md).

## Reporting

Report vulnerabilities privately to the maintainers; do not open public
issues with exploit details for unpatched flaws.

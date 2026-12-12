# Latch Threat Model

## Assets

Tenant workflow definitions and run payloads; credentials (passwords, session
tokens, API keys); execution integrity (no lost/duplicated/corrupted state);
availability of API, workers, and PostgreSQL.

## Actors

External unauthenticated attacker; authenticated low-privilege tenant user
(viewer/operator); malicious or buggy tenant workload (activity payloads);
compromised worker host; malicious insider with DB read access.

## Trust boundaries

1. Internet → reverse proxy/TLS → API (all input untrusted).
2. API → PostgreSQL (SQLAlchemy parameterized; DB credentials secret).
3. Worker → PostgreSQL (workers are trusted code; handlers are deployed by
   the operating team — definitions can never inject code).
4. Browser → API (HttpOnly session cookie + CSRF double-submit header;
   bearer tokens exist only for machine clients and are never stored in
   browser storage or returned to browser login responses).

## Threats and mitigations

| Threat | Mitigation |
|---|---|
| Credential stuffing / password guessing | PBKDF2 600k, generic 401s, DB-backed rate limiting, TLS at proxy |
| Session hijack persistence after password change | Change-password revokes all other sessions of the user |
| Schedule abuse (runaway cron spawning runs) | Cron expressions strictly validated; schedules are tenant-scoped, operator-only to create; firing is idempotent per slot and bounded by definition timeouts/attempt caps |
| Unauthorized signal injection | Signal endpoint requires operator role + tenant ownership of the run; only parked `WAITING_SIGNAL` activities can receive signals |
| Webhook forgery / SSRF / DNS rebinding | Global webhook URL is deployment env; tenant notification targets are admin-only. All outbound deliveries use a pinned-IP connector: one resolution, every IP validated (metadata/link-local always blocked; private only with explicit opt-in), TLS SNI + hostname verification preserved, no redirect following, bounded responses. Deliveries are HMAC-SHA256 signed when a secret is set (rotation: first secret signs); envelopes carry a stable event `id` + `timestamp` so receivers can deduplicate (at-least-once) |
| CSRF on cookie-authenticated mutations | Double-submit `X-CSRF-Token` bound to the session (403 without it), `SameSite=Lax` by default, Bearer/machine flows exempt by design (no ambient credentials) |
| OIDC account takeover via email matching | Identity resolution by `(issuer, subject)` only — email strings never link accounts; ID tokens verified against JWKS (iss/aud/exp/nonce/azp), PKCE S256 + one-time state |
| Destructive retention purge | Admin-only, tenant-scoped, terminal runs only, explicit day bound (1..3650); worker-side purge only when `LATCH_RETENTION_DAYS` is deliberately set |
| Token theft (plaintext at rest) | Only hashes stored; API keys shown once; revocation |
| Cross-tenant access (IDOR) | Tenant-scoped queries everywhere; 404 for foreign IDs; adversarial tests |
| Privilege escalation (viewer→operator) | Server-side role checks on all mutations; tests |
| SQL injection | Parameterized ORM queries; no raw user SQL |
| Malicious workflow definitions (cycles, huge payloads) | Structural validation, size caps, bounded activities/timeouts/attempts |
| Resource exhaustion (flood runs/claims) | Rate limiting, payload caps, bounded worker concurrency, per-tenant concurrency cap, connection pool bounds |
| Stale/compromised worker overwriting state | Leases + monotonically increasing fencing tokens checked on every write; DB-time lease checks |
| Duplicate submissions causing double effects | Idempotency keys with DB uniqueness; at-least-once documented — handlers must be idempotent for external effects |
| Secrets in logs | Structured-log redaction of sensitive keys; event payload redaction |
| Dependency compromise | Pinned dependencies, lockfile for web, pip-audit & CI scanning steps |
| DB unavailable / split-brain workers | PostgreSQL is the single source of truth; SKIP LOCKED claiming; reconciler recovery |

## Residual risks

- A compromised **worker host** can execute registered handlers with their
  ambient credentials; isolate workers and scope handler credentials minimally.
- **DB administrators** can read all payloads; treat DB access as production
  admin access, encrypt backups, and audit it.
- Rate limiting is database-backed by default (shared across replicas) and
  fails open if the limiter table is unreachable; still enforce limits at
  the edge for defense in depth.
- No exactly-once guarantee for external side effects is possible in general;
  idempotency on the handler side is the control.

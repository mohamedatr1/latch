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
4. Browser → API (Bearer token; XSS in the UI family would expose the token
   in localStorage — mitigate by keeping the UI dependency-light and patched).

## Threats and mitigations

| Threat | Mitigation |
|---|---|
| Credential stuffing / password guessing | PBKDF2 600k, generic 401s, rate limiting, TLS at proxy |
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
- Single-process rate limiting can be bypassed across replicas; enforce at
  the edge.
- No exactly-once guarantee for external side effects is possible in general;
  idempotency on the handler side is the control.

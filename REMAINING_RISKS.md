# Latch — Remaining Risks & Known Limitations

Explicit residual risks after the v1.5.0 hardening pass. Anything here is a
known, documented tradeoff — not a surprise defect.

## Security

- **Live provider verification is environment-bound.** Stripe/warehouse/
  carrier clients and the OIDC flow are verified against protocol-faithful
  local stubs (signed JWTs, JWKS rotation, MockTransport). They have not
  been exercised against hosted provider accounts — that requires your
  credentials and is an operational step, not a code gap.
- **Rate limiter fails open for non-auth-sensitive routes** when its
  PostgreSQL store is unreachable (auth routes fail closed with 503).
  Counter increments are still bounded and failures are counted/logged;
  keep PostgreSQL highly available and enforce limits at the edge too.
- **Outbound webhook SSRF** is enforced at connection time via pinned-IP
  delivery, but defense in depth still recommends an egress proxy/firewall
  in production. In production, prefer allowing only ports 80/443
  (default policy); private targets need explicit opt-in.
- **Password-reset tokens travel in email links.** They are single-use,
  expire in 30 minutes, stored hashed, and scrubbed from the browser URL
  immediately on the reset page — but email transport security is only as
  strong as your SMTP/TLS configuration.
- **Browser XSS** in a third-party script would no longer reach a token
  (HttpOnly cookie), but could still perform actions with the session.
  Keep the UI dependency-light and patched.

## Distributed execution

- **At-least-once delivery is inherent.** Handlers with external side
  effects must be idempotent (provider idempotency keys or
  check-before-effect). Latch guarantees exactly-once *state recording* in
  PostgreSQL, never exactly-once external effects.
- **Database interruption** is handled by transactional state + reconciler
  recovery; a full PostgreSQL crash/restart drill was observed live during
  development (cluster crashed and recovered with data intact) but is not
  an automated suite test, because the suite shares the dev cluster.
- **Single PostgreSQL primary** is the scaling ceiling; measured load
  numbers in `PROJECT_PLAN.md` are from dev hardware.
- **Outbox webhook delivery** holds row locks during HTTP calls (bounded
  by timeouts/deadline); receivers must tolerate redelivery and may
  enforce a timestamp freshness window.

## Operations

- **systemd/Windows installers** are syntax-verified (`bash -n` in CI,
  PowerShell parser locally) but not executed on those platforms here.
- **Docker deployment is BLOCKED** in this environment (no Docker) and was
  intentionally removed from the product surface earlier — native
  installation is the supported path.
- **TLS** terminates at your reverse proxy; the app itself never trusts
  `X-Forwarded-*` headers and does not terminate TLS.
- **Metrics endpoint** requires a metrics token or an authenticated
  principal; configure your scraper accordingly (`ops/prometheus/`).

## Product gaps (by design, not defects)

- Workers are Python-only (handlers must be Python async functions or call
  out to sidecar services over HTTP/gRPC).
- No multi-region/active-active story: one PostgreSQL primary, workers and
  API replicas scale horizontally within it.
- Retention purge is delete-by-age only (no archival/tiering).

## Deployment verification round (2026-12-13)

Detail in `FINAL_DEPLOYMENT_REPORT.md`. Additions/changes this round:

- **Windows installer execution remains unverified.** The script parses
  cleanly (0 PowerShell parser errors); execution was attempted from this
  non-elevated shell and `schtasks /Create` returned "Access is denied"
  (ONLOGON variant too). Run it elevated on a Windows host to close this.
- **Executed locally this round (not production environments):** TLS was
  terminated with a local CA and the full HTTPS login flow verified;
  password reset ran over real SMTP against a local capture server; OIDC
  ran against a real self-hosted HTTP provider (PKCE/JWKS/auto-provision);
  a fresh SCRAM password-auth PostgreSQL cluster migrated/seeded/booted
  cleanly; systemd `ExecStart`+`EnvironmentFile` commands were executed
  directly. Public PKI, cloud-managed PG, hosted IdP/mailbox, systemd
  supervision, and live provider verification remain operator steps.
- **Demo seed script is destructive to one slug.** `seed_portfolio_demo.py`
  deletes tenant slug `demo` (cascade) before reseeding. That is the
  intended reset for the synthetic portfolio tenant — never point it at a
  database where slug `demo` holds real data.
- **`verify_demo_ui.py` is a manual tour aid, not a CI gate.** Browser
  automation on a heavily loaded host needs full Chromium + patient
  timeouts; treat a timeout there as environment sensitivity first and
  reproduce interactively before suspecting the product.
- **Workers page lists historical registrations.** Rows are never pruned
  automatically, so dev/test registrations accumulate; filter by last
  heartbeat recency when judging liveness.
- Everything else above stands: live IdP/SMTP/provider/TLS/managed-PG/Docker
  verification still requires an operator environment.

# ADR 0003: Fencing tokens + DB-time leases protect against stale workers

Status: Accepted

## Context

With lease-based claiming, a paused worker (GC pause, partition, slow
handler) may resume after its lease expired and another worker claimed the
same activity. Without protection it could overwrite newer state.

## Decision

Every claim increments a per-activity `fencing_token`. Heartbeats,
completions, and failures must present (worker_id, fencing_token) matching
the current row **and** an unexpired lease, evaluated against PostgreSQL
`now()`. Manual retry also bumps the token.

## Consequences

Stale writes are rejected (`lease_lost`) even if the stale worker's clocks
are wrong. The cost is one integer column and guarded updates; verified by
`test_lease_expiry_and_fencing_reject_stale_worker`.

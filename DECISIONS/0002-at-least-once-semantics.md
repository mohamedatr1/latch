# ADR 0002: At-least-once delivery; exactly-once state recording

Status: Accepted

## Context

A worker can die after performing an external side effect but before
recording completion. No engine can guarantee exactly-once external effects
without cooperation from the external system.

## Decision

Document and implement **at-least-once** task delivery. Latch guarantees
that in-database state transitions are recorded exactly once per successful
fencing-checked write. Handlers with external effects must be idempotent
(the SDK/docs state this plainly; idempotency keys on run creation prevent
duplicate *submissions*, not duplicate handler executions after crashes).

## Consequences

Honest semantics developers can build on; failure-injection tests model the
kill-after-effect window explicitly via leases/fencing.

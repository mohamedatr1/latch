# ADR 0001: PostgreSQL is the only stateful dependency

Status: Accepted

## Context

Latch needs a durable queue, leases, run state, events, and transactional
outbox. Adding Redis/Kafka would add operational burden and a second source
of truth.

## Decision

Store everything in PostgreSQL. Claim work with
`SELECT … FOR UPDATE SKIP LOCKED`; use database time for leases/deadlines;
write events and outbox rows in the same transactions as state changes.

## Consequences

One backup/restore story, strong transactional guarantees, simple local dev.
PostgreSQL becomes the scaling bottleneck to monitor; if queue throughput
outgrows a single primary, revisit with measurements (see ARCHITECTURE.md).

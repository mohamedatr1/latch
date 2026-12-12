import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { EmptyState, ErrorState, fmtDate, JsonView, Pager, Spinner, StatusBadge, usePolling } from "../components";
import type { Activity, OutboxRow, Paged, QueueHealth, Worker } from "../types";

export function WorkersPage() {
  const [data, setData] = useState<Paged<Worker> | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [offset, setOffset] = useState(0);
  const limit = 20;

  const load = useCallback(() => {
    api.listWorkers(limit, offset).then((p) => { setData(p); setError(null); }).catch(setError);
  }, [limit, offset]);
  usePolling(load, 5000);

  return (
    <div>
      <h1>Workers</h1>
      <p className="subtitle">Registered worker processes. “Stale” means no heartbeat within the configured window.</p>
      {error && !data ? <ErrorState error={error} onRetry={load} /> : !data ? <Spinner label="Loading workers…" /> : data.items.length === 0 ? (
        <EmptyState message="No workers have registered yet. Start one with `latch-worker` or `python examples/sample_worker.py`." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead><tr><th>Worker</th><th>Tenant</th><th>Host</th><th>Status</th><th>Concurrency</th><th>Last heartbeat</th><th>Handlers</th></tr></thead>
              <tbody>
                {data.items.map((w) => (
                  <tr key={w.worker_id}>
                    <td className="mono">{w.worker_id}<div className="muted small">pid {w.pid}</div></td>
                    <td>{w.tenant_id ? <span className="mono small">{w.tenant_id.slice(0, 8)}…</span> : <span className="muted">global</span>}</td>
                    <td>{w.host}</td>
                    <td><StatusBadge status={w.status} /></td>
                    <td>{w.concurrency}</td>
                    <td>{fmtDate(w.last_heartbeat_at)}</td>
                    <td className="small muted">{Array.isArray(w.metadata.handlers) ? (w.metadata.handlers as string[]).join(", ") : "—"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={data.total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}

export function QueuePage() {
  const [queue, setQueue] = useState<QueueHealth | null>(null);
  const [outbox, setOutbox] = useState<Paged<OutboxRow> | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [outboxStatus, setOutboxStatus] = useState("");
  const [offset, setOffset] = useState(0);
  const limit = 20;

  const load = useCallback(() => {
    Promise.all([api.queueHealth(), api.outbox(outboxStatus || null, limit, offset)])
      .then(([q, o]) => { setQueue(q); setOutbox(o); setError(null); })
      .catch(setError);
  }, [limit, offset, outboxStatus]);
  usePolling(load, 5000);

  if (error && !queue) return <ErrorState error={error} onRetry={load} />;
  if (!queue) return <Spinner label="Loading queue health…" />;

  return (
    <div>
      <h1>Queues &amp; retries</h1>
      <p className="subtitle">PostgreSQL-backed durable queue. Activities in RETRYING are scheduled with exponential backoff and jitter.</p>

      <div className="grid-cards">
        {Object.entries(queue.counts).map(([status, n]) => (
          <div className="card" key={status}>
            <div className="stat-value">{n}</div>
            <div className="stat-label"><StatusBadge status={status} /></div>
          </div>
        ))}
        {Object.keys(queue.counts).length === 0 && (
          <div className="card"><div className="stat-value">0</div><div className="stat-label">Activities</div></div>
        )}
      </div>

      <div className="panel" style={{ marginTop: 16 }}>
        <dl className="kv-grid">
          <div><dt>Oldest ready activity</dt><dd>{fmtDate(queue.oldest_ready_at)}</dd></div>
          <div><dt>Retry scheduled</dt><dd>{queue.retrying}</dd></div>
          <div><dt>Running</dt><dd>{queue.running}</dd></div>
          <div><dt>Dead letter</dt><dd>{queue.dead_letter}</dd></div>
        </dl>
      </div>

      <h2 className="section-title">Per-tenant breakdown (yours)</h2>
      <div className="panel table-wrap" style={{ padding: 0 }}>
        <table className="table">
          <thead><tr><th>Tenant</th><th>Ready</th><th>Running</th><th>Dead letter</th></tr></thead>
          <tbody>
            {queue.tenants.map((t) => (
              <tr key={t.tenant_id}>
                <td className="mono">{t.tenant_id.slice(0, 8)}…</td>
                <td>{t.ready}</td><td>{t.running}</td><td>{t.dead_letter}</td>
              </tr>
            ))}
            {queue.tenants.length === 0 && <tr><td colSpan={4} className="muted">No activity yet.</td></tr>}
          </tbody>
        </table>
      </div>

      <h2 className="section-title">Transactional outbox</h2>
      <p className="muted small">Events are written in the same transaction as the state change they describe, then published by workers.</p>
      <div className="filters">
        <label className="field">
          <span>Status</span>
          <select value={outboxStatus} onChange={(e) => { setOutboxStatus(e.target.value); setOffset(0); }} aria-label="Filter outbox by status">
            <option value="">All</option>
            <option value="PENDING">PENDING</option>
            <option value="PUBLISHED">PUBLISHED</option>
          </select>
        </label>
      </div>
      {!outbox || outbox.items.length === 0 ? (
        <EmptyState message="No outbox events match." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead><tr><th>Event</th><th>Aggregate</th><th>Status</th><th>Attempts</th><th>Created</th><th>Payload</th></tr></thead>
              <tbody>
                {outbox.items.map((o) => (
                  <tr key={o.id}>
                    <td className="mono">{o.event_type}</td>
                    <td className="small">{o.aggregate_type}<div className="mono muted">{o.aggregate_id.slice(0, 12)}…</div></td>
                    <td><StatusBadge status={o.status} /></td>
                    <td>{o.attempts}</td>
                    <td>{fmtDate(o.created_at)}</td>
                    <td><details className="json-details"><summary>Payload</summary><JsonView value={o.payload} /></details></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={outbox.total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}

export function DeadLetterPage() {
  const [data, setData] = useState<Paged<Activity> | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [offset, setOffset] = useState(0);
  const limit = 20;

  const load = useCallback(() => {
    api.deadLetter(limit, offset).then((p) => { setData(p); setError(null); }).catch(setError);
  }, [limit, offset]);
  usePolling(load, 8000);

  return (
    <div>
      <h1>Dead letter</h1>
      <p className="subtitle">Activities that exhausted their attempts. Retry the parent run from its detail page once the underlying problem is fixed.</p>
      {error && !data ? <ErrorState error={error} onRetry={load} /> : !data ? <Spinner label="Loading dead-letter activities…" /> : data.items.length === 0 ? (
        <EmptyState message="Nothing in the dead-letter queue. Failed runs will appear here after exhausting retries." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead><tr><th>Activity</th><th>Type</th><th>Workflow</th><th>Attempts</th><th>Last worker</th><th>Error</th><th>Updated</th></tr></thead>
              <tbody>
                {data.items.map((a) => (
                  <tr key={a.id}>
                    <td>
                      <strong>{a.activity_id}</strong>
                      {a.run_id && <div><Link to={`/runs/${a.run_id}`} className="mono small">run {a.run_id.slice(0, 8)}…</Link></div>}
                    </td>
                    <td className="mono">{a.type}</td>
                    <td>{a.workflow_id ?? "—"}</td>
                    <td>{a.attempt}/{a.max_attempts}</td>
                    <td className="mono small">{a.worker_id ?? "—"}</td>
                    <td><span className="mono small">{a.error_code ?? ""}</span> {a.error ?? "—"}</td>
                    <td>{fmtDate(a.updated_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={data.total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}

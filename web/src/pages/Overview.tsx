import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { ErrorState, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import type { QueueHealth, Run, Usage } from "../types";

export default function OverviewPage() {
  const [usage, setUsage] = useState<Usage | null>(null);
  const [queue, setQueue] = useState<QueueHealth | null>(null);
  const [runs, setRuns] = useState<Run[] | null>(null);
  const [error, setError] = useState<unknown>(null);

  const load = useCallback(() => {
    Promise.all([api.usage(), api.queueHealth(), api.listRuns(null, null, 10, 0)])
      .then(([u, q, r]) => {
        setUsage(u);
        setQueue(q);
        setRuns(r.items);
        setError(null);
      })
      .catch(setError);
  }, []);

  usePolling(load, 8000);

  if (error && !usage) return <ErrorState error={error} onRetry={load} />;
  if (!usage || !queue || !runs) return <Spinner label="Loading overview from the API…" />;

  const totalRuns = Object.values(usage.runs_by_status).reduce((a, b) => a + b, 0);

  return (
    <div>
      <h1>Overview</h1>
      <p className="subtitle">
        Tenant <strong>{usage.tenant.name}</strong> ({usage.tenant.slug}) · live data from the Latch API
      </p>
      {error ? <ErrorState error={error} onRetry={load} /> : null}

      <div className="grid-cards" role="list" aria-label="Tenant summary">
        <div className="card" role="listitem">
          <div className="stat-value">{usage.definitions}</div>
          <div className="stat-label">Workflow definitions</div>
        </div>
        <div className="card" role="listitem">
          <div className="stat-value">{totalRuns}</div>
          <div className="stat-label">Workflow runs</div>
        </div>
        <div className="card" role="listitem">
          <div className="stat-value">{queue.ready}</div>
          <div className="stat-label">Activities ready to claim</div>
        </div>
        <div className="card" role="listitem">
          <div className="stat-value">{queue.running}</div>
          <div className="stat-label">Activities running</div>
        </div>
        <div className="card" role="listitem">
          <div className="stat-value">{usage.dead_letter}</div>
          <div className="stat-label">Dead-letter activities</div>
        </div>
        <div className="card" role="listitem">
          <div className="stat-value">{usage.workers_active}</div>
          <div className="stat-label">Workers registered</div>
        </div>
      </div>

      <h2 className="section-title">Runs by status</h2>
      <div className="row">
        {Object.entries(usage.runs_by_status).length === 0 && <span className="muted">No runs yet.</span>}
        {Object.entries(usage.runs_by_status).map(([status, n]) => (
          <span key={status} className="row" style={{ gap: 6 }}>
            <StatusBadge status={status} /> <strong>{n}</strong>
          </span>
        ))}
      </div>

      <h2 className="section-title">Recent runs</h2>
      {runs.length === 0 ? (
        <div className="state-box">
          <span>No runs yet. Define a workflow, then start a run from the definitions page.</span>
          <Link className="btn btn-secondary" to="/definitions">Go to definitions</Link>
        </div>
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead>
              <tr>
                <th>Run</th><th>Workflow</th><th>Status</th><th>Created</th><th>Finished</th>
              </tr>
            </thead>
            <tbody>
              {runs.map((r) => (
                <tr key={r.id}>
                  <td>
                    <Link to={`/runs/${r.id}`} className="mono">{r.id.slice(0, 8)}…</Link>
                  </td>
                  <td>{r.workflow_id} <span className="muted">v{r.version}</span></td>
                  <td><StatusBadge status={r.status} /></td>
                  <td>{fmtDate(r.created_at)}</td>
                  <td>{fmtDate(r.finished_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

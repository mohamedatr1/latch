import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { ErrorState, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import { IconArrowDown, IconArrowUp, IconMonitor, IconPlay, IconUsers } from "../icons";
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
  const completed = usage.runs_by_status.COMPLETED ?? 0;

  return (
    <div>
      <h1>Overview</h1>
      <p className="subtitle">
        Tenant <strong>{usage.tenant.name}</strong> ({usage.tenant.slug}) · {usage.definitions} workflow
        definitions · {usage.api_keys_active} API keys
      </p>
      {error ? <ErrorState error={error} onRetry={load} /> : null}

      {usage.definitions === 0 && (
        <div className="panel">
          <h2>Getting started</h2>
          <ol style={{ margin: "0 0 4px", paddingLeft: 20, lineHeight: 1.9 }}>
            <li>
              <Link to="/definitions">Create your first workflow</Link> — pick a template, it takes a minute.
            </li>
            <li>Start a run from the definitions list and watch it complete.</li>
            <li>Check the <Link to="/workers">Workers</Link> page to confirm a worker is online.</li>
          </ol>
        </div>
      )}

      <div className="grid-cards" role="list" aria-label="Tenant summary">
        <div className="stat-card" role="listitem">
          <span className="stat-icon"><IconUsers size={26} /></span>
          <span>
            <span className="stat-label">Total runs</span>
            <div className="stat-value">{totalRuns.toLocaleString()}</div>
            <span className={`stat-delta ${completed > 0 ? "up" : "flat"}`}>
              {completed > 0 ? <IconArrowUp size={13} /> : null}
              {completed.toLocaleString()} completed
            </span>
          </span>
        </div>
        <div className="stat-card" role="listitem">
          <span className="stat-icon"><IconPlay size={24} /></span>
          <span>
            <span className="stat-label">Activities running</span>
            <div className="stat-value">{queue.running.toLocaleString()}</div>
            <span className="stat-delta flat">{queue.ready.toLocaleString()} ready to claim</span>
          </span>
        </div>
        <div className="stat-card" role="listitem">
          <span className="stat-icon"><IconMonitor size={26} /></span>
          <span>
            <span className="stat-label">Workers</span>
            <div className="stat-value">{usage.workers_active.toLocaleString()}</div>
            {usage.dead_letter > 0 ? (
              <span className="stat-delta down">
                <IconArrowDown size={13} />
                {usage.dead_letter.toLocaleString()} dead-letter
              </span>
            ) : (
              <span className="stat-delta up">
                <IconArrowUp size={13} />
                No dead-letter
              </span>
            )}
          </span>
        </div>
      </div>

      <div className="panel">
        <div className="panel-head">
          <div>
            <h2>Runs by status</h2>
            <div className="panel-sub">All executions</div>
          </div>
        </div>
        <div className="row">
          {Object.entries(usage.runs_by_status).length === 0 && <span className="muted">No runs yet.</span>}
          {Object.entries(usage.runs_by_status).map(([status, n]) => (
            <span key={status} className="row" style={{ gap: 6 }}>
              <StatusBadge status={status} /> <strong>{n}</strong>
            </span>
          ))}
        </div>
      </div>

      <div className="panel" style={{ paddingBottom: 8 }}>
        <div className="panel-head">
          <div>
            <h2>Recent runs</h2>
            <div className="panel-sub">Live executions</div>
          </div>
          <span className="spacer" />
          <Link to="/runs">View all runs</Link>
        </div>
        {runs.length === 0 ? (
          <div className="state-box">
            <span>No runs yet. Define a workflow, then start a run from the definitions page.</span>
            <Link className="btn btn-secondary" to="/definitions">Go to definitions</Link>
          </div>
        ) : (
          <div className="table-wrap">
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
    </div>
  );
}

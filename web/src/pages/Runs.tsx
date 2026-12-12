import { useCallback, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { EmptyState, ErrorState, fmtDate, Pager, Spinner, StatusBadge, usePolling } from "../components";
import type { Run } from "../types";

const STATUSES = ["", "PENDING", "RUNNING", "WAITING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"];
const TERMINAL = new Set(["COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"]);

export default function RunsPage() {
  const { canOperate } = useRole();
  const [items, setItems] = useState<Run[] | null>(null);
  const [total, setTotal] = useState(0);
  const [limit] = useState(20);
  const [offset, setOffset] = useState(0);
  const [searchParams] = useSearchParams();
  const [status, setStatus] = useState("");
  const [workflowId, setWorkflowId] = useState(() => searchParams.get("workflow") ?? "");
  const [error, setError] = useState<unknown>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  const load = useCallback(() => {
    api.listRuns(status || null, workflowId.trim() || null, limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset, status, workflowId]);

  usePolling(load, 5000);

  const act = async (fn: () => Promise<unknown>) => {
    setActionError(null);
    try {
      await fn();
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  return (
    <div>
      <h1>Runs</h1>
      <p className="subtitle">Every workflow execution, live from the database. Refreshed every 5 seconds.</p>
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}
      <form className="filters" onSubmit={(e) => { e.preventDefault(); setOffset(0); load(); }}>
        <label className="field">
          <span>Status</span>
          <select value={status} onChange={(e) => { setStatus(e.target.value); setOffset(0); }} aria-label="Filter by status">
            {STATUSES.map((s) => (
              <option key={s || "all"} value={s}>{s || "All statuses"}</option>
            ))}
          </select>
        </label>
        <label className="field">
          <span>Workflow ID</span>
          <input value={workflowId} onChange={(e) => setWorkflowId(e.target.value)} placeholder="Filter by workflow" />
        </label>
        <button type="submit" className="btn btn-secondary">Apply</button>
      </form>

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading runs…" />
      ) : items.length === 0 ? (
        <EmptyState message="No runs match. Start one from the workflow definitions page." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Run</th><th>Workflow</th><th>Status</th><th>Created</th><th>Finished</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {items.map((r) => (
                  <tr key={r.id}>
                    <td><Link to={`/runs/${r.id}`} className="mono">{r.id.slice(0, 8)}…</Link></td>
                    <td>{r.workflow_id} <span className="muted">v{r.version}</span></td>
                    <td><StatusBadge status={r.status} />{r.cancel_requested && !TERMINAL.has(r.status) ? <span className="muted small"> (cancelling)</span> : null}</td>
                    <td>{fmtDate(r.created_at)}</td>
                    <td>{fmtDate(r.finished_at)}</td>
                    <td>
                      {canOperate && (
                        <span className="row">
                          {!TERMINAL.has(r.status) && (
                            <button type="button" className="btn btn-danger btn-sm" onClick={() => void act(() => api.cancelRun(r.id))}>
                              Cancel
                            </button>
                          )}
                          {(r.status === "FAILED" || r.status === "TIMED_OUT") && (
                            <button type="button" className="btn btn-secondary btn-sm" onClick={() => void act(() => api.retryRun(r.id))}>
                              Retry
                            </button>
                          )}
                        </span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}
    </div>
  );
}

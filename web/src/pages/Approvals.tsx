import { useCallback, useState } from "react";
import { Link } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { EmptyState, ErrorState, fmtDate, Spinner, usePolling } from "../components";
import type { Activity } from "../types";

export default function ApprovalsPage() {
  const { canOperate } = useRole();
  const [items, setItems] = useState<Activity[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [busyId, setBusyId] = useState<string | null>(null);

  const load = useCallback(() => {
    api.pendingSignals(50, 0)
      .then((p) => { setItems(p.items); setError(null); })
      .catch(setError);
  }, []);

  usePolling(load, 5000);

  const deliver = async (activity: Activity, decision: "approved" | "rejected") => {
    setActionError(null);
    setBusyId(activity.id);
    try {
      await api.deliverSignal(activity.id, { decision });
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Delivery failed.");
    } finally {
      setBusyId(null);
    }
  };

  return (
    <div>
      <h1>Approvals</h1>
      <p className="subtitle">Runs paused waiting for a signal. Approve to resume them, or reject to hand the decision to the workflow.</p>
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading waiting runs…" />
      ) : items.length === 0 ? (
        <EmptyState message="Nothing is waiting right now. Runs with a wait_signal step will appear here until someone responds." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead>
              <tr><th>Workflow</th><th>Waiting step</th><th>Signal</th><th>Waiting since</th><th>Deadline</th><th>Run</th><th>Decision</th></tr>
            </thead>
            <tbody>
              {items.map((a) => (
                <tr key={a.id}>
                  <td><strong>{a.workflow_id ?? "—"}</strong></td>
                  <td>{a.activity_id}<div className="muted small">{a.type}</div></td>
                  <td className="mono">{a.signal ?? "—"}</td>
                  <td>{fmtDate(a.updated_at)}</td>
                  <td>{a.signal_deadline_at ? fmtDate(a.signal_deadline_at) : <span className="muted">No deadline</span>}</td>
                  <td>
                    {a.run_id ? (
                      <Link to={`/runs/${a.run_id}`} className="mono">{a.run_id.slice(0, 8)}…</Link>
                    ) : (
                      "—"
                    )}
                  </td>
                  <td>
                    {canOperate ? (
                      <span className="row">
                        <button
                          type="button"
                          className="btn btn-sm"
                          disabled={busyId === a.id}
                          onClick={() => void deliver(a, "approved")}
                        >
                          Approve
                        </button>
                        <button
                          type="button"
                          className="btn btn-danger btn-sm"
                          disabled={busyId === a.id}
                          onClick={() => void deliver(a, "rejected")}
                        >
                          Reject
                        </button>
                      </span>
                    ) : (
                      <span className="muted small">Read-only</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

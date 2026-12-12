import { useCallback, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { ErrorState, Field, fmtDate, JsonView, Spinner, StatusBadge, usePolling } from "../components";
import type { Run, RunEvent } from "../types";

const TERMINAL = new Set(["COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"]);

export default function RunDetailPage() {
  const { id = "" } = useParams();
  const { canOperate } = useRole();
  const [run, setRun] = useState<Run | null>(null);
  const [events, setEvents] = useState<RunEvent[]>([]);
  const [error, setError] = useState<unknown>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [actionMsg, setActionMsg] = useState<string | null>(null);

  const load = useCallback(() => {
    Promise.all([api.getRun(id), api.runEvents(id, 200, 0)])
      .then(([r, e]) => { setRun(r); setEvents(e.items); setError(null); })
      .catch(setError);
  }, [id]);

  const terminal = run ? TERMINAL.has(run.status) : false;
  // Always poll (also performs the initial load); slow down once terminal.
  usePolling(load, terminal ? 30000 : 3000, true);

  if (error && !run) return <ErrorState error={error} onRetry={load} />;
  if (!run) return <Spinner label="Loading run…" />;

  const waitingActivity = (run.activities ?? []).find((a) => a.status === "WAITING_SIGNAL");

  const act = async (label: string, fn: () => Promise<unknown>) => {
    setActionError(null);
    setActionMsg(null);
    try {
      await fn();
      setActionMsg(label);
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  return (
    <div>
      <p className="muted small" style={{ marginTop: 0 }}>
        <Link to="/runs">← All runs</Link>
      </p>
      <h1>
        {run.workflow_id} <span className="muted">v{run.version}</span>
      </h1>
      <p className="subtitle">
        Run <span className="mono">{run.id}</span> · <StatusBadge status={run.status} />
        {run.cancel_requested && !terminal ? <span className="muted"> (cancellation requested — workers abort cooperatively)</span> : null}
      </p>
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}
      {actionMsg && <div className="banner" role="status">{actionMsg}</div>}

      <div className="row" style={{ marginBottom: 18 }}>
        {canOperate && !terminal && (
          <button type="button" className="btn btn-danger" onClick={() => void act("Cancellation requested.", () => api.cancelRun(run.id))}>
            Cancel run
          </button>
        )}
        {canOperate && (run.status === "FAILED" || run.status === "TIMED_OUT") && (
          <button type="button" className="btn" onClick={() => void act("Run queued for retry.", () => api.retryRun(run.id))}>
            Retry failed activities
          </button>
        )}
        <button type="button" className="btn btn-secondary" onClick={load}>Refresh</button>
        {!terminal && <span className="muted small">Auto-refreshing every 3s while active.</span>}
      </div>

      {canOperate && waitingActivity && (
        <SignalForm
          runId={run.id}
          activityId={waitingActivity.activity_id}
          defaultSignal={typeof waitingActivity.input.signal === "string" ? waitingActivity.input.signal : ""}
          onSent={() => void act("Signal delivered — the waiting activity will resume.", () => Promise.resolve())}
          onError={(msg) => setActionError(msg)}
        />
      )}

      <div className="panel">
        <dl className="kv-grid">
          <div><dt>Status</dt><dd><StatusBadge status={run.status} /></dd></div>
          <div><dt>Definition</dt><dd className="mono">{run.definition_id.slice(0, 8)}…</dd></div>
          <div><dt>Created</dt><dd>{fmtDate(run.created_at)}</dd></div>
          <div><dt>Started</dt><dd>{fmtDate(run.started_at)}</dd></div>
          <div><dt>Finished</dt><dd>{fmtDate(run.finished_at)}</dd></div>
          <div><dt>Deadline</dt><dd>{fmtDate(run.deadline_at)}</dd></div>
          <div><dt>Idempotency key</dt><dd className="mono">{run.idempotency_key ?? "—"}</dd></div>
          <div><dt>Error</dt><dd>{run.error ?? "—"}</dd></div>
        </dl>
      </div>

      <div className="panel">
        <h2>Input</h2>
        <JsonView value={run.input} />
        <h2 style={{ marginTop: 18 }}>Output</h2>
        {run.output ? <JsonView value={run.output} /> : <span className="muted">No output yet.</span>}
      </div>

      <h2 className="section-title">Activities</h2>
      <div className="panel table-wrap" style={{ padding: 0 }}>
        <table className="table">
          <thead>
            <tr>
              <th>Activity</th><th>Type</th><th>Status</th><th>Attempt</th><th>Worker</th><th>Fencing</th><th>Next attempt</th><th>Details</th>
            </tr>
          </thead>
          <tbody>
            {(run.activities ?? []).map((a) => (
              <tr key={a.id}>
                <td>
                  <strong>{a.activity_id}</strong>
                  {a.depends_on.length > 0 && <div className="muted small">after {a.depends_on.join(", ")}</div>}
                </td>
                <td className="mono">{a.type}</td>
                <td><StatusBadge status={a.status} /></td>
                <td>{a.attempt}/{a.max_attempts}</td>
                <td className="mono small">{a.worker_id ?? "—"}</td>
                <td>{a.fencing_token}</td>
                <td>{fmtDate(a.next_attempt_at)}</td>
                <td>
                  <details className="json-details">
                    <summary>Input / output / error</summary>
                    {a.error && <p className="form-error" role="note">{a.error_code ? `${a.error_code}: ` : ""}{a.error}</p>}
                    <div className="small muted">Input</div>
                    <JsonView value={a.input} />
                    <div className="small muted" style={{ marginTop: 8 }}>Output</div>
                    <JsonView value={a.output} />
                  </details>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <h2 className="section-title">Execution timeline</h2>
      <div className="panel">
        {events.length === 0 ? (
          <span className="muted">No events recorded yet.</span>
        ) : (
          <ol className="timeline">
            {events.map((e) => (
              <li key={e.id}>
                <span className="dot" aria-hidden="true" />
                <div>
                  <strong>{e.type}</strong>{" "}
                  {e.from_status || e.to_status ? (
                    <span className="muted">
                      {e.from_status ?? "∅"} → {e.to_status ?? "∅"}
                    </span>
                  ) : null}
                  {e.activity_id && <span className="muted"> · activity {e.activity_id}</span>}
                  <div className="muted small">
                    {e.actor}
                    {e.worker_id ? ` · ${e.worker_id}` : ""}
                    {e.message ? ` · ${e.message}` : ""}
                  </div>
                </div>
                <span className="spacer" />
                <span className="when">{fmtDate(e.created_at)}</span>
              </li>
            ))}
          </ol>
        )}
      </div>
    </div>
  );
}

function SignalForm({
  runId,
  activityId,
  defaultSignal,
  onSent,
  onError,
}: {
  runId: string;
  activityId: string;
  defaultSignal: string;
  onSent: () => void;
  onError: (msg: string) => void;
}) {
  const [signal, setSignal] = useState(defaultSignal);
  const [payloadJson, setPayloadJson] = useState("{}");
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    let payload: Record<string, unknown>;
    try {
      payload = JSON.parse(payloadJson) as Record<string, unknown>;
    } catch {
      onError("Signal payload must be a JSON object.");
      return;
    }
    setBusy(true);
    try {
      await api.signalRun(runId, signal.trim() || null, payload);
      onSent();
    } catch (err) {
      onError(err instanceof ApiError ? `${err.message} (${err.code})` : "Signal failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <form className="panel" onSubmit={submit}>
      <h2>Waiting for signal — {activityId}</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        This activity is parked. Deliver a signal to resume it; the payload becomes available to the activity.
      </p>
      <div className="form-grid">
        <Field label="Signal name (optional)">
          <input value={signal} onChange={(e) => setSignal(e.target.value)} placeholder="e.g. approval" />
        </Field>
      </div>
      <Field label="Signal payload (JSON object)">
        <textarea className="mono" value={payloadJson} onChange={(e) => setPayloadJson(e.target.value)} rows={4} spellCheck={false} />
      </Field>
      <button type="submit" className="btn" disabled={busy}>
        {busy ? "Sending…" : "Send signal"}
      </button>
    </form>
  );
}

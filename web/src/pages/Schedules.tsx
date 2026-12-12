import { useCallback, useState, type FormEvent } from "react";
import { Link } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { ConfirmButton, EmptyState, ErrorState, Field, fmtDate, Pager, Spinner, StatusBadge, usePolling } from "../components";
import type { Schedule } from "../types";

export default function SchedulesPage() {
  const { canOperate } = useRole();
  const [items, setItems] = useState<Schedule[] | null>(null);
  const [total, setTotal] = useState(0);
  const [limit] = useState(20);
  const [offset, setOffset] = useState(0);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  const [workflowId, setWorkflowId] = useState("");
  const [cron, setCron] = useState("*/15 * * * *");
  const [version, setVersion] = useState("");
  const [inputJson, setInputJson] = useState("{}");
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);

  const load = useCallback(() => {
    api.listSchedules(limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset]);

  usePolling(load, 15000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    let input: Record<string, unknown>;
    try {
      input = JSON.parse(inputJson) as Record<string, unknown>;
    } catch {
      setFormError("Input must be a JSON object.");
      return;
    }
    setCreating(true);
    try {
      const created = await api.createSchedule({
        workflow_id: workflowId.trim(),
        cron: cron.trim(),
        input,
        ...(version.trim() ? { version: Number(version) } : {}),
      });
      setNotice(`Schedule created for ${created.workflow_id} — next run ${fmtDate(created.next_run_at)}.`);
      setWorkflowId("");
      setOffset(0);
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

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
      <h1>Schedules</h1>
      <p className="subtitle">Cron-triggered workflow runs. Firing is idempotent — a schedule slot can never start the same run twice.</p>
      {notice && <div className="banner" role="status">{notice}<button type="button" className="btn btn-ghost btn-sm" onClick={() => setNotice(null)}>Dismiss</button></div>}
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}

      {canOperate && (
        <form className="panel" onSubmit={onCreate}>
          <h2>New schedule</h2>
          {formError && <p className="form-error" role="alert">{formError}</p>}
          <div className="form-grid">
            <Field label="Workflow ID">
              <input required value={workflowId} onChange={(e) => setWorkflowId(e.target.value)} placeholder="e.g. nightly-report" />
            </Field>
            <Field label="Cron expression (minute hour day month weekday)">
              <input required value={cron} onChange={(e) => setCron(e.target.value)} className="mono" placeholder="*/15 * * * *" />
            </Field>
            <Field label="Version (optional — latest if empty)">
              <input type="number" min={1} value={version} onChange={(e) => setVersion(e.target.value)} />
            </Field>
          </div>
          <Field label="Run input (JSON object)">
            <textarea className="mono" value={inputJson} onChange={(e) => setInputJson(e.target.value)} rows={4} spellCheck={false} />
          </Field>
          <button type="submit" className="btn" disabled={creating}>
            {creating ? "Creating…" : "Create schedule"}
          </button>
        </form>
      )}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading schedules…" />
      ) : items.length === 0 ? (
        <EmptyState message="No schedules yet. Create one above — it will start runs on its cron cadence." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Workflow</th><th>Cron</th><th>Status</th><th>Next run</th><th>Last run</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {items.map((s) => (
                  <tr key={s.id}>
                    <td>
                      <strong>{s.workflow_id}</strong>
                      {s.version ? <span className="muted"> v{s.version}</span> : null}
                      {s.last_error && <div className="form-error small" style={{ margin: 2 }}>{s.last_error}</div>}
                    </td>
                    <td className="mono">{s.cron}</td>
                    <td><StatusBadge status={s.enabled ? "ACTIVE" : "PAUSED"} /></td>
                    <td>{fmtDate(s.next_run_at)}</td>
                    <td>
                      {s.last_run_id ? (
                        <Link to={`/runs/${s.last_run_id}`} className="mono">{s.last_run_id.slice(0, 8)}…</Link>
                      ) : (
                        <span className="muted">—</span>
                      )}
                      <div className="muted small">{fmtDate(s.last_run_at)}</div>
                    </td>
                    <td>
                      {canOperate && (
                        <span className="row">
                          <button
                            type="button"
                            className="btn btn-secondary btn-sm"
                            onClick={() => void act(() => api.setScheduleEnabled(s.id, !s.enabled))}
                          >
                            {s.enabled ? "Pause" : "Resume"}
                          </button>
                          <ConfirmButton
                            label="Delete"
                            confirmLabel="Confirm delete"
                            onConfirm={() => void act(() => api.deleteSchedule(s.id))}
                          />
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

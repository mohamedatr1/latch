import { useCallback, useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import { EmptyState, ErrorState, Field, fmtDate, JsonView, Modal, Pager, Spinner, usePolling } from "../components";
import type { Definition } from "../types";

const TEMPLATE = JSON.stringify(
  {
    activities: [
      { id: "greet", type: "echo", input: { text: "hello" } },
      { id: "shout", type: "upper", input: { text: "hello" }, depends_on: ["greet"] },
    ],
  },
  null,
  2,
);

export default function DefinitionsPage() {
  const { canOperate } = useRole();
  const navigate = useNavigate();
  const [items, setItems] = useState<Definition[] | null>(null);
  const [total, setTotal] = useState(0);
  const [limit] = useState(20);
  const [offset, setOffset] = useState(0);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);

  const [workflowId, setWorkflowId] = useState("");
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [timeout, setTimeout] = useState("");
  const [activitiesJson, setActivitiesJson] = useState(TEMPLATE);
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);

  const [viewing, setViewing] = useState<Definition | null>(null);
  const [starting, setStarting] = useState<Definition | null>(null);

  const load = useCallback(() => {
    api.listDefinitions(null, limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset]);

  usePolling(load, 15000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    let activities: unknown;
    try {
      activities = JSON.parse(activitiesJson);
    } catch {
      setFormError("Activities is not valid JSON.");
      return;
    }
    setCreating(true);
    try {
      const body: Record<string, unknown> = {
        workflow_id: workflowId.trim(),
        name: name.trim(),
        activities,
      };
      if (description.trim()) body.description = description.trim();
      if (timeout.trim()) body.timeout_seconds = Number(timeout);
      const created = await api.createDefinition(body);
      setNotice(`Created ${created.workflow_id} v${created.version}.`);
      setWorkflowId(""); setName(""); setDescription(""); setTimeout("");
      setOffset(0);
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

  return (
    <div>
      <h1>Workflow definitions</h1>
      <p className="subtitle">Versioned, immutable definitions. Publishing a new version never changes existing runs.</p>
      {notice && <div className="banner" role="status">{notice}<button type="button" className="btn btn-ghost btn-sm" onClick={() => setNotice(null)}>Dismiss</button></div>}

      {canOperate && (
        <form className="panel" onSubmit={onCreate}>
          <h2>Create a new version</h2>
          {formError && <p className="form-error" role="alert">{formError}</p>}
          <div className="form-grid">
            <Field label="Workflow ID">
              <input required value={workflowId} onChange={(e) => setWorkflowId(e.target.value)} placeholder="e.g. order-fulfilment" />
            </Field>
            <Field label="Name">
              <input required value={name} onChange={(e) => setName(e.target.value)} placeholder="Order fulfilment" />
            </Field>
            <Field label="Description (optional)">
              <input value={description} onChange={(e) => setDescription(e.target.value)} />
            </Field>
            <Field label="Overall timeout seconds (optional)">
              <input type="number" min={1} value={timeout} onChange={(e) => setTimeout(e.target.value)} placeholder="e.g. 3600" />
            </Field>
          </div>
          <Field label="Activities (JSON array: id, type, depends_on, input, timeout_seconds, max_attempts, retry)">
            <textarea className="mono" value={activitiesJson} onChange={(e) => setActivitiesJson(e.target.value)} rows={9} spellCheck={false} />
          </Field>
          <button type="submit" className="btn" disabled={creating}>
            {creating ? "Creating…" : "Create definition version"}
          </button>
        </form>
      )}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading definitions…" />
      ) : items.length === 0 ? (
        <EmptyState message="No workflow definitions yet. Create one above (or via the API/SDK/CLI)." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Workflow</th><th>Version</th><th>Activities</th><th>Created</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {items.map((d) => (
                  <tr key={d.id}>
                    <td>
                      <strong>{d.workflow_id}</strong>
                      <div className="muted small">{d.name}</div>
                    </td>
                    <td>v{d.version}</td>
                    <td>{d.activity_count}</td>
                    <td>{fmtDate(d.created_at)}</td>
                    <td>
                      <span className="row">
                        <button type="button" className="btn btn-secondary btn-sm" onClick={() => setViewing(d)}>View</button>
                        {canOperate && (
                          <button type="button" className="btn btn-sm" onClick={() => setStarting(d)}>Start run</button>
                        )}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pager total={total} limit={limit} offset={offset} onChange={setOffset} />
        </>
      )}

      {viewing && (
        <Modal title={`${viewing.workflow_id} v${viewing.version}`} onClose={() => setViewing(null)}>
          <dl className="kv-grid">
            <div><dt>Name</dt><dd>{viewing.name}</dd></div>
            <div><dt>Definition ID</dt><dd className="mono">{viewing.id}</dd></div>
            <div><dt>Hash</dt><dd className="mono">{viewing.hash.slice(0, 16)}…</dd></div>
            <div><dt>Overall timeout</dt><dd>{viewing.timeout_seconds ?? "—"}s</dd></div>
          </dl>
          <h2 style={{ marginTop: 18 }}>Definition</h2>
          <JsonView value={viewing.definition} />
        </Modal>
      )}

      {starting && (
        <StartRunModal
          definition={starting}
          onClose={() => setStarting(null)}
          onStarted={(runId) => { setStarting(null); navigate(`/runs/${runId}`); }}
        />
      )}
    </div>
  );
}

function StartRunModal({ definition, onClose, onStarted }: { definition: Definition; onClose: () => void; onStarted: (id: string) => void }) {
  const [inputJson, setInputJson] = useState("{}");
  const [idem, setIdem] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    let input: Record<string, unknown>;
    try {
      input = JSON.parse(inputJson) as Record<string, unknown>;
    } catch {
      setError("Run input must be a JSON object.");
      return;
    }
    setBusy(true);
    try {
      const run = await api.startRun({
        workflow_id: definition.workflow_id,
        version: definition.version,
        input,
        ...(idem.trim() ? { idempotency_key: idem.trim() } : {}),
      });
      onStarted(run.id);
    } catch (err) {
      setError(err instanceof ApiError ? `${err.message} (${err.code})` : "Start failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal title={`Start ${definition.workflow_id} v${definition.version}`} onClose={onClose}>
      <form onSubmit={submit}>
        {error && <p className="form-error" role="alert">{error}</p>}
        <Field label="Run input (JSON object)">
          <textarea className="mono" value={inputJson} onChange={(e) => setInputJson(e.target.value)} rows={5} spellCheck={false} />
        </Field>
        <Field label="Idempotency key (optional)">
          <input value={idem} onChange={(e) => setIdem(e.target.value)} placeholder="e.g. order-12345" />
        </Field>
        <p className="muted small">
          Re-submitting with the same idempotency key returns the existing run instead of creating a duplicate.
        </p>
        <div className="row">
          <button type="submit" className="btn" disabled={busy}>{busy ? "Starting…" : "Start run"}</button>
          <button type="button" className="btn btn-ghost" onClick={onClose}>Cancel</button>
        </div>
      </form>
    </Modal>
  );
}

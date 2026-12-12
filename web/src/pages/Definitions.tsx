import { useCallback, useEffect, useMemo, useRef, useState, type FormEvent, type PointerEvent } from "react";
import { useNavigate } from "react-router-dom";
import { api, ApiError } from "../api";
import { useRole } from "../auth";
import {
  ConfirmButton,
  EmptyState,
  ErrorState,
  Field,
  fmtDate,
  JsonView,
  Modal,
  Pager,
  Spinner,
  usePolling,
} from "../components";
import type { Definition } from "../types";

/* ------------------------------------------------------------------ */
/* Visual canvas builder                                              */
/* ------------------------------------------------------------------ */

interface Row {
  key: number;
  id: string;
  type: string;
  dependsOn: string[];
  timeout: string;
  maxAttempts: string;
  inputJson: string;
  x: number;
  y: number;
}

let rowSeq = 0;
function newRow(partial: Partial<Row> = {}): Row {
  rowSeq += 1;
  return {
    key: rowSeq,
    id: partial.id ?? `step${rowSeq}`,
    type: partial.type ?? "echo",
    dependsOn: partial.dependsOn ?? [],
    timeout: partial.timeout ?? "60",
    maxAttempts: partial.maxAttempts ?? "3",
    inputJson: partial.inputJson ?? "{}",
    x: partial.x ?? 24,
    y: partial.y ?? 24,
  };
}

const NODE_W = 176;
const PORT_Y = 40;

const HANDLER_HINTS: [string, string][] = [
  ["echo", "Copy the input back (demo)"],
  ["upper", "Shout the text (uppercase)"],
  ["sleep", "Wait some seconds"],
  ["flaky", "Demo: fails N times, then succeeds"],
  ["noop", "Do nothing, succeed"],
  ["wait_signal", "Pause until someone sends a signal"],
  ["greet", "Say hello"],
];

interface Template {
  name: string;
  workflowId: string;
  workflowName: string;
  rows: Partial<Row>[];
}

const TEMPLATES: Template[] = [
  {
    name: "Hello world",
    workflowId: "hello",
    workflowName: "Hello workflow",
    rows: [
      { id: "greet", type: "echo", inputJson: '{"text": "hello"}' },
      { id: "shout", type: "upper", inputJson: '{"text": "hello"}', dependsOn: ["greet"] },
    ],
  },
  {
    name: "Order fulfilment",
    workflowId: "order-fulfilment",
    workflowName: "Order fulfilment",
    rows: [
      { id: "validate", type: "echo", inputJson: '{"order": "1001"}' },
      { id: "charge", type: "flaky", inputJson: '{"fail_times": 1}', dependsOn: ["validate"], maxAttempts: "3" },
      { id: "ship", type: "sleep", inputJson: '{"seconds": 1}', dependsOn: ["charge"] },
    ],
  },
  {
    name: "Approval flow",
    workflowId: "approval-flow",
    workflowName: "Approval flow",
    rows: [
      { id: "approval", type: "wait_signal", inputJson: '{"signal": "approval"}' },
      { id: "done", type: "upper", inputJson: '{"text": "approved"}', dependsOn: ["approval"] },
    ],
  },
];

function validateRows(rows: Row[]): string[] {
  const errors: string[] = [];
  const ids = rows.map((r) => r.id.trim());
  if (rows.length === 0) errors.push("Add at least one step.");
  const seen = new Set<string>();
  for (const [i, id] of ids.entries()) {
    if (!id) errors.push(`Step ${i + 1} needs a name.`);
    else if (seen.has(id)) errors.push(`Duplicate step name: ${id}`);
    seen.add(id);
  }
  for (const row of rows) {
    if (!row.type.trim()) errors.push(`Step "${row.id || "?"}" needs a task type.`);
    for (const dep of row.dependsOn) {
      if (!seen.has(dep)) errors.push(`Step "${row.id}" runs after unknown step "${dep}".`);
      if (dep === row.id) errors.push(`Step "${row.id}" cannot run after itself.`);
    }
    try {
      const parsed: unknown = JSON.parse(row.inputJson || "{}");
      if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
        errors.push(`Step "${row.id}" input must be a JSON object.`);
      }
    } catch {
      errors.push(`Step "${row.id}" input is not valid JSON.`);
    }
  }
  const indegree = new Map<string, number>(ids.map((id) => [id, 0]));
  const outgoing = new Map<string, string[]>(ids.map((id) => [id, []]));
  for (const row of rows) {
    for (const dep of row.dependsOn) {
      if (outgoing.has(dep) && indegree.has(row.id)) {
        outgoing.get(dep)!.push(row.id);
        indegree.set(row.id, (indegree.get(row.id) ?? 0) + 1);
      }
    }
  }
  const queue = [...indegree.entries()].filter(([, d]) => d === 0).map(([id]) => id);
  let visited = 0;
  while (queue.length) {
    const node = queue.pop()!;
    visited += 1;
    for (const nxt of outgoing.get(node) ?? []) {
      const d = (indegree.get(nxt) ?? 0) - 1;
      indegree.set(nxt, d);
      if (d === 0) queue.push(nxt);
    }
  }
  if (visited < ids.length) errors.push("The steps form a cycle — check the connections.");
  return errors;
}

function autoLayout(rows: Row[]): Row[] {
  const byId = new Map(rows.map((r) => [r.id.trim(), r]));
  const levelOf = new Map<string, number>();
  const compute = (id: string, guard: Set<string>): number => {
    if (levelOf.has(id)) return levelOf.get(id)!;
    if (guard.has(id)) return 0;
    guard.add(id);
    let lvl = 0;
    for (const dep of byId.get(id)?.dependsOn ?? []) {
      if (byId.has(dep)) lvl = Math.max(lvl, compute(dep, guard) + 1);
    }
    guard.delete(id);
    levelOf.set(id, lvl);
    return lvl;
  };
  for (const r of rows) compute(r.id.trim(), new Set());
  const perLevel = new Map<number, number>();
  return rows.map((r) => {
    const lvl = levelOf.get(r.id.trim()) ?? 0;
    const idx = perLevel.get(lvl) ?? 0;
    perLevel.set(lvl, idx + 1);
    return { ...r, x: 24 + lvl * 220, y: 24 + idx * 110 };
  });
}

interface CanvasProps {
  rows: Row[];
  selectedKey: number | null;
  onSelect: (key: number) => void;
  onMove: (key: number, x: number, y: number) => void;
  onConnect: (fromId: string, toKey: number) => void;
}

function WorkflowCanvas({ rows, selectedKey, onSelect, onMove, onConnect }: CanvasProps) {
  const ref = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState({ w: 860, h: 340 });
  const [drag, setDrag] = useState<{ key: number; dx: number; dy: number } | null>(null);
  const [connect, setConnect] = useState<{ fromKey: number; x: number; y: number } | null>(null);

  useEffect(() => {
    const measure = () => {
      if (ref.current) setSize({ w: ref.current.clientWidth, h: ref.current.clientHeight });
    };
    measure();
    window.addEventListener("resize", measure);
    return () => window.removeEventListener("resize", measure);
  }, []);

  const toCanvas = (clientX: number, clientY: number) => {
    const rect = ref.current?.getBoundingClientRect();
    if (!rect) return { x: 0, y: 0 };
    return { x: clientX - rect.left, y: clientY - rect.top };
  };

  const onNodePointerDown = (e: PointerEvent, row: Row) => {
    if ((e.target as HTMLElement).dataset.port) return;
    onSelect(row.key);
    const p = toCanvas(e.clientX, e.clientY);
    setDrag({ key: row.key, dx: p.x - row.x, dy: p.y - row.y });
    (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
  };

  const onPointerMove = (e: PointerEvent) => {
    const p = toCanvas(e.clientX, e.clientY);
    if (drag) {
      onMove(drag.key, Math.max(0, Math.min(size.w - NODE_W, p.x - drag.dx)), Math.max(0, Math.min(size.h - 70, p.y - drag.dy)));
    }
    if (connect) setConnect({ ...connect, x: p.x, y: p.y });
  };

  const onPointerUp = (e: PointerEvent) => {
    if (connect) {
      const target = (e.target as HTMLElement).closest<HTMLElement>("[data-input-key]");
      if (target) {
        const from = rows.find((r) => r.key === connect.fromKey);
        const toKey = Number(target.dataset.inputKey);
        if (from && toKey !== connect.fromKey) onConnect(from.id.trim(), toKey);
      }
      setConnect(null);
    }
    setDrag(null);
  };

  const byId = new Map(rows.map((r) => [r.id.trim(), r]));
  const edges: { x1: number; y1: number; x2: number; y2: number; key: string }[] = [];
  for (const row of rows) {
    for (const dep of row.dependsOn) {
      const src = byId.get(dep);
      if (src) edges.push({ x1: src.x + NODE_W, y1: src.y + PORT_Y, x2: row.x, y2: row.y + PORT_Y, key: `${dep}->${row.id}` });
    }
  }
  const connectRow = connect ? rows.find((r) => r.key === connect.fromKey) : undefined;

  return (
    <div
      ref={ref}
      className="wf-canvas"
      onPointerMove={onPointerMove}
      onPointerUp={onPointerUp}
      role="application"
      aria-label="Workflow canvas. Drag steps to move them. Drag from a step's right dot to another step to connect them."
    >
      <svg className="wf-canvas-svg" viewBox={`0 0 ${size.w} ${size.h}`} preserveAspectRatio="none" aria-hidden="true">
        <defs>
          <marker id="wf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M0 0L10 5L0 10z" fill="var(--border-strong)" />
          </marker>
        </defs>
        {edges.map((e) => (
          <line key={e.key} x1={e.x1} y1={e.y1} x2={e.x2} y2={e.y2} stroke="var(--border-strong)" strokeWidth="1.6" markerEnd="url(#wf-arrow)" />
        ))}
        {connect && connectRow && (
          <line
            x1={connectRow.x + NODE_W} y1={connectRow.y + PORT_Y} x2={connect.x} y2={connect.y}
            stroke="var(--primary)" strokeWidth="1.8" strokeDasharray="5 4"
          />
        )}
      </svg>
      {rows.map((row) => (
        <div
          key={row.key}
          data-node-key={row.key}
          className="wf-node"
          style={{
            left: row.x,
            top: row.y,
            width: NODE_W,
            borderColor: selectedKey === row.key ? "var(--primary)" : undefined,
            boxShadow: selectedKey === row.key ? "0 0 0 2px var(--primary-soft)" : undefined,
          }}
          onPointerDown={(e) => onNodePointerDown(e, row)}
        >
          <div
            data-input-key={row.key}
            data-testid={`port-in-${row.key}`}
            className="wf-port wf-port-in"
            title="Drop connection here"
          />
          <div className="wf-node-title">{row.id.trim() || "unnamed step"}</div>
          <div className="wf-node-type">{row.type.trim() || "—"}</div>
          <div
            data-port="out"
            data-testid={`port-out-${row.key}`}
            className="wf-port wf-port-out"
            title="Drag to connect to another step"
            onPointerDown={(e) => {
              e.stopPropagation();
              onSelect(row.key);
              const p = toCanvas(e.clientX, e.clientY);
              setConnect({ fromKey: row.key, x: p.x, y: p.y });
            }}
          />
        </div>
      ))}
      {rows.length === 0 && (
        <p className="muted" style={{ position: "absolute", left: 16, top: 12 }}>Add a step to begin.</p>
      )}
    </div>
  );
}

/* ------------------------------------------------------------------ */
/* Page                                                               */
/* ------------------------------------------------------------------ */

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
  const [overallTimeout, setOverallTimeout] = useState("");
  const [rows, setRows] = useState<Row[]>(() => autoLayout(TEMPLATES[0].rows.map((r) => newRow(r))));
  const [selectedKey, setSelectedKey] = useState<number | null>(null);
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);

  const [viewing, setViewing] = useState<Definition | null>(null);
  const [starting, setStarting] = useState<Definition | null>(null);
  const [compareIds, setCompareIds] = useState<string[]>([]);

  const load = useCallback(() => {
    api.listDefinitions(null, limit, offset)
      .then((p) => { setItems(p.items); setTotal(p.total); setError(null); })
      .catch(setError);
  }, [limit, offset]);

  usePolling(load, 15000);

  const rowErrors = useMemo(() => validateRows(rows), [rows]);
  const selected = rows.find((r) => r.key === selectedKey) ?? rows[0] ?? null;

  const updateRow = (key: number, patch: Partial<Row>) => {
    setRows((rs) => rs.map((r) => (r.key === key ? { ...r, ...patch } : r)));
  };

  const applyTemplate = (t: Template) => {
    setWorkflowId(t.workflowId);
    setName(t.workflowName);
    const laid = autoLayout(t.rows.map((r) => newRow(r)));
    setRows(laid);
    setSelectedKey(laid[0]?.key ?? null);
    setFormError(null);
  };

  const addStep = () => {
    const r = newRow({ x: 24 + (rows.length % 4) * 190, y: 24 + (rows.length % 3) * 96 });
    setRows((rs) => [...rs, r]);
    setSelectedKey(r.key);
  };

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    if (rowErrors.length) {
      setFormError(rowErrors[0]);
      return;
    }
    const activities = rows.map((r) => ({
      id: r.id.trim(),
      type: r.type.trim(),
      depends_on: r.dependsOn,
      input: JSON.parse(r.inputJson || "{}") as Record<string, unknown>,
      timeout_seconds: Number(r.timeout) || 60,
      max_attempts: Number(r.maxAttempts) || 3,
    }));
    setCreating(true);
    try {
      const body: Record<string, unknown> = {
        workflow_id: workflowId.trim(),
        name: name.trim(),
        activities,
      };
      if (description.trim()) body.description = description.trim();
      if (overallTimeout.trim()) body.timeout_seconds = Number(overallTimeout);
      const created = await api.createDefinition(body);
      setNotice(`Created ${created.workflow_id} v${created.version}.`);
      setWorkflowId(""); setName(""); setDescription(""); setOverallTimeout("");
      setOffset(0);
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

  const onRollback = async (d: Definition) => {
    setNotice(null);
    setError(null);
    try {
      const created = await api.rollbackWorkflow(d.workflow_id, d.version);
      setNotice(`Rolled back ${d.workflow_id} to v${d.version} — published as new v${created.version}.`);
      setOffset(0);
      load();
    } catch (err) {
      setError(err instanceof ApiError ? err : new Error("Rollback failed."));
    }
  };

  const toggleCompare = (id: string) => {
    setCompareIds((ids) => {
      if (ids.includes(id)) return ids.filter((x) => x !== id);
      return [...ids.slice(-1), id];
    });
  };

  const comparePair = useMemo(() => {
    if (compareIds.length !== 2 || !items) return null;
    const a = items.find((d) => d.id === compareIds[0]);
    const b = items.find((d) => d.id === compareIds[1]);
    return a && b ? [a, b] as const : null;
  }, [compareIds, items]);

  const latestVersionByWorkflow = useMemo(() => {
    const map = new Map<string, number>();
    for (const d of items ?? []) {
      map.set(d.workflow_id, Math.max(map.get(d.workflow_id) ?? 0, d.version));
    }
    return map;
  }, [items]);

  return (
    <div>
      <h1>Workflow definitions</h1>
      <p className="subtitle">Build a workflow on the canvas — drag steps to arrange them, drag from a step’s right dot to another step to connect them. Publishing a new version never changes runs that already started.</p>
      {notice && <div className="banner" role="status">{notice}<button type="button" className="btn btn-ghost btn-sm" onClick={() => setNotice(null)}>Dismiss</button></div>}

      {canOperate && (
        <form className="panel" onSubmit={onCreate}>
          <div className="row" style={{ marginBottom: 12 }}>
            <h2 style={{ margin: 0 }}>Create a new version</h2>
            <span className="spacer" />
            <span className="muted small">Start from a template:</span>
            {TEMPLATES.map((t) => (
              <button key={t.name} type="button" className="btn btn-secondary btn-sm" onClick={() => applyTemplate(t)}>
                {t.name}
              </button>
            ))}
          </div>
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
            <Field label="Overall time limit in seconds (optional)">
              <input type="number" min={1} value={overallTimeout} onChange={(e) => setOverallTimeout(e.target.value)} placeholder="e.g. 3600" />
            </Field>
          </div>

          <div className="row" style={{ marginTop: 6, marginBottom: 8 }}>
            <h2 style={{ margin: 0 }}>Canvas</h2>
            <span className="spacer" />
            <button type="button" className="btn btn-secondary btn-sm" onClick={() => setRows((rs) => autoLayout(rs))}>
              Auto-arrange
            </button>
            <button type="button" className="btn btn-secondary btn-sm" onClick={addStep}>
              + Add step
            </button>
          </div>

          <div className="wf-layout">
            <WorkflowCanvas
              rows={rows}
              selectedKey={selected?.key ?? null}
              onSelect={setSelectedKey}
              onMove={(key, x, y) => updateRow(key, { x, y })}
              onConnect={(fromId, toKey) =>
                updateRow(toKey, {
                  dependsOn: [...new Set([...(rows.find((r) => r.key === toKey)?.dependsOn ?? []), fromId])],
                })
              }
            />
            <div className="wf-inspector">
              {selected ? (
                <>
                  <div className="row" style={{ marginBottom: 8 }}>
                    <strong>Step settings</strong>
                    <span className="spacer" />
                    <button
                      type="button"
                      className="btn btn-ghost btn-sm"
                      aria-label={`Remove step ${selected.id || ""}`}
                      onClick={() => {
                        setRows((rs) => rs.filter((r) => r.key !== selected.key).map((r) => ({
                          ...r,
                          dependsOn: r.dependsOn.filter((d) => d !== selected.id.trim()),
                        })));
                        setSelectedKey(null);
                      }}
                    >
                      Remove step
                    </button>
                  </div>
                  <Field label="Step name">
                    <input
                      required
                      value={selected.id}
                      onChange={(e) => updateRow(selected.key, { id: e.target.value })}
                      placeholder="e.g. charge-payment"
                    />
                  </Field>
                  <Field label="What should it do? (task type)">
                    <input
                      required
                      value={selected.type}
                      onChange={(e) => updateRow(selected.key, { type: e.target.value })}
                      list="handler-hints"
                      placeholder="echo"
                    />
                  </Field>
                  <div className="form-grid">
                    <Field label="Seconds allowed">
                      <input type="number" min={1} max={3600} value={selected.timeout} onChange={(e) => updateRow(selected.key, { timeout: e.target.value })} />
                    </Field>
                    <Field label="Attempts allowed">
                      <input type="number" min={1} max={20} value={selected.maxAttempts} onChange={(e) => updateRow(selected.key, { maxAttempts: e.target.value })} />
                    </Field>
                  </div>
                  <Field label="Runs after (empty = start immediately)">
                    <span className="row">
                      {rows.filter((r) => r.key !== selected.key && r.id.trim()).map((other) => (
                        <label key={other.key} className="row" style={{ gap: 5, fontWeight: 500, fontSize: 13 }}>
                          <input
                            type="checkbox"
                            style={{ width: "auto", minHeight: 0 }}
                            checked={selected.dependsOn.includes(other.id.trim())}
                            onChange={(e) =>
                              updateRow(selected.key, {
                                dependsOn: e.target.checked
                                  ? [...selected.dependsOn, other.id.trim()]
                                  : selected.dependsOn.filter((d) => d !== other.id.trim()),
                              })
                            }
                          />
                          {other.id.trim()}
                        </label>
                      ))}
                      {rows.filter((r) => r.key !== selected.key && r.id.trim()).length === 0 && (
                        <span className="muted small">No other steps yet</span>
                      )}
                    </span>
                  </Field>
                  <Field label="Input (JSON — the step’s data)">
                    <textarea
                      className="mono"
                      value={selected.inputJson}
                      onChange={(e) => updateRow(selected.key, { inputJson: e.target.value })}
                      rows={3}
                      spellCheck={false}
                    />
                  </Field>
                </>
              ) : (
                <p className="muted small">Select a step on the canvas to edit it, or add a new step.</p>
              )}
            </div>
          </div>
          <datalist id="handler-hints">
            {HANDLER_HINTS.map(([value, label]) => (
              <option key={value} value={value} label={label} />
            ))}
          </datalist>

          {rowErrors.length > 0 && (
            <div className="banner banner-error" role="alert" style={{ marginTop: 10 }}>
              {rowErrors[0]}
            </div>
          )}

          <div style={{ marginTop: 14 }}>
            <button type="submit" className="btn" disabled={creating || rowErrors.length > 0}>
              {creating ? "Creating…" : "Create definition version"}
            </button>
          </div>
        </form>
      )}

      {comparePair && <DiffPanel a={comparePair[0]} b={comparePair[1]} />}

      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading definitions…" />
      ) : items.length === 0 ? (
        <EmptyState message="No workflow definitions yet. Create your first one above — try a template to get started in seconds." />
      ) : (
        <>
          <div className="panel table-wrap" style={{ padding: 0 }}>
            <table className="table">
              <thead>
                <tr><th>Workflow</th><th>Version</th><th>Steps</th><th>Created</th><th>Actions</th></tr>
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
                        <label className="row" style={{ gap: 5, fontWeight: 500, fontSize: 12.5 }}>
                          <input
                            type="checkbox"
                            style={{ width: "auto", minHeight: 0 }}
                            checked={compareIds.includes(d.id)}
                            onChange={() => toggleCompare(d.id)}
                          />
                          Compare
                        </label>
                        {canOperate && d.version < (latestVersionByWorkflow.get(d.workflow_id) ?? d.version) && (
                          <ConfirmButton
                            label="Rollback"
                            confirmLabel={`Publish v${d.version} as latest`}
                            className="btn btn-secondary btn-sm"
                            onConfirm={() => void onRollback(d)}
                          />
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

function DiffPanel({ a, b }: { a: Definition; b: Definition }) {
  const actsA = new Map((a.definition.activities ?? []).map((x) => [x.id, x]));
  const actsB = new Map((b.definition.activities ?? []).map((x) => [x.id, x]));
  const lines: { kind: string; text: string }[] = [];
  for (const id of actsB.keys()) {
    if (!actsA.has(id)) lines.push({ kind: "added", text: `Added step “${id}” (${actsB.get(id)?.type})` });
  }
  for (const id of actsA.keys()) {
    if (!actsB.has(id)) lines.push({ kind: "removed", text: `Removed step “${id}” (${actsA.get(id)?.type})` });
  }
  for (const [id, actB] of actsB.entries()) {
    const actA = actsA.get(id);
    if (!actA) continue;
    const fields = ["type", "depends_on", "timeout_seconds", "max_attempts"] as const;
    for (const f of fields) {
      const va = JSON.stringify(actA[f] ?? (f === "depends_on" ? [] : undefined));
      const vb = JSON.stringify(actB[f] ?? (f === "depends_on" ? [] : undefined));
      if (va !== vb) lines.push({ kind: "changed", text: `Step “${id}” ${f}: ${va} → ${vb}` });
    }
    if (JSON.stringify(actA.input ?? {}) !== JSON.stringify(actB.input ?? {})) {
      lines.push({ kind: "changed", text: `Step “${id}” input changed` });
    }
  }
  if (a.timeout_seconds !== b.timeout_seconds) {
    lines.push({ kind: "changed", text: `Overall timeout: ${a.timeout_seconds ?? "—"} → ${b.timeout_seconds ?? "—"}` });
  }
  return (
    <div className="panel">
      <h2>Comparing {a.workflow_id} v{a.version} → v{b.version}</h2>
      {lines.length === 0 ? (
        <p className="muted">No differences in steps or settings between these versions.</p>
      ) : (
        <ul style={{ margin: 0, paddingLeft: 18 }}>
          {lines.map((l, i) => (
            <li key={i} style={{ padding: "3px 0" }}>
              <strong>[{l.kind}]</strong> {l.text}
            </li>
          ))}
        </ul>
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

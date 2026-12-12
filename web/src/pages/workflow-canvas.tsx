import { useEffect, useRef, useState, type PointerEvent } from "react";

export const NODE_W = 176;
export const PORT_Y = 40;

export interface Row {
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

interface CanvasProps {
  rows: Row[];
  selectedKey: number | null;
  onSelect: (key: number) => void;
  onMove: (key: number, x: number, y: number) => void;
  onConnect: (fromId: string, toKey: number) => void;
}

export function WorkflowCanvas({ rows, selectedKey, onSelect, onMove, onConnect }: CanvasProps) {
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


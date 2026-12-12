import { useEffect, useState, type ComponentType, type FormEvent, type ReactNode } from "react";
import { Link, NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "./auth";
import { api, ApiError } from "./api";
import {
  IconAlert,
  IconCheck,
  IconChevronLeft,
  IconChevronRight,
  IconClock,
  IconDashboard,
  IconKey,
  IconLayers,
  IconLogo,
  IconLogout,
  IconMonitor,
  IconMoon,
  IconPlay,
  IconPulse,
  IconSearch,
  IconSettings,
  IconSun,
  IconWorkflow,
} from "./icons";
import type { QueueHealth } from "./types";

export function usePolling(fn: () => void, ms: number, enabled = true) {
  useEffect(() => {
    if (!enabled) return;
    fn();
    const id = setInterval(fn, ms);
    return () => clearInterval(id);
  }, [enabled, ms]); // eslint-disable-line react-hooks/exhaustive-deps
}

export function StatusBadge({ status }: { status: string }) {
  const cls = `badge badge-${status.toLowerCase()}`;
  return <span className={cls}>{status}</span>;
}

export function Spinner({ label = "Loading…" }: { label?: string }) {
  return (
    <div className="state-box" role="status" aria-live="polite">
      <span className="spinner" aria-hidden="true" />
      <span>{label}</span>
    </div>
  );
}

export function ErrorState({ error, onRetry }: { error: unknown; onRetry?: () => void }) {
  const is403 = error instanceof ApiError && error.status === 403;
  const title = is403 ? "Permission denied" : "Something went wrong";
  const message =
    error instanceof ApiError
      ? `${error.message} (${error.code}${error.status ? `, HTTP ${error.status}` : ""})`
      : "An unexpected error occurred.";
  return (
    <div className="state-box error" role="alert">
      <strong>{title}</strong>
      <span>{message}</span>
      {onRetry && (
        <button type="button" className="btn btn-secondary" onClick={onRetry}>
          Retry
        </button>
      )}
    </div>
  );
}

export function EmptyState({ message }: { message: string }) {
  return (
    <div className="state-box" role="status">
      <span>{message}</span>
    </div>
  );
}

export function JsonView({ value }: { value: unknown }) {
  if (value === null || value === undefined) return <span className="muted">—</span>;
  return <pre className="json-view">{JSON.stringify(value, null, 2)}</pre>;
}

export function fmtDate(iso: string | null | undefined): string {
  if (!iso) return "—";
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso : d.toLocaleString();
}

export function Pager({
  total,
  limit,
  offset,
  onChange,
}: {
  total: number;
  limit: number;
  offset: number;
  onChange: (offset: number) => void;
}) {
  const page = Math.floor(offset / limit) + 1;
  const pages = Math.max(1, Math.ceil(total / limit));
  const from = total === 0 ? 0 : offset + 1;
  const to = Math.min(offset + limit, total);
  const windowPages: number[] = [];
  const start = Math.max(1, Math.min(page - 2, pages - 4));
  for (let p = start; p <= Math.min(pages, start + 4); p++) windowPages.push(p);
  return (
    <div className="pager">
      <span className="pager-info">
        Showing data {from} to {to} of {total.toLocaleString()} entries
      </span>
      <button
        type="button"
        className="pager-btn"
        aria-label="Previous page"
        disabled={offset <= 0}
        onClick={() => onChange(offset - limit)}
      >
        <IconChevronLeft size={15} />
      </button>
      {windowPages.map((p) => (
        <button
          key={p}
          type="button"
          className={`pager-btn${p === page ? " current" : ""}`}
          aria-label={`Page ${p}`}
          aria-current={p === page ? "page" : undefined}
          onClick={() => onChange((p - 1) * limit)}
        >
          {p}
        </button>
      ))}
      {pages > start + 4 && <span className="pager-ellipsis">…</span>}
      <button
        type="button"
        className="pager-btn"
        aria-label="Next page"
        disabled={offset + limit >= total}
        onClick={() => onChange(offset + limit)}
      >
        <IconChevronRight size={15} />
      </button>
    </div>
  );
}

export function Modal({ title, onClose, children }: { title: string; onClose: () => void; children: ReactNode }) {
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("keydown", handler);
    return () => document.removeEventListener("keydown", handler);
  }, [onClose]);
  return (
    <div className="modal-backdrop" role="presentation" onClick={onClose}>
      <div
        className="modal"
        role="dialog"
        aria-modal="true"
        aria-label={title}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="modal-header">
          <h2>{title}</h2>
          <button type="button" className="btn btn-ghost" onClick={onClose} aria-label="Close dialog">
            ×
          </button>
        </div>
        {children}
      </div>
    </div>
  );
}

export function Field({ label, children }: { label: string; children: ReactNode }) {
  return (
    <label className="field">
      <span>{label}</span>
      {children}
    </label>
  );
}

const NAV: { to: string; label: string; end: boolean; Icon: ComponentType<{ size?: number }> }[] = [
  { to: "/", label: "Overview", end: true, Icon: IconDashboard },
  { to: "/definitions", label: "Workflow definitions", end: false, Icon: IconWorkflow },
  { to: "/runs", label: "Runs", end: false, Icon: IconPlay },
  { to: "/schedules", label: "Schedules", end: false, Icon: IconClock },
  { to: "/approvals", label: "Approvals", end: false, Icon: IconCheck },
  { to: "/workers", label: "Workers", end: false, Icon: IconMonitor },
  { to: "/queue", label: "Queues & retries", end: false, Icon: IconLayers },
  { to: "/dead-letter", label: "Dead letter", end: false, Icon: IconAlert },
  { to: "/credentials", label: "Credentials", end: false, Icon: IconKey },
  { to: "/health", label: "System health", end: false, Icon: IconPulse },
  { to: "/settings", label: "Settings", end: false, Icon: IconSettings },
];

export function Layout() {
  const { me, logout } = useAuth();
  const navigate = useNavigate();
  const stored = (() => {
    try {
      return localStorage.getItem("latch_theme");
    } catch {
      return null;
    }
  })();
  const [theme, setTheme] = useState<string>(stored === "dark" ? "dark" : "light");
  const [queue, setQueue] = useState<QueueHealth | null>(null);
  const [pendingCount, setPendingCount] = useState(0);
  const [search, setSearch] = useState("");

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem("latch_theme", theme);
    } catch {
      /* ignore */
    }
  }, [theme]);

  useEffect(() => {
    let alive = true;
    const load = () => {
      api.queueHealth().then((q) => { if (alive) setQueue(q); }).catch(() => undefined);
      api.pendingSignals(1, 0).then((p) => { if (alive) setPendingCount(p.total); }).catch(() => undefined);
    };
    load();
    const id = setInterval(load, 15000);
    return () => { alive = false; clearInterval(id); };
  }, []);

  const onLogout = async () => {
    await logout();
    navigate("/login");
  };

  const onSearch = (e: FormEvent) => {
    e.preventDefault();
    const q = search.trim();
    navigate(q ? `/runs?workflow=${encodeURIComponent(q)}` : "/runs");
  };

  const greetingName = me?.tenant.name ?? me?.user.email?.split("@")[0] ?? "";
  const initials = (me?.tenant.name ?? "L").split(/\s+/).map((w) => w[0]).slice(0, 2).join("").toUpperCase();

  return (
    <div className="shell">
      <a className="skip-link" href="#main">
        Skip to content
      </a>
      <aside className="sidebar">
        <div className="brand">
          <IconLogo size={27} />
          <span className="brand-name">Latch</span>
          <span className="brand-version">v1.0</span>
        </div>
        <nav aria-label="Primary">
          {NAV.map(({ to, label, end, Icon }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) => `nav-link${isActive ? " active" : ""}`}
            >
              <span className="nav-icon"><Icon size={19} /></span>
              <span>{label}</span>
              {label === "Approvals" && pendingCount > 0 && (
                <span className="nav-count" aria-label={`${pendingCount} awaiting approval`}>{pendingCount}</span>
              )}
              <span className="nav-chevron"><IconChevronRight size={15} /></span>
            </NavLink>
          ))}
          {me?.user.is_platform_admin && (
            <NavLink
              to="/platform"
              className={({ isActive }) => `nav-link${isActive ? " active" : ""}`}
            >
              <span className="nav-icon"><IconSettings size={19} /></span>
              <span>Platform tenants</span>
              <span className="nav-chevron"><IconChevronRight size={15} /></span>
            </NavLink>
          )}
        </nav>

        <div className="sidebar-card">
          <div className="sidebar-card-title">Queue health</div>
          <div className="sidebar-card-sub">
            {queue
              ? `${queue.ready} ready · ${queue.running} running · ${queue.dead_letter} dead-letter`
              : "Loading live queue counts…"}
          </div>
          <Link to="/queue" className="sidebar-card-btn">View queue</Link>
        </div>

        <div className="profile">
          <span className="avatar" aria-hidden="true">{initials}</span>
          <span>
            <span className="profile-name">{me?.tenant.name ?? ""}</span>
            <br />
            <span className="profile-role">{me?.user.role ?? ""} · {me?.tenant.slug ?? ""}</span>
          </span>
          <button
            type="button"
            className="profile-signout"
            onClick={() => void onLogout()}
            aria-label="Sign out"
            title="Sign out"
          >
            <IconLogout size={18} />
          </button>
        </div>
        <div className="theme-row">
          <button
            type="button"
            className="theme-btn"
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            aria-label={`Switch to ${theme === "dark" ? "light" : "dark"} theme`}
          >
            {theme === "dark" ? <IconSun size={15} /> : <IconMoon size={15} />}
            {theme === "dark" ? "Light" : "Dark"}
          </button>
        </div>
      </aside>
      <main id="main" className="main" tabIndex={-1}>
        <div className="topbar">
          <p className="greeting">Hello, {greetingName}</p>
          <form className="topbar-search" onSubmit={onSearch} role="search">
            <IconSearch size={16} />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search workflows…"
              aria-label="Search workflows"
            />
          </form>
          <button
            type="button"
            className="topbar-icon-btn"
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            aria-label={`Switch to ${theme === "dark" ? "light" : "dark"} theme`}
          >
            {theme === "dark" ? <IconSun size={17} /> : <IconMoon size={17} />}
          </button>
        </div>
        <Outlet />
      </main>
    </div>
  );
}

export function ConfirmButton({
  label,
  confirmLabel,
  onConfirm,
  className = "btn btn-danger",
}: {
  label: string;
  confirmLabel: string;
  onConfirm: () => void;
  className?: string;
}) {
  const [confirming, setConfirming] = useState(false);
  if (!confirming) {
    return (
      <button type="button" className={className} onClick={() => setConfirming(true)}>
        {label}
      </button>
    );
  }
  return (
    <span className="confirm-inline">
      <button type="button" className={className} onClick={onConfirm}>
        {confirmLabel}
      </button>
      <button type="button" className="btn btn-ghost" onClick={() => setConfirming(false)}>
        Cancel
      </button>
    </span>
  );
}

export interface Tenant {
  id: string;
  name: string;
  slug: string;
  created_at: string | null;
}

export interface User {
  id: string;
  tenant_id: string;
  email: string;
  role: "admin" | "operator" | "viewer";
  is_active?: boolean;
  is_platform_admin?: boolean;
  created_at?: string | null;
}

export interface Me {
  tenant: Tenant;
  user: User;
  via?: string;
}

export interface Paged<T> {
  items: T[];
  total: number;
  limit: number;
  offset: number;
}

export interface ActivitySpec {
  id: string;
  type: string;
  depends_on?: string[];
  input?: Record<string, unknown>;
  timeout_seconds?: number;
  max_attempts?: number;
  retry?: Record<string, unknown>;
}

export interface Definition {
  id: string;
  tenant_id: string;
  workflow_id: string;
  version: number;
  name: string;
  description: string | null;
  timeout_seconds: number | null;
  definition: { activities: ActivitySpec[]; [k: string]: unknown };
  hash: string;
  activity_count: number;
  created_at: string | null;
}

export interface Activity {
  id: string;
  activity_id: string;
  type: string;
  status: string;
  attempt: number;
  max_attempts: number;
  depends_on: string[];
  input: Record<string, unknown>;
  output: Record<string, unknown> | null;
  error: string | null;
  error_code: string | null;
  worker_id: string | null;
  fencing_token: number;
  next_attempt_at: string | null;
  lease_expires_at: string | null;
  created_at: string | null;
  updated_at: string | null;
  started_at: string | null;
  finished_at: string | null;
  run_id?: string;
  workflow_id?: string | null;
  signal?: string | null;
  signal_deadline_at?: string | null;
}

export interface Run {
  id: string;
  tenant_id: string;
  definition_id: string;
  workflow_id: string;
  version: number;
  status: string;
  input: Record<string, unknown>;
  output: Record<string, unknown> | null;
  error: string | null;
  idempotency_key: string | null;
  cancel_requested: boolean;
  deadline_at: string | null;
  created_at: string | null;
  started_at: string | null;
  finished_at: string | null;
  updated_at: string | null;
  activities?: Activity[];
  activity_count?: number;
}

export interface RunEvent {
  id: number;
  run_id: string;
  activity_id: string | null;
  type: string;
  from_status: string | null;
  to_status: string | null;
  actor: string;
  worker_id: string | null;
  message: string | null;
  payload: Record<string, unknown>;
  created_at: string | null;
}

export interface Worker {
  worker_id: string;
  tenant_id: string | null;
  host: string;
  pid: number;
  concurrency: number;
  status: string;
  metadata: Record<string, unknown>;
  last_heartbeat_at: string | null;
  started_at: string | null;
  heartbeat_age_seconds: number | null;
}

export interface QueueHealth {
  counts: Record<string, number>;
  dead_letter: number;
  retrying: number;
  running: number;
  ready: number;
  oldest_ready_at: string | null;
  tenants: { tenant_id: string; ready: number; running: number; dead_letter: number }[];
}

export interface Usage {
  tenant: Tenant;
  definitions: number;
  runs_by_status: Record<string, number>;
  workers_active: number;
  api_keys_active: number;
  dead_letter: number;
  quotas?: {
    max_runs_per_day: number;
    max_active_runs: number;
    runs_today: number;
    active_runs: number;
  };
}

export interface ApiKey {
  id: string;
  name: string;
  prefix: string;
  role: string;
  created_at: string | null;
  last_used_at: string | null;
  expires_at: string | null;
  revoked_at: string | null;
  revoked: boolean;
  api_key?: string;
}

export interface TenantSummary {
  id: string;
  name: string;
  slug: string;
  created_at: string | null;
  suspended: boolean;
  suspended_at: string | null;
  max_runs_per_day: number;
  max_active_runs: number;
  user_count: number;
  run_count: number;
}

export interface NotificationChannel {
  id: string;
  tenant_id: string;
  name: string;
  kind: string;
  target: string;
  events: string[];
  enabled: boolean;
  has_secret: boolean;
  created_at: string | null;
}

export interface Schedule {
  id: string;
  tenant_id: string;
  workflow_id: string;
  version: number | null;
  cron: string;
  input: Record<string, unknown>;
  enabled: boolean;
  next_run_at: string | null;
  last_run_at: string | null;
  last_run_id: string | null;
  last_error: string | null;
  created_at: string | null;
  updated_at: string | null;
}

export interface OutboxRow {
  id: string;
  aggregate_type: string;
  aggregate_id: string;
  event_type: string;
  payload: Record<string, unknown>;
  status: string;
  attempts: number;
  created_at: string | null;
  published_at: string | null;
}

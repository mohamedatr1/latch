"""HTTP API: authenticated, tenant-scoped, consistent error envelope."""

from __future__ import annotations

import asyncio
import hashlib
import secrets
import time
import uuid
from collections import defaultdict, deque
from datetime import UTC, datetime, timedelta
from typing import Any

from fastapi import Depends, FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse, RedirectResponse
from pydantic import BaseModel, Field
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

from latch.cron import CronSchedule

try:  # OpenTelemetry is optional; no-op tracer when not configured.
    from opentelemetry import trace as _otel_trace  # type: ignore

    tracer = _otel_trace.get_tracer("latch")
except Exception:  # pragma: no cover
    tracer = None  # type: ignore

from latch import engine
from latch.config import Settings, get_settings
from latch.db import get_engine, get_session_factory
from latch.domain import (
    InvalidTransition,
    ValidationFailed,
    validate_definition,
)
from latch.models import (
    ActivityRun,
    ApiKey,
    ExecutionEvent,
    MfaTicket,
    NotificationChannel,
    OidcState,
    OutboxEvent,
    Schedule,
    Tenant,
    User,
    UserTotp,
    Worker,
    WorkflowDefinition,
    WorkflowRun,
)
from latch.models import (
    Session as DbSession,
)
from latch.observability import (
    configure_logging,
    configure_tracing,
    correlation_id_var,
    get_logger,
    log_event,
    new_correlation_id,
)
from latch.security import (
    Principal,
    hash_password,
    hash_secret,
    new_api_key,
    new_session_token,
    verify_password,
)
from latch.totp import decrypt_secret, encrypt_secret, generate_secret, otpauth_uri
from latch.totp import verify as totp_verify

logger = get_logger("api")
ROLES = ("admin", "operator", "viewer")


class ApiError(Exception):
    def __init__(self, status: int, code: str, message: str, details: Any = None):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.details = details


def _err(status: int, code: str, message: str, details: Any = None) -> ApiError:
    return ApiError(status, code, message, details)


# ---------------------------------------------------------------------------
# Serializers
# ---------------------------------------------------------------------------


def _iso(dt: datetime | None) -> str | None:
    return dt.isoformat() if dt else None


def tenant_out(t: Tenant) -> dict:
    return {"id": str(t.id), "name": t.name, "slug": t.slug, "created_at": _iso(t.created_at)}


def user_out(u: User) -> dict:
    return {
        "id": str(u.id),
        "tenant_id": str(u.tenant_id),
        "email": u.email,
        "role": u.role,
        "is_active": u.is_active,
        "is_platform_admin": bool(getattr(u, "is_platform_admin", False)),
        "created_at": _iso(u.created_at),
    }


def definition_out(d: WorkflowDefinition) -> dict:
    acts = d.definition.get("activities", [])
    return {
        "id": str(d.id),
        "tenant_id": str(d.tenant_id),
        "workflow_id": d.workflow_id,
        "version": d.version,
        "name": d.name,
        "description": d.description,
        "timeout_seconds": d.timeout_seconds,
        "definition": d.definition,
        "hash": d.definition_hash,
        "activity_count": len(acts),
        "created_at": _iso(d.created_at),
    }


def activity_out(a: ActivityRun) -> dict:
    return {
        "id": str(a.id),
        "activity_id": a.activity_id,
        "type": a.activity_type,
        "status": a.status,
        "attempt": a.attempt,
        "max_attempts": a.max_attempts,
        "depends_on": a.depends_on,
        "input": a.input,
        "output": a.output,
        "error": a.error,
        "error_code": a.error_code,
        "worker_id": a.worker_id,
        "fencing_token": a.fencing_token,
        "timeout_seconds": a.timeout_seconds,
        "next_attempt_at": _iso(a.next_attempt_at),
        "lease_expires_at": _iso(a.lease_expires_at),
        "created_at": _iso(a.created_at),
        "updated_at": _iso(a.updated_at),
        "started_at": _iso(a.started_at),
        "finished_at": _iso(a.finished_at),
    }


def run_out(r: WorkflowRun, activities: list[ActivityRun] | None = None) -> dict:
    out = {
        "id": str(r.id),
        "tenant_id": str(r.tenant_id),
        "definition_id": str(r.definition_id),
        "workflow_id": r.workflow_id,
        "version": r.version,
        "status": r.status,
        "input": r.input,
        "output": r.output,
        "error": r.error,
        "idempotency_key": r.idempotency_key,
        "cancel_requested": r.cancel_requested,
        "deadline_at": _iso(r.deadline_at),
        "created_at": _iso(r.created_at),
        "started_at": _iso(r.started_at),
        "finished_at": _iso(r.finished_at),
        "updated_at": _iso(r.updated_at),
    }
    if activities is not None:
        out["activities"] = [activity_out(a) for a in activities]
        out["activity_count"] = len(activities)
    return out


def event_out(e: ExecutionEvent) -> dict:
    return {
        "id": e.id,
        "tenant_id": str(e.tenant_id),
        "run_id": str(e.run_id),
        "activity_id": e.activity_id,
        "type": e.event_type,
        "from_status": e.from_status,
        "to_status": e.to_status,
        "actor": e.actor,
        "worker_id": e.worker_id,
        "message": e.message,
        "payload": e.payload,
        "created_at": _iso(e.created_at),
    }


def worker_out(w: Worker, stale_seconds: int) -> dict:
    heartbeat_age = None
    effective = w.status
    if w.last_heartbeat_at is not None:
        now = datetime.now(UTC)
        hb = w.last_heartbeat_at
        if hb.tzinfo is None:
            hb = hb.replace(tzinfo=UTC)
        heartbeat_age = (now - hb).total_seconds()
        if heartbeat_age > stale_seconds:
            effective = "stale"
    return {
        "worker_id": w.worker_id,
        "tenant_id": str(w.tenant_id) if w.tenant_id else None,
        "host": w.host,
        "pid": w.pid,
        "concurrency": w.concurrency,
        "status": effective,
        "metadata": w.worker_metadata,
        "last_heartbeat_at": _iso(w.last_heartbeat_at),
        "started_at": _iso(w.started_at),
        "heartbeat_age_seconds": heartbeat_age,
    }


def key_out(k: ApiKey) -> dict:
    return {
        "id": str(k.id),
        "name": k.name,
        "prefix": k.prefix,
        "role": k.role,
        "created_at": _iso(k.created_at),
        "last_used_at": _iso(k.last_used_at),
        "expires_at": _iso(k.expires_at),
        "revoked_at": _iso(k.revoked_at),
        "revoked": k.revoked_at is not None,
    }


def outbox_out(o: OutboxEvent) -> dict:
    return {
        "id": str(o.id),
        "tenant_id": str(o.tenant_id),
        "aggregate_type": o.aggregate_type,
        "aggregate_id": o.aggregate_id,
        "event_type": o.event_type,
        "payload": o.payload,
        "status": o.status,
        "attempts": o.attempts,
        "next_attempt_at": _iso(o.next_attempt_at),
        "last_error": o.last_error,
        "created_at": _iso(o.created_at),
        "published_at": _iso(o.published_at),
    }


def schedule_out(s: Schedule) -> dict:
    return {
        "id": str(s.id),
        "tenant_id": str(s.tenant_id),
        "workflow_id": s.workflow_id,
        "version": s.version,
        "cron": s.cron_expression,
        "input": s.input,
        "enabled": s.enabled,
        "next_run_at": _iso(s.next_run_at),
        "last_run_at": _iso(s.last_run_at),
        "last_run_id": str(s.last_run_id) if s.last_run_id else None,
        "last_error": s.last_error,
        "created_at": _iso(s.created_at),
        "updated_at": _iso(s.updated_at),
    }


def paginate(items: list, total: int, limit: int, offset: int) -> dict:
    return {"items": items, "total": total, "limit": limit, "offset": offset}


# ---------------------------------------------------------------------------
# Request schemas
# ---------------------------------------------------------------------------


class BootstrapIn(BaseModel):
    tenant_name: str = Field(min_length=1, max_length=200)
    tenant_slug: str = Field(min_length=1, max_length=80, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    admin_email: str = Field(min_length=3, max_length=320)
    password: str = Field(min_length=8, max_length=256)


class LoginIn(BaseModel):
    tenant_slug: str
    email: str
    password: str


class UserIn(BaseModel):
    email: str = Field(min_length=3, max_length=320)
    password: str = Field(min_length=8, max_length=256)
    role: str = "viewer"


class ApiKeyIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    role: str = "operator"
    expires_days: int | None = Field(default=None, ge=1, le=3650)


class RetryIn(BaseModel):
    initial_delay_seconds: float | None = None
    max_delay_seconds: float | None = None
    multiplier: float | None = None
    jitter: float | None = None


class ActivityIn(BaseModel):
    id: str
    type: str
    depends_on: list[str] = []
    input: dict[str, Any] = {}
    timeout_seconds: int = 60
    max_attempts: int = 3
    retry: RetryIn | None = None


class DefinitionIn(BaseModel):
    workflow_id: str
    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    timeout_seconds: int | None = None
    activities: list[ActivityIn]


class StartRunIn(BaseModel):
    workflow_id: str
    version: int | None = None
    input: dict[str, Any] = {}
    idempotency_key: str | None = None


class ChangePasswordIn(BaseModel):
    current_password: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=8, max_length=256)


class ScheduleIn(BaseModel):
    workflow_id: str
    version: int | None = None
    cron: str = Field(min_length=9, max_length=120)
    input: dict[str, Any] = {}


class SchedulePatchIn(BaseModel):
    enabled: bool


class SignalIn(BaseModel):
    signal: str | None = None
    payload: dict[str, Any] = {}


class RetentionIn(BaseModel):
    days: int = Field(ge=1, le=3650)


class QuotasIn(BaseModel):
    max_runs_per_day: int | None = Field(default=None, ge=0, le=1_000_000)
    max_active_runs: int | None = Field(default=None, ge=0, le=1_000_000)


class RollbackIn(BaseModel):
    version: int = Field(ge=1)


class MfaCodeIn(BaseModel):
    code: str = Field(min_length=1, max_length=16)


class MfaVerifyIn(BaseModel):
    ticket: str = Field(min_length=1, max_length=256)
    code: str = Field(min_length=1, max_length=16)


class MfaDisableIn(BaseModel):
    password: str = Field(min_length=1, max_length=256)


class PlatformTenantIn(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    slug: str = Field(min_length=1, max_length=80, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    admin_email: str = Field(min_length=3, max_length=320)
    admin_password: str = Field(min_length=8, max_length=256)


class PlatformPatchIn(BaseModel):
    suspended: bool


class NotificationIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    kind: str = Field(pattern=r"^(webhook|slack|email)$")
    target: str = Field(min_length=3, max_length=500)
    secret: str | None = Field(default=None, max_length=500)
    events: list[str] = []


class SignalDeliverIn(BaseModel):
    payload: dict[str, Any] = {}


# ---------------------------------------------------------------------------
# App factory
# ---------------------------------------------------------------------------


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    configure_logging(settings.log_level)
    configure_tracing("latch-api")
    app = FastAPI(title="Latch", version="1.0.0", description="Durable workflow execution engine")
    app.state.settings = settings
    buckets: dict[str, deque[float]] = defaultdict(deque)
    app.state.rate_buckets = buckets

    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(settings.cors_origins),
        allow_credentials=True,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=["Authorization", "Content-Type", "Idempotency-Key", "X-Correlation-ID"],
    )

    # -- middleware ------------------------------------------------------
    def _db_rate_limited(bucket_key: str) -> bool:
        """Atomic fixed-window counter in PostgreSQL (multi-instance safe)."""
        session = get_session_factory()()
        try:
            window = datetime.now(UTC).replace(second=0, microsecond=0)
            key = hashlib.sha256(bucket_key.encode()).hexdigest()[:32]
            count = session.execute(
                text(
                    "INSERT INTO rate_limit_buckets (bucket_key, window_start, count) "
                    "VALUES (:k, :w, 1) "
                    "ON CONFLICT (bucket_key, window_start) "
                    "DO UPDATE SET count = rate_limit_buckets.count + 1 "
                    "RETURNING count"
                ),
                {"k": key, "w": window},
            ).scalar_one()
            session.execute(
                text("DELETE FROM rate_limit_buckets WHERE window_start < :old"),
                {"old": window - timedelta(hours=1)},
            )
            session.commit()
            return int(count) > settings.rate_limit_per_minute
        except Exception as exc:  # fail open: limiter outage must not take the API down
            session.rollback()
            log_event(logger, 30, "rate_limit_db_failed", error=str(exc))
            return False
        finally:
            session.close()

    @app.middleware("http")
    async def observe(request: Request, call_next):
        cid = request.headers.get("X-Correlation-ID") or new_correlation_id()
        correlation_id_var.set(cid)
        # Per-IP fixed-window rate limit. Default backend is the database
        # (shared across API replicas); "memory" keeps the old in-process mode.
        bucket_key = request.client.host if request.client else "unknown"
        limit = settings.rate_limit_per_minute
        if settings.rate_limit_backend == "database":
            limited = await asyncio.to_thread(_db_rate_limited, bucket_key)
        else:
            bucket = app.state.rate_buckets[bucket_key]
            now = time.monotonic()
            while bucket and now - bucket[0] > 60:
                bucket.popleft()
            limited = len(bucket) >= limit
            bucket.append(now)
        if limited:
            resp = JSONResponse(
                status_code=429,
                content={
                    "error": {
                        "code": "RATE_LIMITED",
                        "message": "too many requests",
                        "details": None,
                        "correlation_id": cid,
                    }
                },
            )
            resp.headers["X-Correlation-ID"] = cid
            return resp
        span_cm = tracer.start_as_current_span("http.request") if tracer else None
        if span_cm is not None:
            with span_cm:
                response = await call_next(request)
        else:
            response = await call_next(request)
        response.headers["X-Correlation-ID"] = cid
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        return response

    # -- error handling ----------------------------------------------------
    def error_body(code: str, message: str, details: Any = None) -> dict:
        return {
            "error": {
                "code": code,
                "message": message,
                "details": details,
                "correlation_id": correlation_id_var.get(),
            }
        }

    @app.exception_handler(ApiError)
    async def handle_api_error(_req: Request, exc: ApiError) -> JSONResponse:
        return JSONResponse(status_code=exc.status, content=error_body(exc.code, exc.message, exc.details))

    @app.exception_handler(ValidationFailed)
    async def handle_validation(_req: Request, exc: ValidationFailed) -> JSONResponse:
        return JSONResponse(status_code=422, content=error_body("VALIDATION_ERROR", str(exc), exc.details))

    @app.exception_handler(RequestValidationError)
    async def handle_pydantic(_req: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=422, content=error_body("VALIDATION_ERROR", "request validation failed", exc.errors())
        )

    @app.exception_handler(InvalidTransition)
    async def handle_transition(_req: Request, exc: InvalidTransition) -> JSONResponse:
        return JSONResponse(status_code=409, content=error_body("INVALID_TRANSITION", str(exc)))

    @app.exception_handler(StarletteHTTPException)
    async def handle_starlette(_req: Request, exc: StarletteHTTPException) -> JSONResponse:
        code = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}.get(exc.status_code, "HTTP_ERROR")
        return JSONResponse(status_code=exc.status_code, content=error_body(code, str(exc.detail)))

    @app.exception_handler(Exception)
    async def handle_unexpected(_req: Request, exc: Exception) -> JSONResponse:
        log_event(logger, 40, "api.unhandled_error", error=str(exc))
        return JSONResponse(status_code=500, content=error_body("INTERNAL_ERROR", "internal server error"))

    # -- dependencies --------------------------------------------------------
    def get_db():
        session = get_session_factory()()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def principal(request: Request, db: Session = Depends(get_db)) -> Principal:
        auth = request.headers.get("Authorization", "")
        if not auth.lower().startswith("bearer "):
            raise _err(401, "UNAUTHENTICATED", "missing bearer token")
        token = auth[7:].strip()
        if not token:
            raise _err(401, "UNAUTHENTICATED", "empty bearer token")
        token_hash = hash_secret(token)
        if token.startswith("latch_") and not token.startswith("latch_sess_"):
            key = db.execute(select(ApiKey).where(ApiKey.key_hash == token_hash)).scalar_one_or_none()
            if key is None or key.revoked_at is not None:
                raise _err(401, "UNAUTHENTICATED", "invalid or revoked API key")
            if key.expires_at is not None and key.expires_at <= datetime.now(UTC):
                raise _err(401, "UNAUTHENTICATED", "API key expired")
            tenant = db.get(Tenant, key.tenant_id)
            if tenant is None:
                raise _err(401, "UNAUTHENTICATED", "tenant not found")
            if tenant.suspended_at is not None:
                raise _err(401, "UNAUTHENTICATED", "tenant is suspended")
            key.last_used_at = datetime.now(UTC)
            db.flush()
            return Principal(
                tenant_id=key.tenant_id, tenant_slug=tenant.slug, role=key.role, api_key_id=key.id
            )
        session_row = db.execute(
            select(DbSession).where(DbSession.token_hash == token_hash)
        ).scalar_one_or_none()
        if session_row is None or session_row.revoked_at is not None:
            raise _err(401, "UNAUTHENTICATED", "invalid or revoked session")
        if session_row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "session expired")
        user = db.get(User, session_row.user_id)
        tenant = db.get(Tenant, session_row.tenant_id)
        if user is None or tenant is None or not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        if tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "tenant is suspended")
        return Principal(
            tenant_id=user.tenant_id,
            tenant_slug=tenant.slug,
            role=user.role,
            user_id=user.id,
            user_email=user.email,
            session_id=session_row.id,
            is_platform_admin=bool(getattr(user, "is_platform_admin", False)),
        )

    def require_platform(p: Principal = Depends(principal)) -> Principal:
        if not p.is_platform_admin:
            raise _err(403, "FORBIDDEN", "platform admin role required")
        return p

    def require_operator(p: Principal = Depends(principal)) -> Principal:
        if not p.can_operate:
            raise _err(403, "FORBIDDEN", "role does not permit this operation")
        return p

    def require_admin(p: Principal = Depends(principal)) -> Principal:
        if not p.is_admin:
            raise _err(403, "FORBIDDEN", "admin role required")
        return p

    def _new_session(db: Session, tenant_id: uuid.UUID, user_id: uuid.UUID) -> str:
        token = new_session_token()
        db.add(
            DbSession(
                tenant_id=tenant_id,
                user_id=user_id,
                token_hash=hash_secret(token),
                expires_at=datetime.now(UTC) + timedelta(days=settings.session_ttl_days),
            )
        )
        return token

    def _get_tenant_run(db: Session, p: Principal, run_id: str) -> WorkflowRun:
        try:
            rid = uuid.UUID(run_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "run not found") from None
        run = db.get(WorkflowRun, rid)
        if run is None or run.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "run not found")
        return run

    def _activities_for(db: Session, run_id: uuid.UUID) -> list[ActivityRun]:
        return list(
            db.execute(
                select(ActivityRun).where(ActivityRun.run_id == run_id).order_by(ActivityRun.created_at)
            ).scalars()
        )

    # -- health ---------------------------------------------------------------
    @app.get("/health/live")
    def live():
        return {"status": "ok"}

    @app.get("/health/ready")
    def ready():
        try:
            session = get_session_factory()()
            try:
                session.execute(select(func.now())).scalar_one()
            finally:
                session.close()
            return {"status": "ok", "database": "ok"}
        except Exception as exc:
            return JSONResponse(
                status_code=503, content={"status": "not_ready", "database": "error", "detail": str(exc)}
            )

    # -- auth -------------------------------------------------------------------
    @app.post("/api/v1/auth/bootstrap", status_code=201)
    def bootstrap(body: BootstrapIn, db: Session = Depends(get_db)):
        existing = db.execute(select(func.count()).select_from(Tenant)).scalar_one()
        if existing:
            raise _err(409, "BOOTSTRAP_CLOSED", "bootstrap is closed: a tenant already exists")
        if "@" not in body.admin_email:
            raise _err(422, "VALIDATION_ERROR", "admin_email must be an email address")
        tenant = Tenant(name=body.tenant_name, slug=body.tenant_slug)
        db.add(tenant)
        db.flush()
        user = User(
            tenant_id=tenant.id,
            email=body.admin_email,
            password_hash=hash_password(body.password),
            role="admin",
            is_platform_admin=True,  # first admin administers the platform
        )
        db.add(user)
        db.flush()
        token = _new_session(db, tenant.id, user.id)
        return {
            "tenant": tenant_out(tenant),
            "user": user_out(user),
            "access_token": token,
            "token_type": "bearer",
        }

    @app.post("/api/v1/auth/login")
    def login(body: LoginIn, db: Session = Depends(get_db)):
        tenant = db.execute(select(Tenant).where(Tenant.slug == body.tenant_slug)).scalar_one_or_none()
        user = None
        if tenant is not None:
            user = db.execute(
                select(User).where(User.tenant_id == tenant.id, User.email == body.email)
            ).scalar_one_or_none()
        if user is None or not user.is_active or not verify_password(body.password, user.password_hash):
            raise _err(401, "UNAUTHENTICATED", "invalid credentials")
        assert tenant is not None and user is not None
        if tenant.suspended_at is not None:
            raise _err(403, "TENANT_SUSPENDED", "this tenant is suspended; contact your administrator")
        totp_row = db.get(UserTotp, user.id)
        if totp_row is not None and totp_row.enabled:
            ticket = secrets.token_urlsafe(32)
            db.add(
                MfaTicket(
                    token_hash=hash_secret(ticket),
                    user_id=user.id,
                    expires_at=datetime.now(UTC) + timedelta(minutes=5),
                )
            )
            db.flush()
            return {"mfa_required": True, "mfa_ticket": ticket}
        token = _new_session(db, tenant.id, user.id)
        return {
            "tenant": tenant_out(tenant),
            "user": user_out(user),
            "access_token": token,
            "token_type": "bearer",
        }

    @app.post("/api/v1/auth/logout", status_code=204)
    def logout(request: Request, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.session_id is not None:
            row = db.get(DbSession, p.session_id)
            if row is not None:
                row.revoked_at = datetime.now(UTC)
                db.flush()
        return JSONResponse(status_code=204, content=None)

    @app.post("/api/v1/auth/change-password")
    def change_password(
        body: ChangePasswordIn, p: Principal = Depends(principal), db: Session = Depends(get_db)
    ):
        """Change the caller's password (session users only; API keys have none).
        Other sessions of this user are revoked so a leaked token dies with the change."""
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "password change requires a user session, not an API key")
        user = db.get(User, p.user_id)
        if user is None or not verify_password(body.current_password, user.password_hash):
            raise _err(401, "UNAUTHENTICATED", "current password is incorrect")
        user.password_hash = hash_password(body.new_password)
        db.flush()
        others = list(
            db.execute(
                select(DbSession).where(
                    DbSession.user_id == user.id,
                    DbSession.id != p.session_id,
                    DbSession.revoked_at.is_(None),
                )
            ).scalars()
        )
        for row in others:
            row.revoked_at = datetime.now(UTC)
        db.flush()
        return {"ok": True}

    # -- MFA (TOTP) ---------------------------------------------------------
    def _require_mfa_configured() -> None:
        from latch.totp import encryption_key

        if encryption_key() is None:
            raise _err(503, "MFA_NOT_CONFIGURED", "set LATCH_TOTP_ENCRYPTION_KEY to enable MFA")

    @app.post("/api/v1/auth/mfa/setup")
    def mfa_setup(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        """Start MFA enrollment: returns the shared secret + otpauth URI.
        MFA becomes active only after /mfa/confirm succeeds."""
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "MFA requires a user session")
        _require_mfa_configured()
        secret = generate_secret()
        row = db.get(UserTotp, p.user_id)
        if row is None:
            row = UserTotp(user_id=p.user_id, secret_encrypted=encrypt_secret(secret), enabled=False)
            db.add(row)
        else:
            row.secret_encrypted = encrypt_secret(secret)
            row.enabled = False
            row.confirmed_at = None
        db.flush()
        return {
            "secret": secret,
            "otpauth_uri": otpauth_uri(secret, p.user_email or str(p.user_id)),
        }

    @app.post("/api/v1/auth/mfa/confirm")
    def mfa_confirm(body: MfaCodeIn, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "MFA requires a user session")
        _require_mfa_configured()
        row = db.get(UserTotp, p.user_id)
        if row is None:
            raise _err(409, "MFA_NOT_SETUP", "call /auth/mfa/setup first")
        if not totp_verify(decrypt_secret(row.secret_encrypted), body.code):
            raise _err(401, "UNAUTHENTICATED", "invalid verification code")
        row.enabled = True
        row.confirmed_at = datetime.now(UTC)
        db.flush()
        return {"ok": True, "enabled": True}

    @app.post("/api/v1/auth/mfa/disable")
    def mfa_disable(body: MfaDisableIn, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.user_id is None:
            raise _err(403, "FORBIDDEN", "MFA requires a user session")
        user = db.get(User, p.user_id)
        if user is None or not verify_password(body.password, user.password_hash):
            raise _err(401, "UNAUTHENTICATED", "password is incorrect")
        row = db.get(UserTotp, p.user_id)
        if row is not None:
            db.delete(row)
            db.flush()
        return {"ok": True, "enabled": False}

    @app.post("/api/v1/auth/mfa/verify")
    def mfa_verify(body: MfaVerifyIn, db: Session = Depends(get_db)):
        """Second factor: exchange a login ticket + TOTP code for a session."""
        ticket_row = db.get(MfaTicket, hash_secret(body.ticket))
        if ticket_row is None or ticket_row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "invalid or expired MFA ticket")
        totp_row = db.get(UserTotp, ticket_row.user_id)
        if totp_row is None or not totp_row.enabled:
            raise _err(401, "UNAUTHENTICATED", "MFA is not enabled for this user")
        from latch.totp import encryption_key

        if encryption_key() is None:
            raise _err(503, "MFA_NOT_CONFIGURED", "set LATCH_TOTP_ENCRYPTION_KEY to enable MFA")
        if not totp_verify(decrypt_secret(totp_row.secret_encrypted), body.code):
            raise _err(401, "UNAUTHENTICATED", "invalid verification code")
        db.delete(ticket_row)
        user = db.get(User, ticket_row.user_id)
        tenant = db.get(Tenant, user.tenant_id) if user else None
        if user is None or tenant is None or not user.is_active or tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        db.flush()
        token = _new_session(db, tenant.id, user.id)
        return {
            "tenant": tenant_out(tenant),
            "user": user_out(user),
            "access_token": token,
            "token_type": "bearer",
        }

    # -- OIDC SSO -------------------------------------------------------------
    _oidc_discovery_cache: dict[str, Any] = {}

    def _oidc_configured() -> bool:
        return bool(settings.oidc_issuer_url and settings.oidc_client_id and settings.oidc_redirect_uri)

    def _oidc_discovery() -> dict[str, Any]:
        issuer = (settings.oidc_issuer_url or "").rstrip("/")
        if issuer not in _oidc_discovery_cache:
            import httpx as _httpx

            resp = _httpx.get(f"{issuer}/.well-known/openid-configuration", timeout=10)
            resp.raise_for_status()
            _oidc_discovery_cache[issuer] = resp.json()
        return _oidc_discovery_cache[issuer]

    @app.get("/api/v1/auth/oidc/configured")
    def oidc_configured():
        return {"enabled": _oidc_configured()}

    @app.get("/api/v1/auth/oidc/login")
    def oidc_login(tenant_slug: str = Query(...)):
        if not _oidc_configured():
            raise _err(503, "OIDC_NOT_CONFIGURED", "SSO is not configured on this deployment")
        discovery = _oidc_discovery()
        state = secrets.token_urlsafe(24)
        # get_db-style manual session: this handler has no db dependency by design.
        session = get_session_factory()()
        try:
            session.add(
                OidcState(
                    state=state,
                    tenant_slug=tenant_slug,
                    expires_at=datetime.now(UTC) + timedelta(minutes=10),
                )
            )
            session.commit()
        finally:
            session.close()
        from urllib.parse import urlencode

        params = urlencode(
            {
                "response_type": "code",
                "client_id": settings.oidc_client_id,
                "redirect_uri": settings.oidc_redirect_uri,
                "scope": "openid email profile",
                "state": state,
            }
        )
        return RedirectResponse(f"{discovery['authorization_endpoint']}?{params}", status_code=302)

    @app.get("/api/v1/auth/oidc/callback")
    def oidc_callback(code: str = Query(...), state: str = Query(...), db: Session = Depends(get_db)):
        if not _oidc_configured():
            raise _err(503, "OIDC_NOT_CONFIGURED", "SSO is not configured on this deployment")
        state_row = db.get(OidcState, state)
        if state_row is None or state_row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "invalid or expired SSO state")
        tenant_slug = state_row.tenant_slug
        db.delete(state_row)
        db.flush()
        import httpx as _httpx

        discovery = _oidc_discovery()
        token_resp = _httpx.post(
            discovery["token_endpoint"],
            data={
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": settings.oidc_redirect_uri,
                "client_id": settings.oidc_client_id,
                "client_secret": settings.oidc_client_secret or "",
            },
            timeout=15,
        )
        token_resp.raise_for_status()
        access_token = token_resp.json()["access_token"]
        userinfo_resp = _httpx.get(
            discovery["userinfo_endpoint"],
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=15,
        )
        userinfo_resp.raise_for_status()
        email = userinfo_resp.json().get("email")
        if not email:
            raise _err(401, "UNAUTHENTICATED", "identity provider returned no email")
        tenant = db.execute(select(Tenant).where(Tenant.slug == tenant_slug)).scalar_one_or_none()
        if tenant is None or tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "tenant not found or suspended")
        user = db.execute(
            select(User).where(User.tenant_id == tenant.id, User.email == email)
        ).scalar_one_or_none()
        if user is None:
            if not settings.oidc_auto_provision:
                raise _err(403, "FORBIDDEN", "no local user for this identity; ask an admin to create one")
            user = User(
                tenant_id=tenant.id,
                email=email,
                password_hash=hash_password(secrets.token_urlsafe(32)),
                role="viewer",
            )
            db.add(user)
            db.flush()
        if not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        token = _new_session(db, tenant.id, user.id)
        db.flush()
        return RedirectResponse(f"{settings.frontend_url}/auth/callback?token={token}", status_code=302)

    @app.get("/api/v1/me")
    def me(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        tenant = db.get(Tenant, p.tenant_id)
        user = db.get(User, p.user_id) if p.user_id else None
        return {
            "tenant": tenant_out(tenant) if tenant else None,
            "user": user_out(user)
            if user
            else {"id": None, "email": None, "role": p.role, "tenant_id": str(p.tenant_id)},
            "via": "api_key" if p.api_key_id else "session",
        }

    @app.post("/api/v1/users", status_code=201)
    def create_user(body: UserIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        if body.role not in ROLES:
            raise _err(422, "VALIDATION_ERROR", f"role must be one of {ROLES}")
        if "@" not in body.email:
            raise _err(422, "VALIDATION_ERROR", "email must be an email address")
        dup = db.execute(select(User).where(User.tenant_id == p.tenant_id, User.email == body.email)).first()
        if dup:
            raise _err(409, "CONFLICT", "user already exists in tenant")
        user = User(
            tenant_id=p.tenant_id,
            email=body.email,
            password_hash=hash_password(body.password),
            role=body.role,
        )
        db.add(user)
        db.flush()
        return user_out(user)

    @app.get("/api/v1/users")
    def list_users(
        p: Principal = Depends(require_admin),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        total = db.execute(
            select(func.count()).select_from(User).where(User.tenant_id == p.tenant_id)
        ).scalar_one()
        rows = list(
            db.execute(
                select(User)
                .where(User.tenant_id == p.tenant_id)
                .order_by(User.created_at)
                .limit(limit)
                .offset(offset)
            ).scalars()
        )
        return paginate([user_out(u) for u in rows], total, limit, offset)

    @app.post("/api/v1/api-keys", status_code=201)
    def create_key(body: ApiKeyIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        if body.role not in ROLES:
            raise _err(422, "VALIDATION_ERROR", f"role must be one of {ROLES}")
        plaintext, prefix, key_hash = new_api_key()
        expires = None
        if body.expires_days:
            expires = datetime.now(UTC) + timedelta(days=body.expires_days)
        row = ApiKey(
            tenant_id=p.tenant_id,
            name=body.name,
            key_hash=key_hash,
            prefix=prefix,
            role=body.role,
            created_by=p.user_id,
            expires_at=expires,
        )
        db.add(row)
        db.flush()
        return {**key_out(row), "api_key": plaintext}

    @app.get("/api/v1/api-keys")
    def list_keys(
        p: Principal = Depends(require_admin),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        total = db.execute(
            select(func.count()).select_from(ApiKey).where(ApiKey.tenant_id == p.tenant_id)
        ).scalar_one()
        rows = list(
            db.execute(
                select(ApiKey)
                .where(ApiKey.tenant_id == p.tenant_id)
                .order_by(ApiKey.created_at.desc())
                .limit(limit)
                .offset(offset)
            ).scalars()
        )
        return paginate([key_out(k) for k in rows], total, limit, offset)

    @app.delete("/api/v1/api-keys/{key_id}", status_code=204)
    def revoke_key(key_id: str, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        try:
            kid = uuid.UUID(key_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "api key not found") from None
        row = db.get(ApiKey, kid)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "api key not found")
        if row.revoked_at is None:
            row.revoked_at = datetime.now(UTC)
            db.flush()
        return JSONResponse(status_code=204, content=None)

    # -- workflow definitions -----------------------------------------------------
    @app.post("/api/v1/workflow-definitions", status_code=201)
    def create_definition(
        body: DefinitionIn, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        specs, timeout = validate_definition(
            body.workflow_id,
            [a.model_dump() for a in body.activities],
            body.timeout_seconds,
            settings.max_payload_bytes,
        )
        row = engine.create_definition(
            db,
            tenant_id=p.tenant_id,
            workflow_id=body.workflow_id,
            name=body.name,
            description=body.description,
            timeout_seconds=timeout,
            specs=specs,
            created_by=p.user_id,
        )
        db.flush()
        return definition_out(row)

    @app.get("/api/v1/workflow-definitions")
    def list_definitions(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        workflow_id: str | None = None,
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(WorkflowDefinition).where(WorkflowDefinition.tenant_id == p.tenant_id)
        if workflow_id:
            stmt = stmt.where(WorkflowDefinition.workflow_id == workflow_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(
                stmt.order_by(WorkflowDefinition.workflow_id, WorkflowDefinition.version.desc())
                .limit(limit)
                .offset(offset)
            ).scalars()
        )
        return paginate([definition_out(d) for d in rows], total, limit, offset)

    @app.get("/api/v1/workflow-definitions/{definition_id}")
    def get_definition(definition_id: str, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        try:
            did = uuid.UUID(definition_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "definition not found") from None
        row = db.get(WorkflowDefinition, did)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "definition not found")
        return definition_out(row)

    @app.get("/api/v1/workflows/{workflow_id}/versions")
    def list_versions(
        workflow_id: str,
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(WorkflowDefinition).where(
            WorkflowDefinition.tenant_id == p.tenant_id, WorkflowDefinition.workflow_id == workflow_id
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(WorkflowDefinition.version.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([definition_out(d) for d in rows], total, limit, offset)

    @app.get("/api/v1/workflows/{workflow_id}")
    def latest_workflow(workflow_id: str, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        row = db.execute(
            select(WorkflowDefinition)
            .where(WorkflowDefinition.tenant_id == p.tenant_id, WorkflowDefinition.workflow_id == workflow_id)
            .order_by(WorkflowDefinition.version.desc())
            .limit(1)
        ).scalar_one_or_none()
        if row is None:
            raise _err(404, "NOT_FOUND", "workflow not found")
        return definition_out(row)

    @app.post("/api/v1/workflows/{workflow_id}/rollback", status_code=201)
    def rollback_workflow(
        workflow_id: str,
        body: RollbackIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        """Publish a new latest version identical to an older version.

        History stays immutable: rollback creates a new version (vN+1) whose
        definition copies the target version, so existing runs are untouched.
        """
        source = db.execute(
            select(WorkflowDefinition).where(
                WorkflowDefinition.tenant_id == p.tenant_id,
                WorkflowDefinition.workflow_id == workflow_id,
                WorkflowDefinition.version == body.version,
            )
        ).scalar_one_or_none()
        if source is None:
            raise _err(404, "NOT_FOUND", "workflow version not found")
        specs, timeout = validate_definition(
            workflow_id,
            source.definition.get("activities", []),
            source.timeout_seconds,
            settings.max_payload_bytes,
        )
        row = engine.create_definition(
            db,
            tenant_id=p.tenant_id,
            workflow_id=workflow_id,
            name=source.name,
            description=source.description,
            timeout_seconds=timeout,
            specs=specs,
            created_by=p.user_id,
        )
        db.flush()
        return definition_out(row)

    # -- runs -----------------------------------------------------------------------
    @app.post("/api/v1/runs", status_code=201)
    def start_run_route(
        request: Request,
        body: StartRunIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        idem = body.idempotency_key or request.headers.get("Idempotency-Key")
        stmt = select(WorkflowDefinition).where(
            WorkflowDefinition.tenant_id == p.tenant_id, WorkflowDefinition.workflow_id == body.workflow_id
        )
        if body.version is not None:
            stmt = stmt.where(WorkflowDefinition.version == body.version)
        definition = db.execute(
            stmt.order_by(WorkflowDefinition.version.desc()).limit(1)
        ).scalar_one_or_none()
        if definition is None:
            raise _err(404, "NOT_FOUND", "workflow definition not found")
        # Tenant quotas (idempotent replays of an existing run are exempt).
        tenant_row = db.get(Tenant, p.tenant_id)
        existing = engine.find_run_by_idempotency(db, p.tenant_id, idem) if idem else None
        if tenant_row is not None and existing is None:
            if tenant_row.max_active_runs and tenant_row.max_active_runs > 0:
                active = db.execute(
                    select(func.count())
                    .select_from(WorkflowRun)
                    .where(
                        WorkflowRun.tenant_id == p.tenant_id,
                        WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
                    )
                ).scalar_one()
                if int(active) >= tenant_row.max_active_runs:
                    raise _err(
                        429,
                        "QUOTA_EXCEEDED",
                        f"active-run quota reached ({tenant_row.max_active_runs})",
                        {
                            "limit": tenant_row.max_active_runs,
                            "current": int(active),
                            "quota": "max_active_runs",
                        },
                    )
            if tenant_row.max_runs_per_day and tenant_row.max_runs_per_day > 0:
                day_start = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
                today = db.execute(
                    select(func.count())
                    .select_from(WorkflowRun)
                    .where(WorkflowRun.tenant_id == p.tenant_id, WorkflowRun.created_at >= day_start)
                ).scalar_one()
                if int(today) >= tenant_row.max_runs_per_day:
                    raise _err(
                        429,
                        "QUOTA_EXCEEDED",
                        f"daily-run quota reached ({tenant_row.max_runs_per_day})",
                        {
                            "limit": tenant_row.max_runs_per_day,
                            "current": int(today),
                            "quota": "max_runs_per_day",
                        },
                    )
        run, created = engine.start_run(
            db,
            tenant_id=p.tenant_id,
            definition=definition,
            run_input=body.input or {},
            idempotency_key=idem,
            actor=p.actor,
        )
        if not created:
            return JSONResponse(status_code=200, content=run_out(run, _activities_for(db, run.id)))
        return run_out(run, _activities_for(db, run.id))

    @app.get("/api/v1/runs")
    def list_runs(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        status_filter: str | None = Query(default=None, alias="status"),
        workflow_id: str | None = None,
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(WorkflowRun).where(WorkflowRun.tenant_id == p.tenant_id)
        if status_filter:
            stmt = stmt.where(WorkflowRun.status == status_filter)
        if workflow_id:
            stmt = stmt.where(WorkflowRun.workflow_id == workflow_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(WorkflowRun.created_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([run_out(r) for r in rows], total, limit, offset)

    @app.get("/api/v1/runs/{run_id}")
    def get_run(run_id: str, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        run = _get_tenant_run(db, p, run_id)
        return run_out(run, _activities_for(db, run.id))

    @app.get("/api/v1/runs/{run_id}/events")
    def run_events(
        run_id: str,
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        run = _get_tenant_run(db, p, run_id)
        stmt = select(ExecutionEvent).where(
            ExecutionEvent.tenant_id == p.tenant_id, ExecutionEvent.run_id == run.id
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(db.execute(stmt.order_by(ExecutionEvent.id).limit(limit).offset(offset)).scalars())
        return paginate([event_out(e) for e in rows], total, limit, offset)

    @app.post("/api/v1/runs/{run_id}/cancel")
    def cancel_run_route(
        run_id: str, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        run = _get_tenant_run(db, p, run_id)
        run = engine.cancel_run(db, run, actor=p.actor)
        return run_out(run, _activities_for(db, run.id))

    @app.post("/api/v1/runs/{run_id}/retry")
    def retry_run_route(run_id: str, p: Principal = Depends(require_operator), db: Session = Depends(get_db)):
        run = _get_tenant_run(db, p, run_id)
        try:
            run = engine.retry_run(db, run, actor=p.actor)
        except InvalidTransition as exc:
            raise _err(409, "INVALID_TRANSITION", str(exc)) from None
        return run_out(run, _activities_for(db, run.id))

    @app.post("/api/v1/runs/{run_id}/signal")
    def signal_run_route(
        run_id: str, body: SignalIn, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        """Deliver a signal to a run parked on a wait_signal activity."""
        run = _get_tenant_run(db, p, run_id)
        act = engine.signal_activity(db, run, signal_name=body.signal, payload=body.payload, actor=p.actor)
        if act is None:
            raise _err(409, "NO_WAITING_ACTIVITY", "no activity in this run is waiting for a signal")
        return run_out(run, _activities_for(db, run.id))

    # -- schedules -------------------------------------------------------------------
    @app.post("/api/v1/schedules", status_code=201)
    def create_schedule(
        body: ScheduleIn, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        cron = CronSchedule(body.cron)  # raises ValidationFailed -> 422
        exists = db.execute(
            select(WorkflowDefinition).where(
                WorkflowDefinition.tenant_id == p.tenant_id,
                WorkflowDefinition.workflow_id == body.workflow_id,
            )
        ).first()
        if exists is None:
            raise _err(404, "NOT_FOUND", "workflow definition not found")
        now = datetime.now(UTC)
        row = Schedule(
            tenant_id=p.tenant_id,
            workflow_id=body.workflow_id,
            version=body.version,
            cron_expression=cron.expression,
            input=body.input or {},
            enabled=True,
            next_run_at=cron.next_after(now),
            created_by=p.user_id,
        )
        db.add(row)
        db.flush()
        return schedule_out(row)

    @app.get("/api/v1/schedules")
    def list_schedules(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(Schedule).where(Schedule.tenant_id == p.tenant_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(Schedule.created_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([schedule_out(s) for s in rows], total, limit, offset)

    def _get_tenant_schedule(db: Session, p: Principal, schedule_id: str) -> Schedule:
        try:
            sid = uuid.UUID(schedule_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "schedule not found") from None
        row = db.get(Schedule, sid)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "schedule not found")
        return row

    @app.patch("/api/v1/schedules/{schedule_id}")
    def patch_schedule(
        schedule_id: str,
        body: SchedulePatchIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        row = _get_tenant_schedule(db, p, schedule_id)
        row.enabled = body.enabled
        if body.enabled and row.next_run_at is None:
            row.next_run_at = CronSchedule(row.cron_expression).next_after(datetime.now(UTC))
        db.flush()
        return schedule_out(row)

    @app.delete("/api/v1/schedules/{schedule_id}", status_code=204)
    def delete_schedule(
        schedule_id: str, p: Principal = Depends(require_operator), db: Session = Depends(get_db)
    ):
        row = _get_tenant_schedule(db, p, schedule_id)
        db.delete(row)
        db.flush()
        return JSONResponse(status_code=204, content=None)

    # -- operations -------------------------------------------------------------------
    @app.get("/api/v1/workers")
    def list_workers(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        # Workers are shared infrastructure, but a principal only ever sees
        # its own tenant's workers plus global (tenantless) workers.
        stmt = select(Worker).where((Worker.tenant_id == p.tenant_id) | (Worker.tenant_id.is_(None)))
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(Worker.last_heartbeat_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([worker_out(w, settings.worker_stale_seconds) for w in rows], total, limit, offset)

    @app.get("/api/v1/queue/health")
    def queue_health(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        return engine.queue_counts(db, p.tenant_id)

    @app.get("/api/v1/queue/dead-letter")
    def dead_letter(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(ActivityRun).where(
            ActivityRun.status == "DEAD_LETTER", ActivityRun.tenant_id == p.tenant_id
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(ActivityRun.updated_at.desc()).limit(limit).offset(offset)).scalars()
        )
        items = []
        for a in rows:
            item = activity_out(a)
            item["run_id"] = str(a.run_id)
            run = db.get(WorkflowRun, a.run_id)
            item["workflow_id"] = run.workflow_id if run else None
            items.append(item)
        return paginate(items, total, limit, offset)

    @app.get("/api/v1/tenants/me/usage")
    def usage(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        tenant = db.get(Tenant, p.tenant_id)
        runs_by_status = {
            str(k): int(v)
            for k, v in db.execute(
                select(WorkflowRun.status, func.count())
                .where(WorkflowRun.tenant_id == p.tenant_id)
                .group_by(WorkflowRun.status)
            ).all()
        }
        definitions = db.execute(
            select(func.count())
            .select_from(WorkflowDefinition)
            .where(WorkflowDefinition.tenant_id == p.tenant_id)
        ).scalar_one()
        workers_active = db.execute(
            select(func.count())
            .select_from(Worker)
            .where((Worker.tenant_id == p.tenant_id) | (Worker.tenant_id.is_(None)))
        ).scalar_one()
        keys_active = db.execute(
            select(func.count())
            .select_from(ApiKey)
            .where(ApiKey.tenant_id == p.tenant_id, ApiKey.revoked_at.is_(None))
        ).scalar_one()
        dead = db.execute(
            select(func.count())
            .select_from(ActivityRun)
            .where(ActivityRun.tenant_id == p.tenant_id, ActivityRun.status == "DEAD_LETTER")
        ).scalar_one()
        day_start = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
        runs_today = db.execute(
            select(func.count())
            .select_from(WorkflowRun)
            .where(WorkflowRun.tenant_id == p.tenant_id, WorkflowRun.created_at >= day_start)
        ).scalar_one()
        active_runs = db.execute(
            select(func.count())
            .select_from(WorkflowRun)
            .where(
                WorkflowRun.tenant_id == p.tenant_id,
                WorkflowRun.status.in_(["PENDING", "RUNNING", "WAITING"]),
            )
        ).scalar_one()
        return {
            "tenant": tenant_out(tenant) if tenant else None,
            "definitions": int(definitions),
            "runs_by_status": runs_by_status,
            "workers_active": int(workers_active),
            "api_keys_active": int(keys_active),
            "dead_letter": int(dead),
            "quotas": {
                "max_runs_per_day": int(tenant.max_runs_per_day or 0) if tenant else 0,
                "max_active_runs": int(tenant.max_active_runs or 0) if tenant else 0,
                "runs_today": int(runs_today),
                "active_runs": int(active_runs),
            },
        }

    @app.patch("/api/v1/tenants/me/quotas")
    def patch_quotas(body: QuotasIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)):
        tenant = db.get(Tenant, p.tenant_id)
        if tenant is None:
            raise _err(404, "NOT_FOUND", "tenant not found")
        if body.max_runs_per_day is not None:
            tenant.max_runs_per_day = body.max_runs_per_day
        if body.max_active_runs is not None:
            tenant.max_active_runs = body.max_active_runs
        db.flush()
        return {
            "tenant_slug": tenant.slug,
            "max_runs_per_day": int(tenant.max_runs_per_day or 0),
            "max_active_runs": int(tenant.max_active_runs or 0),
        }

    # -- platform admin (cross-tenant) ------------------------------------------
    def _platform_tenant_out(db: Session, t: Tenant) -> dict:
        users = db.execute(select(func.count()).select_from(User).where(User.tenant_id == t.id)).scalar_one()
        runs = db.execute(
            select(func.count()).select_from(WorkflowRun).where(WorkflowRun.tenant_id == t.id)
        ).scalar_one()
        return {
            **tenant_out(t),
            "suspended": t.suspended_at is not None,
            "suspended_at": _iso(t.suspended_at),
            "max_runs_per_day": int(t.max_runs_per_day or 0),
            "max_active_runs": int(t.max_active_runs or 0),
            "user_count": int(users),
            "run_count": int(runs),
        }

    @app.get("/api/v1/platform/tenants")
    def platform_list_tenants(p: Principal = Depends(require_platform), db: Session = Depends(get_db)):
        rows = list(db.execute(select(Tenant).order_by(Tenant.created_at)).scalars())
        return paginate([_platform_tenant_out(db, t) for t in rows], len(rows), len(rows) or 1, 0)

    @app.post("/api/v1/platform/tenants", status_code=201)
    def platform_create_tenant(
        body: PlatformTenantIn, p: Principal = Depends(require_platform), db: Session = Depends(get_db)
    ):
        if "@" not in body.admin_email:
            raise _err(422, "VALIDATION_ERROR", "admin_email must be an email address")
        dup = db.execute(select(Tenant).where(Tenant.slug == body.slug)).first()
        if dup:
            raise _err(409, "CONFLICT", "tenant slug already exists")
        tenant = Tenant(name=body.name, slug=body.slug)
        db.add(tenant)
        db.flush()
        db.add(
            User(
                tenant_id=tenant.id,
                email=body.admin_email,
                password_hash=hash_password(body.admin_password),
                role="admin",
            )
        )
        db.flush()
        return _platform_tenant_out(db, tenant)

    @app.patch("/api/v1/platform/tenants/{tenant_id}")
    def platform_patch_tenant(
        tenant_id: str,
        body: PlatformPatchIn,
        p: Principal = Depends(require_platform),
        db: Session = Depends(get_db),
    ):
        try:
            tid = uuid.UUID(tenant_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "tenant not found") from None
        tenant = db.get(Tenant, tid)
        if tenant is None:
            raise _err(404, "NOT_FOUND", "tenant not found")
        tenant.suspended_at = datetime.now(UTC) if body.suspended else None
        db.flush()
        return _platform_tenant_out(db, tenant)

    @app.patch("/api/v1/platform/tenants/{tenant_id}/quotas")
    def platform_patch_quotas(
        tenant_id: str,
        body: QuotasIn,
        p: Principal = Depends(require_platform),
        db: Session = Depends(get_db),
    ):
        try:
            tid = uuid.UUID(tenant_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "tenant not found") from None
        tenant = db.get(Tenant, tid)
        if tenant is None:
            raise _err(404, "NOT_FOUND", "tenant not found")
        if body.max_runs_per_day is not None:
            tenant.max_runs_per_day = body.max_runs_per_day
        if body.max_active_runs is not None:
            tenant.max_active_runs = body.max_active_runs
        db.flush()
        return _platform_tenant_out(db, tenant)

    # -- notifications ------------------------------------------------------------
    def _notification_out(c: NotificationChannel) -> dict:
        return {
            "id": str(c.id),
            "tenant_id": str(c.tenant_id),
            "name": c.name,
            "kind": c.kind,
            "target": c.target,
            "events": c.events or [],
            "enabled": c.enabled,
            "has_secret": bool(c.secret),
            "created_at": _iso(c.created_at),
        }

    @app.post("/api/v1/notifications", status_code=201)
    def create_notification(
        body: NotificationIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)
    ):
        if body.kind == "email" and not settings.smtp_host:
            raise _err(
                422, "VALIDATION_ERROR", "email notifications require LATCH_SMTP_HOST to be configured"
            )
        row = NotificationChannel(
            tenant_id=p.tenant_id,
            name=body.name,
            kind=body.kind,
            target=body.target,
            secret=body.secret,
            events=body.events or [],
        )
        db.add(row)
        db.flush()
        return _notification_out(row)

    @app.get("/api/v1/notifications")
    def list_notifications(
        p: Principal = Depends(require_admin),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(NotificationChannel).where(NotificationChannel.tenant_id == p.tenant_id)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(NotificationChannel.created_at).limit(limit).offset(offset)).scalars()
        )
        return paginate([_notification_out(c) for c in rows], total, limit, offset)

    @app.delete("/api/v1/notifications/{channel_id}", status_code=204)
    def delete_notification(
        channel_id: str, p: Principal = Depends(require_admin), db: Session = Depends(get_db)
    ):
        try:
            cid = uuid.UUID(channel_id)
        except ValueError:
            raise _err(404, "NOT_FOUND", "notification channel not found") from None
        row = db.get(NotificationChannel, cid)
        if row is None or row.tenant_id != p.tenant_id:
            raise _err(404, "NOT_FOUND", "notification channel not found")
        db.delete(row)
        db.flush()
        return JSONResponse(status_code=204, content=None)

    # -- approvals inbox ------------------------------------------------------------
    @app.get("/api/v1/signals/pending")
    def pending_signals(
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(ActivityRun).where(
            ActivityRun.tenant_id == p.tenant_id, ActivityRun.status == "WAITING_SIGNAL"
        )
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(db.execute(stmt.order_by(ActivityRun.updated_at).limit(limit).offset(offset)).scalars())
        items = []
        for a in rows:
            item = activity_out(a)
            item["run_id"] = str(a.run_id)
            run = db.get(WorkflowRun, a.run_id)
            item["workflow_id"] = run.workflow_id if run else None
            item["signal"] = (a.input or {}).get("signal")
            item["signal_deadline_at"] = _iso(a.signal_deadline_at)
            items.append(item)
        return paginate(items, total, limit, offset)

    @app.post("/api/v1/signals/activities/{activity_pk}/deliver")
    def deliver_signal_by_activity(
        activity_pk: str,
        body: SignalDeliverIn,
        p: Principal = Depends(require_operator),
        db: Session = Depends(get_db),
    ):
        try:
            apk = uuid.UUID(activity_pk)
        except ValueError:
            raise _err(404, "NOT_FOUND", "waiting activity not found") from None
        act = engine.signal_activity_by_pk(
            db, apk, tenant_id=p.tenant_id, payload=body.payload, actor=p.actor
        )
        if act is None:
            raise _err(404, "NOT_FOUND", "waiting activity not found")
        run = db.get(WorkflowRun, act.run_id)
        return run_out(run, _activities_for(db, run.id)) if run else {}

    @app.get("/api/v1/outbox")
    def list_outbox(
        p: Principal = Depends(principal),
        db: Session = Depends(get_db),
        status: str | None = None,
        limit: int = Query(50, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ):
        stmt = select(OutboxEvent).where(OutboxEvent.tenant_id == p.tenant_id)
        if status:
            stmt = stmt.where(OutboxEvent.status == status)
        total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
        rows = list(
            db.execute(stmt.order_by(OutboxEvent.created_at.desc()).limit(limit).offset(offset)).scalars()
        )
        return paginate([outbox_out(o) for o in rows], total, limit, offset)

    @app.get("/api/v1/settings")
    def get_public_settings(p: Principal = Depends(principal)):
        return settings.as_public_dict()

    @app.get("/api/v1/metrics")
    def metrics(p: Principal = Depends(principal), db: Session = Depends(get_db)):
        data = engine.queue_counts(db, p.tenant_id)
        return {
            "queue": data["counts"],
            "dead_letter": data["dead_letter"],
            "retrying": data["retrying"],
            "running": data["running"],
            "ready": data["ready"],
        }

    @app.post("/api/v1/admin/retention/run")
    def run_retention(
        body: RetentionIn, p: Principal = Depends(require_admin), db: Session = Depends(get_db)
    ):
        """Delete this tenant's terminal runs older than ``days`` (admin-only)."""
        deleted = engine.purge_retention(db, retention_days=body.days, tenant_id=p.tenant_id)
        db.flush()
        return {"deleted_runs": deleted, "retention_days": body.days}

    @app.get("/metrics", response_class=PlainTextResponse)
    def prometheus_metrics(db: Session = Depends(get_db)):
        """Prometheus text exposition (aggregate counts only, no tenant data).
        Configure your scraper to hit this path; restrict it at your proxy."""
        data = engine.queue_counts(db, None)
        lines = [
            "# HELP latch_activities Activities by status",
            "# TYPE latch_activities gauge",
        ]
        for status, count in sorted(data["counts"].items()):
            lines.append(f'latch_activities{{status="{status}"}} {count}')
        lines += [
            "# HELP latch_dead_letter Dead-letter activities",
            "# TYPE latch_dead_letter gauge",
            f"latch_dead_letter {data['dead_letter']}",
            "# HELP latch_queue_ready Activities ready to claim",
            "# TYPE latch_queue_ready gauge",
            f"latch_queue_ready {data['ready']}",
            "# HELP latch_queue_running Activities running",
            "# TYPE latch_queue_running gauge",
            f"latch_queue_running {data['running']}",
            "# HELP latch_queue_retrying Activities scheduled for retry",
            "# TYPE latch_queue_retrying gauge",
            f"latch_queue_retrying {data['retrying']}",
        ]
        return "\n".join(lines) + "\n"

    return app


def check_db() -> bool:
    try:
        session = get_session_factory()()
        try:
            session.execute(select(func.now())).scalar_one()
            return True
        finally:
            session.close()
    except Exception:
        return False


# Engine handle for tooling/tests.
__all__ = ["create_app", "get_engine"]

"""HTTP API: authenticated, tenant-scoped, consistent error envelope."""

from __future__ import annotations

import asyncio
import secrets
import uuid
from datetime import UTC, datetime, timedelta
from typing import Any

from fastapi import Depends, FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse, RedirectResponse, Response
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

from latch import ratelimit
from latch.cron import CronSchedule
from latch.httpsec import url_block_reason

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
    PasswordReset,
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
from latch.schemas import (
    ApiKeyIn,
    BootstrapIn,
    ChangePasswordIn,
    DefinitionIn,
    LoginIn,
    MfaCodeIn,
    MfaDisableIn,
    MfaVerifyIn,
    NotificationIn,
    PasswordResetConfirmIn,
    PasswordResetRequestIn,
    PlatformPatchIn,
    PlatformTenantIn,
    QuotasIn,
    RetentionIn,
    RollbackIn,
    ScheduleIn,
    SchedulePatchIn,
    SignalDeliverIn,
    SignalIn,
    StartRunIn,
    UserIn,
)
from latch.security import (
    Principal,
    hash_password,
    hash_secret,
    new_api_key,
    new_session_token,
    verify_password,
)
from latch.serializers import (
    _iso,
    activity_out,
    definition_out,
    event_out,
    key_out,
    outbox_out,
    paginate,
    run_out,
    schedule_out,
    tenant_out,
    user_out,
    worker_out,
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


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    configure_logging(settings.log_level)
    configure_tracing("latch-api")
    if settings.environment == "production":
        # Fail closed: refuse to start with unsafe production auth config.
        problems: list[str] = []
        if "*" in settings.cors_origins:
            problems.append("wildcard CORS origins (LATCH_CORS_ORIGINS)")
        if not settings.cookie_secure:
            problems.append("session cookie not Secure (LATCH_COOKIE_SECURE)")
        if settings.cookie_samesite not in ("lax", "strict"):
            problems.append(f"cookie SameSite must be lax/strict (got {settings.cookie_samesite!r})")
        if settings.oidc_issuer_url and not settings.oidc_issuer_url.startswith("https://"):
            problems.append("OIDC issuer must use HTTPS in production")
        if settings.rate_limit_backend != "database":
            problems.append(
                "rate limiting must use the database backend in production (memory is single-process)"
            )
        if not (1 <= settings.session_ttl_days <= 30):
            problems.append(f"session TTL must be 1..30 days in production (got {settings.session_ttl_days})")
        if settings.webhook_allow_private:
            problems.append(
                "LATCH_WEBHOOK_ALLOW_PRIVATE grants blanket private access; "
                "use LATCH_WEBHOOK_ALLOW_HOSTS with exact internal hosts instead"
            )
        if problems:
            raise RuntimeError(
                "refusing to start with unsafe production configuration: " + "; ".join(problems)
            )
        if not settings.totp_encryption_configured:
            log_event(logger, 30, "config.production_mfa_not_configured")
        if settings.webhook_url and not settings.webhook_secret:
            log_event(logger, 30, "config.production_webhook_unsigned")
    from latch import __version__ as _version

    app = FastAPI(title="Latch", version=_version, description="Durable workflow execution engine")
    app.state.settings = settings

    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(settings.cors_origins),
        allow_credentials=True,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=[
            "Authorization",
            "Content-Type",
            "Idempotency-Key",
            "X-Correlation-ID",
            "X-CSRF-Token",
        ],
    )

    # -- middleware ------------------------------------------------------
    @app.middleware("http")
    async def observe(request: Request, call_next):
        cid = request.headers.get("X-Correlation-ID") or new_correlation_id()
        correlation_id_var.set(cid)
        # Per-IP fixed-window rate limiting via latch.ratelimit. Auth-sensitive
        # paths fail CLOSED (503) when the limiter store is unavailable;
        # other paths fail open. See latch/ratelimit.py for the full policy.
        bucket_key = request.client.host if request.client else "unknown"
        check_result = await asyncio.to_thread(
            ratelimit.check,
            backend=settings.rate_limit_backend,
            bucket_key=bucket_key,
            path=request.url.path,
            limit=settings.rate_limit_per_minute,
            session_factory=get_session_factory,
        )
        if check_result == "unavailable":
            resp = JSONResponse(
                status_code=503,
                content={
                    "error": {
                        "code": "RATE_LIMIT_UNAVAILABLE",
                        "message": "authentication temporarily unavailable; retry shortly",
                        "details": None,
                        "correlation_id": cid,
                    }
                },
            )
            resp.headers["X-Correlation-ID"] = cid
            return resp
        if check_result == "limited":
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
        response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        if request.url.path.startswith("/api/v1/auth") or request.url.path == "/api/v1/me":
            response.headers["Cache-Control"] = "no-store"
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

    _CSRF_EXEMPT_PATHS = {
        "/api/v1/auth/login",
        "/api/v1/auth/bootstrap",
        "/api/v1/auth/mfa/verify",
    }

    def _session_principal(db: Session, token: str) -> Principal:
        token_hash = hash_secret(token)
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

    def principal(request: Request, db: Session = Depends(get_db)) -> Principal:
        auth = request.headers.get("Authorization", "")
        cookie_token = request.cookies.get("latch_session")
        via_cookie = False
        if auth.lower().startswith("bearer "):
            token = auth[7:].strip()
            if not token:
                raise _err(401, "UNAUTHENTICATED", "empty bearer token")
        elif cookie_token:
            token = cookie_token
            via_cookie = True
        else:
            raise _err(401, "UNAUTHENTICATED", "missing credentials")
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
        # Session token (Bearer for SDK/API clients, cookie for browsers).
        if via_cookie:
            _enforce_csrf(request, token)
        return _session_principal(db, token)

    def _enforce_csrf(request: Request, session_token: str) -> None:
        """Double-submit CSRF check for cookie-authenticated mutations.

        Bearer-authenticated requests are exempt (no ambient credentials):
        an attacker cannot attach them cross-site. Pre-session endpoints
        (login/bootstrap/MFA-verify) are exempt by path.
        """
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return
        if request.url.path in _CSRF_EXEMPT_PATHS:
            return
        expected = _csrf_for(session_token)
        provided = request.headers.get("X-CSRF-Token", "")
        import secrets as _secrets

        if not provided or not _secrets.compare_digest(provided, expected):
            raise _err(403, "CSRF_FAILED", "missing or invalid CSRF token")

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

    SESSION_COOKIE = "latch_session"
    CSRF_COOKIE = "latch_csrf"

    def _csrf_for(session_token: str) -> str:
        return hash_secret(f"csrf:{session_token}")

    def _set_session_cookies(resp: Any, token: str) -> Any:
        max_age = settings.session_ttl_days * 86400
        resp.set_cookie(
            SESSION_COOKIE,
            token,
            httponly=True,
            secure=settings.cookie_secure,
            samesite=settings.cookie_samesite,
            path="/",
            max_age=max_age,
        )
        resp.set_cookie(
            CSRF_COOKIE,
            _csrf_for(token),
            httponly=False,  # JS must read it to send the double-submit header
            secure=settings.cookie_secure,
            samesite=settings.cookie_samesite,
            path="/",
            max_age=max_age,
        )
        resp.headers["Cache-Control"] = "no-store"
        return resp

    def _clear_session_cookies(resp: Any) -> Any:
        for name in (SESSION_COOKIE, CSRF_COOKIE):
            resp.set_cookie(
                name,
                "",
                httponly=name == SESSION_COOKIE,
                secure=settings.cookie_secure,
                samesite=settings.cookie_samesite,
                path="/",
                max_age=0,
            )
        return resp

    def _auth_response(
        db: Session, tenant: Tenant, user: User, status_code: int = 200, include_token: bool = False
    ) -> JSONResponse:
        """Browser auth payload PLUS HttpOnly cookie.

        The bearer token is NEVER returned to browsers (include_token
        defaults to False). Machine clients use POST /api/v1/auth/token,
        which explicitly opts into receiving a bearer token for API calls
        — a distinct contract from the browser cookie session.
        """
        token = _new_session(db, tenant.id, user.id)
        # Commit now: with BaseHTTPMiddleware the get_db dependency cleanup
        # (which commits) can run after the response reaches the client, and
        # the very next request must already see this session row.
        db.commit()
        payload: dict[str, Any] = {"tenant": tenant_out(tenant), "user": user_out(user)}
        if include_token:
            payload["access_token"] = token
            payload["token_type"] = "bearer"
        resp = JSONResponse(payload, status_code=status_code)
        return _set_session_cookies(resp, token)

    def _password_login(db: Session, tenant_slug: str, email: str, password: str, flow: str = "browser"):
        """Shared credential check for browser login and the token endpoint.

        Returns ("ok", (tenant, user)) or ("mfa", ticket). Raises ApiError
        for bad credentials / suspended tenants.
        """
        tenant = db.execute(select(Tenant).where(Tenant.slug == tenant_slug)).scalar_one_or_none()
        user = None
        if tenant is not None:
            user = db.execute(
                select(User).where(User.tenant_id == tenant.id, User.email == email)
            ).scalar_one_or_none()
        if user is None or not user.is_active or not verify_password(password, user.password_hash):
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
                    flow=flow,
                    expires_at=datetime.now(UTC) + timedelta(minutes=5),
                )
            )
            db.flush()
            return ("mfa", ticket)
        return ("ok", (tenant, user))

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
        from latch import __version__ as _v

        return {"status": "ok", "version": _v}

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
            # Controlled response: never leak DSNs/hosts/SQL/internal paths.
            log_event(logger, 30, "health.ready_failed", error_class=type(exc).__name__)
            return JSONResponse(status_code=503, content={"status": "not_ready", "database": "error"})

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
        return _auth_response(db, tenant, user, status_code=201)

    @app.post("/api/v1/auth/login")
    def login(body: LoginIn, db: Session = Depends(get_db)):
        """Browser login: sets the HttpOnly session cookie; the JSON body
        intentionally contains NO bearer token."""
        kind, value = _password_login(db, body.tenant_slug, body.email, body.password)
        if kind == "mfa":
            return {"mfa_required": True, "mfa_ticket": value}
        tenant, user = value
        return _auth_response(db, tenant, user)

    @app.post("/api/v1/auth/token")
    def token_login(body: LoginIn, db: Session = Depends(get_db)):
        """Machine-client login (SDK/CLI): returns a bearer access_token in
        JSON for API calls. This is the ONLY password flow that returns a
        token; browsers must use /auth/login (cookie). MFA-protected users
        receive the same mfa_required ticket shape and must complete
        /auth/mfa/verify (which returns a cookie-only browser response —
        machine clients should then re-call /auth/token is NOT supported;
        instead call /auth/mfa/verify with header to receive the token:
        see `include_token` handling in mfa_verify via `X-Latch-Client: machine`).
        """
        kind, value = _password_login(db, body.tenant_slug, body.email, body.password, flow="machine")
        if kind == "mfa":
            return {"mfa_required": True, "mfa_ticket": value}
        tenant, user = value
        return _auth_response(db, tenant, user, include_token=True)

    @app.post("/api/v1/auth/logout", status_code=204)
    def logout(request: Request, p: Principal = Depends(principal), db: Session = Depends(get_db)):
        if p.session_id is not None:
            row = db.get(DbSession, p.session_id)
            if row is not None:
                row.revoked_at = datetime.now(UTC)
                db.flush()
        return _clear_session_cookies(Response(status_code=204))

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

    @app.post("/api/v1/auth/password-reset/request")
    def password_reset_request(body: PasswordResetRequestIn, db: Session = Depends(get_db)):
        """Request a reset email. Always returns the same generic success
        shape (no account enumeration). The token is emailed only when SMTP
        is configured; the response never contains the token."""
        tenant = db.execute(select(Tenant).where(Tenant.slug == body.tenant_slug)).scalar_one_or_none()
        user = None
        if tenant is not None and tenant.suspended_at is None:
            user = db.execute(
                select(User).where(
                    User.tenant_id == tenant.id, User.email == body.email, User.is_active.is_(True)
                )
            ).scalar_one_or_none()
        if user is not None:
            token = secrets.token_urlsafe(32)
            db.execute(
                delete(PasswordReset).where(PasswordReset.user_id == user.id, PasswordReset.used_at.is_(None))
            )
            db.add(
                PasswordReset(
                    token_hash=hash_secret(token),
                    user_id=user.id,
                    expires_at=datetime.now(UTC) + timedelta(minutes=30),
                )
            )
            db.flush()
            if settings.smtp_host:
                import smtplib

                link = f"{settings.frontend_url}/reset-password?token={token}"
                message = (
                    f"Subject: [Latch] Reset your password\r\n"
                    f"From: {settings.smtp_from}\r\nTo: {user.email}\r\n\r\n"
                    f"Reset your Latch password (valid 30 minutes, single use):\n{link}\n"
                )
                try:
                    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10) as smtp:
                        if settings.smtp_use_tls:
                            smtp.starttls()
                        if settings.smtp_username:
                            smtp.login(settings.smtp_username, settings.smtp_password or "")
                        smtp.sendmail(settings.smtp_from, [user.email], message)
                except Exception as exc:
                    log_event(logger, 30, "password_reset_email_failed", error_class=type(exc).__name__)
            else:
                log_event(logger, 30, "password_reset_email_skipped_smtp_unconfigured")
        return {"ok": True}

    @app.post("/api/v1/auth/password-reset/confirm")
    def password_reset_confirm(body: PasswordResetConfirmIn, db: Session = Depends(get_db)):
        row = db.get(PasswordReset, hash_secret(body.token))
        if row is None or row.used_at is not None or row.expires_at <= datetime.now(UTC):
            raise _err(401, "UNAUTHENTICATED", "invalid or expired reset token")
        user = db.get(User, row.user_id)
        if user is None or not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        row.used_at = datetime.now(UTC)
        user.password_hash = hash_password(body.new_password)
        sessions = list(
            db.execute(
                select(DbSession).where(DbSession.user_id == user.id, DbSession.revoked_at.is_(None))
            ).scalars()
        )
        for s in sessions:
            s.revoked_at = datetime.now(UTC)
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
    def mfa_verify(request: Request, body: MfaVerifyIn, db: Session = Depends(get_db)):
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
        ticket_flow = getattr(ticket_row, "flow", "browser") or "browser"
        # Atomically consume the ticket: under concurrency exactly one
        # verifier deletes the row; the other sees rowcount=0 and fails.
        consumed = db.execute(delete(MfaTicket).where(MfaTicket.token_hash == ticket_row.token_hash))
        if consumed.rowcount == 0:
            raise _err(401, "UNAUTHENTICATED", "invalid or expired MFA ticket")
        user = db.get(User, ticket_row.user_id)
        tenant = db.get(Tenant, user.tenant_id) if user else None
        if user is None or tenant is None or not user.is_active or tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        db.flush()
        # Flow is bound to the ticket at issuance (captured above, before
        # deletion), never reclassified by a caller-supplied header.
        machine_header = request.headers.get("X-Latch-Client") == "machine"
        if ticket_flow == "machine" and not machine_header:
            raise _err(
                403,
                "FLOW_MISMATCH",
                "this MFA ticket was issued to a machine client; send X-Latch-Client: machine",
            )
        include_token = ticket_flow == "machine" and machine_header
        return _auth_response(db, tenant, user, include_token=include_token)

    # -- OIDC SSO -------------------------------------------------------------
    def _oidc_configured() -> bool:
        return bool(settings.oidc_issuer_url and settings.oidc_client_id and settings.oidc_redirect_uri)

    def _oidc_discovery() -> dict[str, Any]:
        from latch.oidc import fetch_discovery

        return fetch_discovery(settings.oidc_issuer_url or "")

    @app.get("/api/v1/auth/oidc/configured")
    def oidc_configured():
        return {"enabled": _oidc_configured()}

    @app.get("/api/v1/auth/oidc/login")
    def oidc_login(tenant_slug: str = Query(...)):
        if not _oidc_configured():
            raise _err(503, "OIDC_NOT_CONFIGURED", "SSO is not configured on this deployment")
        if settings.environment == "production" and not (settings.oidc_issuer_url or "").startswith(
            "https://"
        ):
            raise _err(503, "OIDC_INSECURE_ISSUER", "OIDC issuer must use HTTPS in production")
        from latch.oidc import generate_pkce

        discovery = _oidc_discovery()
        state = secrets.token_urlsafe(24)
        nonce = secrets.token_urlsafe(24)
        code_verifier, code_challenge = generate_pkce()
        # get_db-style manual session: this handler has no db dependency by design.
        session = get_session_factory()()
        try:
            session.add(
                OidcState(
                    state=state,
                    tenant_slug=tenant_slug,
                    code_verifier=code_verifier,
                    nonce=nonce,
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
                "nonce": nonce,
                "code_challenge": code_challenge,
                "code_challenge_method": "S256",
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
        code_verifier = state_row.code_verifier
        expected_nonce = state_row.nonce
        db.delete(state_row)  # one-time use, whatever happens next
        db.flush()
        import httpx as _httpx

        from latch.oidc import OidcError, verify_id_token

        discovery = _oidc_discovery()
        token_data: dict[str, str] = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": settings.oidc_redirect_uri or "",
            "client_id": settings.oidc_client_id or "",
            "client_secret": settings.oidc_client_secret or "",
        }
        if code_verifier:
            token_data["code_verifier"] = code_verifier
        try:
            token_resp = _httpx.post(discovery["token_endpoint"], data=token_data, timeout=15)
            token_resp.raise_for_status()
            token_payload = token_resp.json()
        except Exception as exc:
            raise _err(401, "UNAUTHENTICATED", "token exchange failed") from exc
        id_token = token_payload.get("id_token")
        if not id_token:
            raise _err(401, "UNAUTHENTICATED", "identity provider returned no ID token")
        try:
            claims = verify_id_token(
                id_token,
                issuer=settings.oidc_issuer_url or "",
                client_id=settings.oidc_client_id or "",
                nonce=expected_nonce,
            )
        except OidcError as exc:
            raise _err(401, "UNAUTHENTICATED", f"ID token verification failed: {exc}") from exc
        issuer = claims.get("iss") or (settings.oidc_issuer_url or "")
        subject = claims.get("sub")
        email = claims.get("email")
        email_verified = claims.get("email_verified") is True

        tenant = db.execute(select(Tenant).where(Tenant.slug == tenant_slug)).scalar_one_or_none()
        if tenant is None or tenant.suspended_at is not None:
            raise _err(401, "UNAUTHENTICATED", "tenant not found or suspended")

        # Identity resolution is (issuer, subject) ONLY. Email strings from
        # an IdP are never used to attach an external identity to an
        # existing account (account-takeover vector); a collision with an
        # existing tenant email during provisioning is rejected below.
        _ = email_verified  # retained for audit logging; not used for linking
        user = db.execute(
            select(User).where(User.oidc_issuer == issuer, User.oidc_subject == subject)
        ).scalar_one_or_none()
        if user is not None and user.tenant_id != tenant.id:
            raise _err(401, "UNAUTHENTICATED", "identity belongs to a different tenant")
        if user is None:
            if not settings.oidc_auto_provision:
                raise _err(403, "FORBIDDEN", "no local user for this identity; ask an admin to create one")
            if not email:
                raise _err(401, "UNAUTHENTICATED", "identity provider returned no email")
            user = User(
                tenant_id=tenant.id,
                email=email,
                password_hash=hash_password(secrets.token_urlsafe(32)),
                role="viewer",  # provisioning never grants privilege
                oidc_issuer=issuer,
                oidc_subject=subject,
            )
            db.add(user)
            try:
                db.flush()
            except Exception as exc:
                db.rollback()
                raise _err(403, "FORBIDDEN", "could not provision user for this identity") from exc
        if not user.is_active:
            raise _err(401, "UNAUTHENTICATED", "account unavailable")
        token = _new_session(db, tenant.id, user.id)
        db.commit()  # session must exist before the browser follows the redirect
        # Clean redirect: session rides in the HttpOnly cookie, never the URL.
        resp = RedirectResponse(f"{settings.frontend_url}/", status_code=302)
        return _set_session_cookies(resp, token)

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
        return Response(status_code=204)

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
        return Response(status_code=204)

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
        if body.kind in ("webhook", "slack"):
            allow_private = settings.webhook_allow_private and settings.environment != "production"
            reason = url_block_reason(
                body.target,
                allow_private=allow_private or settings.environment != "production",
                allow_hosts=settings.webhook_allow_hosts,
            )
            if reason:
                raise _err(422, "VALIDATION_ERROR", f"notification target blocked: {reason}")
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
        return Response(status_code=204)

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
    def prometheus_metrics(request: Request, db: Session = Depends(get_db)):
        """Prometheus text exposition (aggregate counts only, no tenant data).

        Authenticated: either the configured metrics token
        (``LATCH_METRICS_TOKEN`` as a Bearer credential) or any valid API
        principal (session cookie, bearer token, or API key).
        """
        authorized = False
        auth_header = request.headers.get("Authorization", "")
        if settings.metrics_token and auth_header.lower().startswith("bearer "):
            presented = auth_header[7:].strip()
            import secrets as _secrets

            authorized = _secrets.compare_digest(presented, settings.metrics_token)
        if not authorized:
            try:
                principal(request, db)
                authorized = True
            except Exception:
                authorized = False
        if not authorized:
            raise _err(401, "UNAUTHENTICATED", "metrics require authentication")
        data = engine.queue_counts(db, None)
        counters = ratelimit.failure_counters()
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
            "# HELP latch_rate_limiter_failures_total Rate limiter store failures by policy outcome",
            "# TYPE latch_rate_limiter_failures_total counter",
            f"latch_rate_limiter_failures_total {counters.get('failures_total', 0)}",
            "# HELP latch_rate_limiter_failures_closed_total Auth requests rejected (limiter down)",
            "# TYPE latch_rate_limiter_failures_closed_total counter",
            f"latch_rate_limiter_failures_closed_total {counters.get('failures_closed_total', 0)}",
            "# HELP latch_rate_limited_total Requests rejected by rate limiting",
            "# TYPE latch_rate_limited_total counter",
            f"latch_rate_limited_total {counters.get('limited_total', 0)}",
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


__all__ = ["create_app", "get_engine"]

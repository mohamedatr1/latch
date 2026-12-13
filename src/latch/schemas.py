"""Pydantic request schemas for the HTTP API."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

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


class PasswordResetRequestIn(BaseModel):
    tenant_slug: str = Field(min_length=1, max_length=80)
    email: str = Field(min_length=3, max_length=320)


class PasswordResetConfirmIn(BaseModel):
    token: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=8, max_length=256)


# ---------------------------------------------------------------------------
# App factory

"""Structured JSON logging, correlation IDs, and payload redaction."""

from __future__ import annotations

import json
import logging
import os
import uuid
from contextvars import ContextVar
from typing import Any

correlation_id_var: ContextVar[str] = ContextVar("correlation_id", default="-")
_SENSITIVE = {"password", "secret", "token", "api_key", "authorization", "access_token"}


def new_correlation_id() -> str:
    return uuid.uuid4().hex[:16]


def redact(value: Any, depth: int = 0) -> Any:
    """Recursively redact sensitive mapping keys before logging/serialising."""
    if depth > 6:
        return "<truncated>"
    if isinstance(value, dict):
        return {
            k: ("<redacted>" if k.lower() in _SENSITIVE else redact(v, depth + 1)) for k, v in value.items()
        }
    if isinstance(value, list | tuple):
        return [redact(v, depth + 1) for v in value]
    return value


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "logger": record.name,
            "correlation_id": correlation_id_var.get(),
            "message": record.getMessage(),
        }
        extra = getattr(record, "extra_fields", None)
        if isinstance(extra, dict):
            payload.update(redact(extra))
        if record.exc_info and record.exc_info[0] is not None:
            payload["error"] = self.formatException(record.exc_info)
        return json.dumps(payload, default=str)


def configure_logging(level: str = "INFO") -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger("latch")
    root.handlers = [handler]
    root.setLevel(level)
    root.propagate = False


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(f"latch.{name}")


def log_event(logger: logging.Logger, level: int, message: str, **fields: Any) -> None:
    logger.log(level, message, extra={"extra_fields": fields})


_tracer: Any = None


def get_tracer() -> Any:
    """Return the OpenTelemetry tracer, or None when OTEL is unavailable."""
    global _tracer
    if _tracer is None:
        try:
            from opentelemetry import trace

            _tracer = trace.get_tracer("latch")
        except Exception:
            _tracer = False
    return _tracer or None


def configure_tracing(service_name: str = "latch") -> bool:
    """Wire an OTLP/HTTP exporter when OTEL_EXPORTER_OTLP_ENDPOINT is set.

    No-op (returns False) when unset or the SDK/exporter packages are
    unavailable — the API already uses a no-op tracer in that case.
    """
    endpoint = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT")
    if not endpoint:
        return False
    try:
        from opentelemetry import trace
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        resource = Resource.create({"service.name": os.environ.get("OTEL_SERVICE_NAME", service_name)})
        provider = TracerProvider(resource=resource)
        provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint)))
        trace.set_tracer_provider(provider)
        get_logger("observability").info("tracing configured endpoint=%s", endpoint)
        return True
    except Exception as exc:  # exporter misconfiguration must not break the app
        get_logger("observability").warning("tracing setup failed: %s", exc)
        return False

"""Latch — PostgreSQL-backed durable workflow execution engine."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version


def _detect_version() -> str:
    try:
        return version("latch")
    except PackageNotFoundError:  # pragma: no cover - source tree without install
        return "0.0.0-dev"


__version__ = _detect_version()

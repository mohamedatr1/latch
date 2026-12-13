"""Python SDK for Latch."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from latch_sdk.client import LatchClient, LatchError


def _detect_version() -> str:
    try:
        return version("latch")
    except PackageNotFoundError:  # pragma: no cover
        return "0.0.0-dev"


__version__ = _detect_version()
__all__ = ["LatchClient", "LatchError", "__version__"]

"""Version metadata must agree everywhere (single source: pyproject)."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_versions_agree_everywhere():
    pyproject_version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "version"
    ]
    ts_version = json.loads((ROOT / "sdk" / "typescript" / "package.json").read_text(encoding="utf-8"))[
        "version"
    ]

    from latch import __version__ as latch_version
    from latch_sdk import __version__ as sdk_version

    assert latch_version == pyproject_version
    assert sdk_version == pyproject_version
    assert ts_version == pyproject_version

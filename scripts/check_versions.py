"""Fail if version metadata drifts across packaging/runtime/SDK surfaces.

Single source of truth: pyproject.toml [project].version. Runtime versions
come from importlib.metadata; the TypeScript package.json is checked here
and in CI. Exits non-zero on any mismatch.
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main() -> int:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    expected = pyproject["project"]["version"]

    from latch import __version__ as latch_version
    from latch_sdk import __version__ as sdk_version

    ts_version = json.loads((ROOT / "sdk" / "typescript" / "package.json").read_text(encoding="utf-8"))[
        "version"
    ]

    versions = {
        "pyproject.toml": expected,
        "latch.__version__": latch_version,
        "latch_sdk.__version__": sdk_version,
        "sdk/typescript/package.json": ts_version,
    }
    for name, value in versions.items():
        print(f"{name}: {value}")
    mismatched = {k: v for k, v in versions.items() if v != expected}
    if mismatched:
        print(f"VERSION DRIFT vs pyproject ({expected}): {mismatched}", file=sys.stderr)
        return 1
    print(f"all versions agree: {expected}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

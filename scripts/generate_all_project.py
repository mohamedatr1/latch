"""Generate a single-file snapshot of the whole project: all_project_latch.md.

Walks the repository and concatenates every documentation and source file
into one Markdown file (table of contents + fenced code blocks), so the
project can be shared/reviewed as a single artifact.

Excludes caches and temporary/build artifacts:
  directories: .git, .venv, .local, node_modules, dist, build, target,
               __pycache__, .pytest_cache, .mypy_cache, .ruff_cache,
               .tox, *.egg-info
  files:       the output file itself, *.pyc/*.pyo, *.tsbuildinfo, *.log,
               and generated lockfiles (package-lock.json, yarn.lock,
               pnpm-lock.yaml) unless --include-lockfiles is passed
  binaries:    any file that does not decode as UTF-8 text

Usage:
    python scripts/generate_all_project.py [--output PATH] [--root PATH]
                                           [--include-lockfiles]
"""

from __future__ import annotations

import argparse
import sys
from datetime import UTC, datetime
from pathlib import Path

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    ".local",
    "node_modules",
    "dist",
    "build",
    "target",
    ".next",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".tox",
}

TEXT_SUFFIXES = {
    ".py",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".mjs",
    ".cjs",
    ".json",
    ".md",
    ".yml",
    ".yaml",
    ".toml",
    ".ini",
    ".cfg",
    ".sh",
    ".ps1",
    ".css",
    ".html",
    ".sql",
    ".txt",
    ".service",
}

TEXT_FILENAMES = {".gitignore", ".env.example", ".dockerignore"}

LOCKFILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}

SKIP_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".tsbuildinfo",
    ".log",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".ico",
    ".woff",
    ".woff2",
}


def fence_for(content: str) -> str:
    """Pick a backtick fence longer than any run inside the content."""
    longest = 0
    run = 0
    for ch in content:
        run = run + 1 if ch == "`" else 0
        longest = max(longest, run)
    return "`" * max(3, longest + 1)


def language_for(path: Path) -> str:
    suffix = path.suffix.lstrip(".").lower()
    mapping = {"yml": "yaml", "ps1": "powershell", "sh": "bash", "md": "markdown"}
    return mapping.get(suffix, suffix)


def collect(root: Path, output: Path, include_lockfiles: bool) -> tuple[list[Path], int]:
    files: list[Path] = []
    skipped_binary = 0
    for path in sorted(root.rglob("*")):
        if any(part in EXCLUDED_DIRS or part.endswith(".egg-info") for part in path.relative_to(root).parts):
            continue
        if path.is_dir():
            continue
        if path.resolve() == output.resolve():
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        if path.name in LOCKFILES and not include_lockfiles:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in TEXT_FILENAMES:
            continue
        try:
            path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            skipped_binary += 1
            continue
        files.append(path)
    return files, skipped_binary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="repository root (default: parent of scripts/)")
    parser.add_argument("--output", default=None, help="output file (default: <root>/all_project_latch.md)")
    parser.add_argument("--include-lockfiles", action="store_true", help="include generated lockfiles")
    args = parser.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    output = Path(args.output).resolve() if args.output else root / "all_project_latch.md"

    files, skipped_binary = collect(root, output, args.include_lockfiles)

    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    lines: list[str] = [
        "# Latch — complete project snapshot",
        "",
        f"Generated: {generated_at} by `scripts/generate_all_project.py`.",
        "",
        "Excludes caches and temporary/build artifacts: `.git`, `.venv`, `.local`,",
        "`node_modules`, `dist`, `build`, `__pycache__`, `.pytest_cache`, `.mypy_cache`,",
        "`.ruff_cache`, `*.egg-info`, `*.pyc`, `*.tsbuildinfo`, `*.log`, binary files,",
        "and generated lockfiles (pass `--include-lockfiles` to include them).",
        "",
        f"Files included: **{len(files)}** (binary files skipped: {skipped_binary}).",
        "",
        "## Contents",
        "",
    ]
    for path in files:
        rel = path.relative_to(root).as_posix()
        lines.append(f"- [`{rel}`](#{rel})")
    lines.append("")

    total_lines = 0
    for path in files:
        rel = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        fence = fence_for(content)
        lines.append(f"## {rel}")
        lines.append("")
        lines.append(fence + language_for(path))
        lines.append(content.rstrip("\n"))
        lines.append(fence)
        lines.append("")
        total_lines += content.count("\n") + 1

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    size_mb = output.stat().st_size / (1024 * 1024)
    print(f"wrote {output} ({len(files)} files, {total_lines} content lines, {size_mb:.2f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

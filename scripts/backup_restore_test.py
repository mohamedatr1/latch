"""Backup/restore verification.

pg_dump the source database (default latch_test at 127.0.0.1:5433), restore
into a scratch database (latch_restore_test), and compare row counts for the
core tables. Tools are located via $PGBIN, PATH, or the `pgserver` pip
package bundled in the dev venv. Exit 77 = tools unavailable (not a pass).
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


def find_tools() -> dict[str, str] | None:
    candidates: list[Path] = []
    if os.environ.get("PGBIN"):
        candidates.append(Path(os.environ["PGBIN"]))
    found_path = shutil.which("pg_dump")
    if found_path:
        candidates.append(Path(found_path).parent)
    try:
        import pgserver

        candidates.append(Path(pgserver.__file__).parent / "pginstall" / "bin")
    except Exception:
        pass
    for cand in candidates:
        tools = {
            name: str(cand / f"{name}.exe") if Path(cand / f"{name}.exe").exists() else str(cand / name)
            for name in ("pg_dump", "pg_restore", "psql", "createdb", "dropdb")
        }
        if all(Path(p).exists() for p in tools.values()):
            return tools
    return None


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def count_rows(psql: str, db: str, host: str, port: str, user: str, table: str) -> int:
    out = run(
        [
            psql,
            "-h",
            host,
            "-p",
            port,
            "-U",
            user,
            "-d",
            db,
            "-t",
            "-A",
            "-c",
            f"SELECT count(*) FROM {table}",
        ]
    )
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip())
    return int(out.stdout.strip())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default="5433")
    parser.add_argument("--user", default="latch")
    parser.add_argument("--source", default="latch_test")
    parser.add_argument("--restore", default="latch_restore_test")
    args = parser.parse_args()

    tools = find_tools()
    if tools is None:
        print("SKIP: PostgreSQL client tools not found (set PGBIN, add to PATH, or install pgserver).")
        return 77

    tables = [
        "tenants",
        "users",
        "workflow_definitions",
        "workflow_runs",
        "activity_runs",
        "execution_events",
        "outbox_events",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        dump = str(Path(tmp) / "latch.dump")
        out = run(
            [
                tools["pg_dump"],
                "-h",
                args.host,
                "-p",
                args.port,
                "-U",
                args.user,
                "-Fc",
                "-f",
                dump,
                args.source,
            ]
        )
        if out.returncode != 0:
            print("pg_dump failed:", out.stderr)
            return 1
        run([tools["dropdb"], "-h", args.host, "-p", args.port, "-U", args.user, "--if-exists", args.restore])
        out = run([tools["createdb"], "-h", args.host, "-p", args.port, "-U", args.user, args.restore])
        if out.returncode != 0:
            print("createdb failed:", out.stderr)
            return 1
        out = run(
            [tools["pg_restore"], "-h", args.host, "-p", args.port, "-U", args.user, "-d", args.restore, dump]
        )
        if (
            out.returncode not in (0, 1)
            or "error" in out.stderr.lower()
            and "warning" not in out.stderr.lower()
        ):
            # pg_restore exits 1 on non-fatal issues; verify by counts below.
            print("pg_restore reported:", out.returncode, out.stderr[:500])
        result = {}
        ok = True
        for table in tables:
            src = count_rows(tools["psql"], args.source, args.host, args.port, args.user, table)
            dst = count_rows(tools["psql"], args.restore, args.host, args.port, args.user, table)
            result[table] = {"source": src, "restored": dst, "match": src == dst}
            ok = ok and src == dst
        print("backup/restore verification:", "PASS" if ok else "FAIL")
        for table, row in result.items():
            print(f"  {table}: source={row['source']} restored={row['restored']} match={row['match']}")
        return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

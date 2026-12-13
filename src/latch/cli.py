"""Latch command-line interface.

Examples:
    latch --api-key latch_... health --json
    latch --api-key latch_... workflows list
    latch --api-key latch_... runs start my-workflow --input '{"text":"hi"}'
    latch --api-key latch_... runs get <run-id>
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from latch_sdk import LatchClient, LatchError


def _print(data: Any, as_json: bool) -> None:
    if as_json:
        print(json.dumps(data, indent=2, default=str))
        return
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, dict | list):
                print(f"{key}: {json.dumps(value, default=str)[:300]}")
            else:
                print(f"{key}: {value}")
    elif isinstance(data, list):
        if not data:
            print("(empty)")
        for row in data:
            if isinstance(row, dict):
                ident = row.get("id") or row.get("worker_id") or row.get("workflow_id") or ""
                label = (
                    row.get("status") or row.get("name") or row.get("email") or row.get("event_type") or ""
                )
                print(f"{ident}  {label}".strip())
            else:
                print(row)
    else:
        print(data)


def build_parser() -> argparse.ArgumentParser:
    from latch import __version__

    parser = argparse.ArgumentParser(prog="latch", description="Latch durable workflow CLI")
    parser.add_argument("--version", action="version", version=f"latch {__version__}")
    parser.add_argument("--base-url", default=os.environ.get("LATCH_URL", "http://localhost:8000"))
    parser.add_argument("--api-key", default=os.environ.get("LATCH_API_KEY"))
    parser.add_argument("--token", default=os.environ.get("LATCH_TOKEN"))
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("health")
    sub.add_parser("me")
    sub.add_parser("diagnostics")

    wf = sub.add_parser("workflows")
    wf_sub = wf.add_subparsers(dest="wf_command", required=True)
    wf_sub.add_parser("list")
    create = wf_sub.add_parser("create")
    create.add_argument("--file", required=True, help="JSON file with a definition payload")
    get = wf_sub.add_parser("get")
    get.add_argument("workflow_id")

    runs = sub.add_parser("runs")
    runs_sub = runs.add_subparsers(dest="run_command", required=True)
    rlist = runs_sub.add_parser("list")
    rlist.add_argument("--status")
    rlist.add_argument("--workflow")
    rget = runs_sub.add_parser("get")
    rget.add_argument("run_id")
    rstart = runs_sub.add_parser("start")
    rstart.add_argument("workflow_id")
    rstart.add_argument("--input", default="{}", help="JSON object")
    rstart.add_argument("--version", type=int)
    rstart.add_argument("--idempotency-key")
    rcancel = runs_sub.add_parser("cancel")
    rcancel.add_argument("run_id")
    rretry = runs_sub.add_parser("retry")
    rretry.add_argument("run_id")
    revents = runs_sub.add_parser("events")
    revents.add_argument("run_id")

    sub.add_parser("workers")

    queue = sub.add_parser("queue")
    queue.add_argument("--dead-letter", action="store_true")

    sub.add_parser("usage")

    keys = sub.add_parser("keys")
    keys_sub = keys.add_subparsers(dest="key_command", required=True)
    keys_sub.add_parser("list")
    kcreate = keys_sub.add_parser("create")
    kcreate.add_argument("--name", required=True)
    kcreate.add_argument("--role", default="operator")
    knevoke = keys_sub.add_parser("revoke")
    knevoke.add_argument("key_id")
    return parser


def main(argv: list[str] | None = None) -> int:
    # Accept --json anywhere on the command line (before or after subcommands).
    raw = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in raw
    raw = [a for a in raw if a != "--json"]
    args = build_parser().parse_args(raw)
    args.json = as_json or args.json
    client = LatchClient(args.base_url, api_key=args.api_key, token=args.token)
    try:
        if args.command == "health":
            _print(client.health(), args.json)
        elif args.command == "me":
            _print(client.me(), args.json)
        elif args.command == "diagnostics":
            report = {
                "live": client.health(),
                "queue": client.queue_health(),
                "usage": client.usage(),
                "workers": client.list_workers(),
            }
            _print(report, args.json)
        elif args.command == "workflows":
            if args.wf_command == "list":
                _print(client.list_definitions(), args.json)
            elif args.wf_command == "create":
                with open(args.file, encoding="utf-8") as fh:
                    payload = json.load(fh)
                _print(client.create_definition(**payload), args.json)
            elif args.wf_command == "get":
                _print(client.get_workflow(args.workflow_id), args.json)
        elif args.command == "runs":
            if args.run_command == "list":
                _print(client.list_runs(status=args.status, workflow_id=args.workflow), args.json)
            elif args.run_command == "get":
                _print(client.get_run(args.run_id), args.json)
            elif args.run_command == "start":
                _print(
                    client.start_run(
                        args.workflow_id,
                        input=json.loads(args.input),
                        version=args.version,
                        idempotency_key=args.idempotency_key,
                    ),
                    args.json,
                )
            elif args.run_command == "cancel":
                _print(client.cancel_run(args.run_id), args.json)
            elif args.run_command == "retry":
                _print(client.retry_run(args.run_id), args.json)
            elif args.run_command == "events":
                _print(client.run_events(args.run_id), args.json)
        elif args.command == "workers":
            _print(client.list_workers(), args.json)
        elif args.command == "queue":
            _print(client.dead_letter() if args.dead_letter else client.queue_health(), args.json)
        elif args.command == "usage":
            _print(client.usage(), args.json)
        elif args.command == "keys":
            if args.key_command == "list":
                _print(client.list_api_keys(), args.json)
            elif args.key_command == "create":
                _print(client.create_api_key(args.name, role=args.role), args.json)
            elif args.key_command == "revoke":
                client.revoke_api_key(args.key_id)
                _print({"revoked": args.key_id}, args.json)
        return 0
    except LatchError as exc:
        print(
            json.dumps({"error": {"status": exc.status, "code": exc.code, "message": exc.message}}),
            file=sys.stderr,
        )
        return 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())

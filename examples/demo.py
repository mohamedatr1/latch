"""End-to-end demo against a running API + worker.

Usage:
  1. Start API:   latch-server
  2. Start worker: python examples/sample_worker.py
  3. Run:         python examples/demo.py

Bootstraps a tenant if the server is empty, defines a workflow, starts a
run with an idempotency key, and polls until completion.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from latch_sdk import LatchClient, LatchError  # noqa: E402

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"


def main() -> int:
    client = LatchClient(BASE)
    try:
        health = client.health()
        print("health:", health)
        try:
            boot = client.bootstrap("Demo Corp", "demo-corp", "admin@demo.test", "demo-password-1")
            print("bootstrapped tenant:", boot["tenant"]["slug"])
            # Bootstrap is a browser-style flow (cookie); machine clients
            # obtain a bearer token explicitly via the token endpoint.
        except LatchError as exc:
            if exc.code != "BOOTSTRAP_CLOSED":
                raise
            print("logged in to existing tenant")
        login = client.login("demo-corp", "admin@demo.test", "demo-password-1")
        client.set_token(login["access_token"])

        definition = client.create_definition(
            "greet-and-shout",
            "Greet and shout",
            activities=[
                {"id": "greet", "type": "greet", "input": {"name": "latch"}},
                {"id": "shout", "type": "upper", "input": {"text": "done"}, "depends_on": ["greet"]},
                {"id": "pause", "type": "sleep", "input": {"seconds": 0.2}, "depends_on": ["shout"]},
            ],
        )
        print(f"definition v{definition['version']} created")

        run = client.start_run("greet-and-shout", idempotency_key="demo-run-1")
        print("run started:", run["id"], run["status"])
        again = client.start_run("greet-and-shout", idempotency_key="demo-run-1")
        assert again["id"] == run["id"], "idempotent duplicate must return same run"

        finished = client.wait_for_run(run["id"], timeout_seconds=120)
        print("run finished:", finished["status"])
        print("output:", finished["output"])
        print("events:", len(client.run_events(run["id"])))
        return 0 if finished["status"] == "COMPLETED" else 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())

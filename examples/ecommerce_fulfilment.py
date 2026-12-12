"""Realistic company example: e-commerce order fulfilment on Latch.

Scenario — "Acme Store" (an online shop) processes order #1001:

    validate_order ──► reserve_inventory ──► charge_payment ──► pack_order
                                                              └─► schedule_shipment ──► send_confirmation

Activities run on a dedicated worker (this file's `--worker` mode) whose
handlers call *simulated* external systems (payment gateway, warehouse,
carrier). In a real deployment those handler bodies call Stripe/the WMS/
the carrier API — the Latch workflow definition, retries, leases and
idempotency stay exactly the same. Note `charge_payment`: it fails
transiently on attempt 1 (gateway timeout) and succeeds on attempt 2, and
it deduplicates by an idempotency key derived from the run — this is the
pattern that makes at-least-once delivery safe for payments.

Run it (API + PostgreSQL must be up; defaults match the dev services):
    python examples/ecommerce_fulfilment.py

Env: LATCH_URL (default http://127.0.0.1:8010), DATABASE_URL (worker),
     LATCH_TENANT_SLUG / LATCH_EMAIL / LATCH_PASSWORD (default: the local
     `mohamed` tenant created during development).

Worker-pool note: workers must register every activity type they might
claim (an unregistered type fails permanently as UNKNOWN_HANDLER). Run this
example with only its own worker claiming `shop.*` — e.g. stop other global
workers first, or scope this worker with LATCH_TENANT_ID (done for you here)
and keep other workers tenant-scoped to other tenants.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


# ---------------------------------------------------------------------------
# Worker mode: python examples/ecommerce_fulfilment.py --worker
# ---------------------------------------------------------------------------

if "--worker" in sys.argv:
    import asyncio

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from integrations import CarrierClient, StripePaymentClient, WarehouseClient

    from latch.domain import PermanentError, TransientError
    from latch.worker import build_default_worker

    _payment_ledger: dict[str, dict] = {}  # stands in for the gateway's idempotency store

    # Real provider clients when configured via env; otherwise simulated.
    _stripe = (
        StripePaymentClient(
            os.environ.get("STRIPE_API_URL", "https://api.stripe.com"),
            os.environ["STRIPE_SECRET_KEY"],
        )
        if os.environ.get("STRIPE_SECRET_KEY")
        else None
    )
    _warehouse = (
        WarehouseClient(os.environ["WAREHOUSE_API_URL"], os.environ["WAREHOUSE_API_KEY"])
        if os.environ.get("WAREHOUSE_API_URL") and os.environ.get("WAREHOUSE_API_KEY")
        else None
    )
    _carrier = (
        CarrierClient(os.environ["CARRIER_API_URL"], os.environ["CARRIER_API_KEY"])
        if os.environ.get("CARRIER_API_URL") and os.environ.get("CARRIER_API_KEY")
        else None
    )

    async def validate_order(input_data, ctx):
        order = input_data.get("_run_input", {})
        items = order.get("items") or []
        total = order.get("total_cents", 0)
        if not items or total <= 0:
            raise PermanentError("order has no items or a non-positive total")
        return {
            "order_id": order.get("order_id"),
            "customer_email": order.get("customer_email"),
            "item_count": len(items),
            "total_cents": total,
        }

    async def reserve_inventory(input_data, ctx):
        validated = input_data.get("_dependencies", {}).get("validate_order", {})
        items = input_data.get("_run_input", {}).get("items", [])
        if _warehouse is not None:
            for item in items:
                if not await _warehouse.check_stock(item.get("sku", "")):
                    raise PermanentError(f"sku {item.get('sku')} is out of stock")
            return await _warehouse.reserve(order_id=validated.get("order_id"), items=items)
        for item in items:  # simulated warehouse stock check
            if item.get("sku") == "OUT-OF-STOCK":
                raise PermanentError(f"sku {item['sku']} is out of stock")
        return {
            "reservation_id": f"RSV-{validated.get('order_id')}",
            "warehouse": "EU-CENTRAL-1",
            "order_id": validated.get("order_id"),
        }

    async def charge_payment(input_data, ctx):
        # Idempotency: the gateway keys charges on our key, so a redelivery
        # after a crash returns the original charge instead of double-charging.
        key = f"{ctx.run_id}:charge_payment"
        if _stripe is not None:
            return await _stripe.charge(
                amount_cents=int(input_data.get("amount_cents", 0)),
                currency="USD",
                idempotency_key=key,
                description=f"Acme Store order {input_data.get('_run_input', {}).get('order_id')}",
            )
        if key in _payment_ledger:
            return _payment_ledger[key]
        if ctx.attempt == 1:
            raise TransientError("payment gateway timeout (simulated)")
        charge = {
            "charge_id": f"ch_{ctx.run_id.hex[:12]}",
            "status": "paid",
            "amount_cents": input_data.get("amount_cents"),
            "currency": "USD",
        }
        _payment_ledger[key] = charge
        return charge

    async def pack_order(input_data, ctx):
        return {"parcel_id": f"PARCEL-{ctx.run_id.hex[:8]}", "weight_kg": 1.8}

    async def schedule_shipment(input_data, ctx):
        if _carrier is not None:
            deps = input_data.get("_dependencies", {})
            parcel_id = deps.get("pack_order", {}).get("parcel_id")
            order_id = input_data.get("_run_input", {}).get("order_id")
            return await _carrier.create_shipment(order_id=order_id, parcel_id=parcel_id)
        await asyncio.sleep(0.2)  # simulated carrier API latency
        return {"tracking_code": f"TRK-{ctx.run_id.hex[:10]}", "carrier": "DHL"}

    async def send_confirmation(input_data, ctx):
        order = input_data.get("_run_input", {})
        deps = input_data.get("_dependencies", {})
        return {
            "channel": "email",
            "to": order.get("customer_email"),
            "subject": f"Order {order.get('order_id')} shipped",
            "tracking_code": deps.get("schedule_shipment", {}).get("tracking_code"),
        }

    def _worker_main() -> None:
        worker = build_default_worker()
        for name, fn in {
            "shop.validate_order": validate_order,
            "shop.reserve_inventory": reserve_inventory,
            "shop.charge_payment": charge_payment,
            "shop.pack_order": pack_order,
            "shop.schedule_shipment": schedule_shipment,
            "shop.send_confirmation": send_confirmation,
        }.items():
            worker.registry.register(name, fn)
        asyncio.run(worker.run_forever())


# ---------------------------------------------------------------------------
# Client mode: define the workflow, start the order run, watch it complete
# ---------------------------------------------------------------------------

WORKFLOW = {
    "workflow_id": "order-fulfilment",
    "name": "Acme Store — order fulfilment",
    "timeout_seconds": 3600,
    "activities": [
        {"id": "validate_order", "type": "shop.validate_order"},
        {
            "id": "reserve_inventory",
            "type": "shop.reserve_inventory",
            "depends_on": ["validate_order"],
        },
        {
            "id": "charge_payment",
            "type": "shop.charge_payment",
            "depends_on": ["reserve_inventory"],
            "input": {"amount_cents": 25999},
            "max_attempts": 3,
            "retry": {"initial_delay_seconds": 0.5, "max_delay_seconds": 4, "multiplier": 2, "jitter": 0.1},
        },
        {"id": "pack_order", "type": "shop.pack_order", "depends_on": ["charge_payment"]},
        {
            "id": "schedule_shipment",
            "type": "shop.schedule_shipment",
            "depends_on": ["pack_order"],
        },
        {
            "id": "send_confirmation",
            "type": "shop.send_confirmation",
            "depends_on": ["schedule_shipment"],
        },
    ],
}

ORDER = {
    "order_id": "1001",
    "customer_email": "customer@example.com",
    "total_cents": 25999,
    "items": [
        {"sku": "KB-78", "qty": 1},
        {"sku": "MSE-42", "qty": 2},
    ],
}


def _client_main() -> int:
    from latch_sdk import LatchClient

    base = os.environ.get("LATCH_URL", "http://127.0.0.1:8010")
    slug = os.environ.get("LATCH_TENANT_SLUG", "mohamed")
    email = os.environ.get("LATCH_EMAIL", "crisxr40@gmail.com")
    password = os.environ.get("LATCH_PASSWORD", "LatchPass2026!")

    client = LatchClient(base)
    login = client.login(slug, email, password)
    tenant_id = login["tenant"]["id"]
    client.set_token(login["access_token"])
    print(f"signed in: tenant={login['tenant']['slug']} user={login['user']['email']}")

    env = {
        **os.environ,
        "DATABASE_URL": os.environ.get("DATABASE_URL", "postgresql+psycopg://latch@127.0.0.1:5433/latch"),
        "LATCH_TENANT_ID": tenant_id,
        "LATCH_LEASE_SECONDS": "10",
        "LATCH_HEARTBEAT_SECONDS": "3",
    }
    worker = subprocess.Popen(
        [sys.executable, str(Path(__file__).resolve()), "--worker"],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        time.sleep(3)  # worker registration/heartbeat
        definition = client.create_definition(**WORKFLOW)
        print(f"definition published: {definition['workflow_id']} v{definition['version']}")

        # Idempotent submission: re-running this script cannot double-charge.
        # (Override with LATCH_IDEMPOTENCY_KEY to submit a fresh order.)
        run = client.start_run(
            "order-fulfilment",
            version=definition["version"],
            input=ORDER,
            idempotency_key=os.environ.get("LATCH_IDEMPOTENCY_KEY", "acme-order-1001"),
        )
        print(f"run started: {run['id']} status={run['status']}")
        finished = client.wait_for_run(run["id"], timeout_seconds=180, poll_seconds=0.5)
        print(f"run finished: {finished['status']}")
        for activity_id, output in (finished["output"] or {}).items():
            print(f"  {activity_id}: {output}")
        events = client.run_events(run["id"])
        payment_attempts = [e for e in events if e["type"] == "activity.retry_scheduled"]
        print(f"timeline events: {len(events)} (payment retries scheduled: {len(payment_attempts)})")
        return 0 if finished["status"] == "COMPLETED" else 1
    finally:
        client.close()
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(worker.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        else:
            worker.kill()


if __name__ == "__main__":
    if "--worker" in sys.argv:
        _worker_main()
        raise SystemExit(0)
    raise SystemExit(_client_main())

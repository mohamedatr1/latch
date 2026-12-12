import sys
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "examples"))

from integrations import CarrierClient, StripePaymentClient, WarehouseClient  # noqa: E402

from latch.domain import PermanentError, TransientError  # noqa: E402


def _client(handler):
    return httpx.MockTransport(handler)


@pytest.mark.asyncio
async def test_stripe_charge_sends_idempotency_and_auth():
    seen = {}

    def handler(request):
        seen["auth"] = request.headers.get("Authorization")
        seen["idem"] = request.headers.get("Idempotency-Key")
        seen["body"] = request.content.decode()
        return httpx.Response(200, json={"id": "ch_123", "status": "succeeded"})

    client = StripePaymentClient("https://api.stripe.com", "sk_test_x", transport=_client(handler))
    result = await client.charge(amount_cents=25999, currency="usd", idempotency_key="run-1:charge")
    assert result == {
        "charge_id": "ch_123",
        "status": "succeeded",
        "amount_cents": 25999,
        "currency": "USD",
    }
    assert seen["auth"] == "Bearer sk_test_x"
    assert seen["idem"] == "run-1:charge"
    assert "amount=25999" in seen["body"] and "currency=usd" in seen["body"]


@pytest.mark.asyncio
async def test_stripe_declined_is_permanent_5xx_is_transient():
    declined = StripePaymentClient(
        "https://api.stripe.com",
        "sk",
        transport=_client(lambda r: httpx.Response(402, json={"error": {"code": "card_declined"}})),
    )
    with pytest.raises(PermanentError):
        await declined.charge(amount_cents=100, currency="usd", idempotency_key="k1")

    down = StripePaymentClient(
        "https://api.stripe.com",
        "sk",
        transport=_client(lambda r: httpx.Response(503, text="down")),
    )
    with pytest.raises(TransientError):
        await down.charge(amount_cents=100, currency="usd", idempotency_key="k2")


@pytest.mark.asyncio
async def test_warehouse_reserve_and_stock():
    def handler(request):
        if request.url.path == "/reservations":
            return httpx.Response(201, json={"reservation_id": "RSV-9", "warehouse": "W2"})
        return httpx.Response(200, json={"available": True})

    client = WarehouseClient("https://warehouse.example", "key", transport=_client(handler))
    assert await client.check_stock("KB-78") is True
    out = await client.reserve(order_id="1001", items=[{"sku": "KB-78", "qty": 1}])
    assert out["reservation_id"] == "RSV-9" and out["order_id"] == "1001"


@pytest.mark.asyncio
async def test_carrier_shipment():
    client = CarrierClient(
        "https://carrier.example",
        "key",
        transport=_client(lambda r: httpx.Response(201, json={"tracking_code": "TRK-1", "carrier": "UPS"})),
    )
    out = await client.create_shipment(order_id="1001", parcel_id="P-1")
    assert out == {"tracking_code": "TRK-1", "carrier": "UPS"}

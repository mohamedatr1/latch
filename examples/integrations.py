"""Real provider clients for the e-commerce example handlers.

These talk to actual HTTP APIs when configured via environment variables:

- Payments: Stripe-compatible ``POST /v1/charges`` with Bearer auth and an
  ``Idempotency-Key`` header (Stripe deduplicates retries on this key, which
  is what makes at-least-once worker delivery safe for charging cards).
  Set ``STRIPE_SECRET_KEY`` (and optionally ``STRIPE_API_URL``).
- Warehouse: ``POST /reservations`` + ``GET /stock/{sku}`` with a bearer API
  key. Set ``WAREHOUSE_API_URL`` + ``WAREHOUSE_API_KEY``.
- Carrier: ``POST /shipments`` with a bearer API key.
  Set ``CARRIER_API_URL`` + ``CARRIER_API_KEY``.

Without configuration the example handlers fall back to local simulated
behavior (same return shapes), so the example runs end-to-end anywhere.
Error mapping is deliberate: provider 4xx (except 429) = PermanentError,
429/5xx/network = TransientError (retry with backoff).
"""

from __future__ import annotations

from typing import Any

import httpx

from latch.domain import PermanentError, TransientError


def _map_status(action: str, resp: httpx.Response) -> None:
    if 200 <= resp.status_code < 300:
        return
    detail = resp.text[:300]
    if resp.status_code == 429 or resp.status_code >= 500:
        raise TransientError(f"{action} failed HTTP {resp.status_code}: {detail}")
    raise PermanentError(f"{action} rejected HTTP {resp.status_code}: {detail}")


class StripePaymentClient:
    """Minimal Stripe-compatible charges client (real API shape)."""

    def __init__(self, base_url: str, secret_key: str, transport: httpx.AsyncBaseTransport | None = None):
        self._base = base_url.rstrip("/")
        self._key = secret_key
        self._transport = transport

    async def charge(
        self, *, amount_cents: int, currency: str, idempotency_key: str, description: str = ""
    ) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.post(
                    "/v1/charges",
                    data={
                        "amount": amount_cents,
                        "currency": currency.lower(),
                        "description": description or "Latch order payment",
                    },
                    headers={
                        "Authorization": f"Bearer {self._key}",
                        "Idempotency-Key": idempotency_key,
                    },
                )
        except httpx.HTTPError as exc:
            raise TransientError(f"payment gateway unreachable: {exc}") from exc
        _map_status("charge", resp)
        payload = resp.json()
        return {
            "charge_id": payload.get("id"),
            "status": payload.get("status", "paid"),
            "amount_cents": amount_cents,
            "currency": currency.upper(),
        }


class WarehouseClient:
    def __init__(self, base_url: str, api_key: str, transport: httpx.AsyncBaseTransport | None = None):
        self._base = base_url.rstrip("/")
        self._key = api_key
        self._transport = transport

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._key}"}

    async def reserve(self, *, order_id: str, items: list[dict[str, Any]]) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.post(
                    "/reservations", json={"order_id": order_id, "items": items}, headers=self._headers()
                )
        except httpx.HTTPError as exc:
            raise TransientError(f"warehouse unreachable: {exc}") from exc
        _map_status("reserve", resp)
        payload = resp.json()
        return {
            "reservation_id": payload.get("reservation_id"),
            "warehouse": payload.get("warehouse", "EU-CENTRAL-1"),
            "order_id": order_id,
        }

    async def check_stock(self, sku: str) -> bool:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.get(f"/stock/{sku}", headers=self._headers())
        except httpx.HTTPError as exc:
            raise TransientError(f"warehouse unreachable: {exc}") from exc
        _map_status("check_stock", resp)
        return bool(resp.json().get("available"))


class CarrierClient:
    def __init__(self, base_url: str, api_key: str, transport: httpx.AsyncBaseTransport | None = None):
        self._base = base_url.rstrip("/")
        self._key = api_key
        self._transport = transport

    async def create_shipment(self, *, order_id: str, parcel_id: str) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(
                base_url=self._base, transport=self._transport, timeout=15
            ) as client:
                resp = await client.post(
                    "/shipments",
                    json={"order_id": order_id, "parcel_id": parcel_id},
                    headers={"Authorization": f"Bearer {self._key}"},
                )
        except httpx.HTTPError as exc:
            raise TransientError(f"carrier unreachable: {exc}") from exc
        _map_status("create_shipment", resp)
        payload = resp.json()
        return {
            "tracking_code": payload.get("tracking_code"),
            "carrier": payload.get("carrier", "DHL"),
        }

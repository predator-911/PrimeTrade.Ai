"""Order service to prepare order payloads and execute them via Binance client."""

from __future__ import annotations

from decimal import Decimal
from typing import Any

from .client import BinanceFuturesClient


class OrderService:
    """Service layer for creating market, limit, and stop-limit futures orders."""

    def __init__(self, client: BinanceFuturesClient) -> None:
        self.client = client

    @staticmethod
    def _decimal_to_str(value: Decimal | None) -> str | None:
        return format(value, "f") if value is not None else None

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: Decimal,
        price: Decimal | None = None,
        stop_price: Decimal | None = None,
    ) -> dict[str, Any]:
        """Build order payload and submit to Binance Futures Testnet."""
        payload: dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": self._decimal_to_str(quantity),
        }

        if order_type == "LIMIT":
            payload["price"] = self._decimal_to_str(price)
            payload["timeInForce"] = "GTC"

        if order_type == "STOP_LOSS_LIMIT":
            payload["price"] = self._decimal_to_str(price)
            payload["stopPrice"] = self._decimal_to_str(stop_price)
            payload["timeInForce"] = "GTC"

        return self.client.create_order(payload)

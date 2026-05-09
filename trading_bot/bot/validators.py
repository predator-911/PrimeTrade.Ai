"""Input validation helpers for CLI order parameters."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LOSS_LIMIT"}


def normalize_symbol(symbol: str) -> str:
    """Normalize and validate symbol format."""
    cleaned = symbol.strip().upper()
    if not cleaned or len(cleaned) < 6:
        raise ValueError("Symbol must be a valid Binance pair, e.g., BTCUSDT.")
    return cleaned


def normalize_side(side: str) -> str:
    """Normalize and validate order side."""
    normalized = side.strip().upper()
    if normalized not in VALID_SIDES:
        raise ValueError(f"Side must be one of: {', '.join(sorted(VALID_SIDES))}.")
    return normalized


def normalize_order_type(order_type: str) -> str:
    """Normalize and validate order type."""
    normalized = order_type.strip().upper()
    if normalized not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Type must be one of: {', '.join(sorted(VALID_ORDER_TYPES))}."
        )
    return normalized


def parse_positive_decimal(value: str | float, field_name: str) -> Decimal:
    """Parse a positive decimal value."""
    try:
        decimal_value = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{field_name} must be a number.") from exc

    if decimal_value <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")
    return decimal_value


def validate_order_constraints(
    order_type: str,
    price: str | float | None,
    stop_price: str | float | None,
) -> None:
    """Validate required fields by order type."""
    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT orders.")

    if order_type == "STOP_LOSS_LIMIT":
        if price is None:
            raise ValueError("Price is required for STOP_LOSS_LIMIT orders.")
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_LOSS_LIMIT orders.")

"""Typer CLI entrypoint for Binance Futures Testnet trading bot."""

from __future__ import annotations

import json
from typing import Optional

import typer
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import (
    normalize_order_type,
    normalize_side,
    normalize_symbol,
    parse_positive_decimal,
    validate_order_constraints,
)

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")


@app.command("place-order")
def place_order(
    symbol: str = typer.Option(..., help="Trading pair symbol, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="Order side: BUY or SELL"),
    type: str = typer.Option(..., "--type", help="Order type: MARKET, LIMIT, STOP_LOSS_LIMIT"),
    quantity: str = typer.Option(..., help="Order quantity (must be > 0)"),
    price: Optional[str] = typer.Option(None, help="Required for LIMIT and STOP_LOSS_LIMIT"),
    stop_price: Optional[str] = typer.Option(None, "--stop-price", help="Required for STOP_LOSS_LIMIT"),
) -> None:
    """Place an order on Binance Futures Testnet."""
    try:
        normalized_symbol = normalize_symbol(symbol)
        normalized_side = normalize_side(side)
        normalized_type = normalize_order_type(type)

        validate_order_constraints(normalized_type, price, stop_price)

        parsed_quantity = parse_positive_decimal(quantity, "Quantity")
        parsed_price = parse_positive_decimal(price, "Price") if price is not None else None
        parsed_stop_price = (
            parse_positive_decimal(stop_price, "Stop price")
            if stop_price is not None
            else None
        )

        log_file = (
            "logs/market_order.log" if normalized_type == "MARKET" else "logs/limit_order.log"
        )
        client = BinanceFuturesClient(logger_name="trading_bot", log_file=log_file)
        service = OrderService(client)

        typer.echo("\n--- Order Summary ---")
        typer.echo(f"Symbol     : {normalized_symbol}")
        typer.echo(f"Side       : {normalized_side}")
        typer.echo(f"Type       : {normalized_type}")
        typer.echo(f"Quantity   : {parsed_quantity}")
        if parsed_price is not None:
            typer.echo(f"Price      : {parsed_price}")
        if parsed_stop_price is not None:
            typer.echo(f"Stop Price : {parsed_stop_price}")

        response = service.place_order(
            symbol=normalized_symbol,
            side=normalized_side,
            order_type=normalized_type,
            quantity=parsed_quantity,
            price=parsed_price,
            stop_price=parsed_stop_price,
        )

        typer.secho("\n✅ Order placed successfully.", fg=typer.colors.GREEN)
        typer.echo("\n--- Order Response ---")
        typer.echo(json.dumps(response, indent=2, default=str))

    except ValueError as exc:
        typer.secho(f"❌ Input validation error: {exc}", fg=typer.colors.RED)
        raise typer.Exit(code=1)
    except BinanceAPIException as exc:
        typer.secho(f"❌ Binance API error ({exc.status_code}): {exc.message}", fg=typer.colors.RED)
        raise typer.Exit(code=1)
    except BinanceRequestException as exc:
        typer.secho(f"❌ Network/request error: {exc}", fg=typer.colors.RED)
        raise typer.Exit(code=1)
    except Exception as exc:
        typer.secho(f"❌ Unexpected failure: {exc}", fg=typer.colors.RED)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()

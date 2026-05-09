"""Binance Futures client wrapper for handling API operations."""

from __future__ import annotations

import os
from typing import Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from .logging_config import get_logger


class BinanceFuturesClient:
    """Wrapper around python-binance Client configured for Futures Testnet."""

    TESTNET_URL = "https://testnet.binancefuture.com"

    def __init__(self, logger_name: str, log_file: str) -> None:
        load_dotenv()
        self.logger = get_logger(logger_name, log_file)

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError(
                "Missing BINANCE_API_KEY or BINANCE_API_SECRET in environment."
            )

        self.client = Client(api_key, api_secret, testnet=True)
        self.client.FUTURES_URL = f"{self.TESTNET_URL}/fapi"

    def create_order(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a USDT-M futures order and return Binance response."""
        self.logger.info("API Request | futures_create_order | payload=%s", payload)
        try:
            response: dict[str, Any] = self.client.futures_create_order(**payload)
            self.logger.info("API Response | futures_create_order | %s", response)
            return response
        except BinanceAPIException as exc:
            self.logger.error("Binance API error | status=%s | message=%s", exc.status_code, exc.message)
            raise
        except BinanceRequestException as exc:
            self.logger.error("Binance request/network error | %s", str(exc))
            raise
        except Exception as exc:  # Defensive fallback
            self.logger.exception("Unexpected error while creating order: %s", str(exc))
            raise

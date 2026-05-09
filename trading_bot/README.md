# Binance Futures Testnet Trading Bot (CLI)

A production-style Python CLI application that places **USDT-M Futures** orders on the Binance Futures Testnet.

## Features
- Place **MARKET** orders
- Place **LIMIT** orders
- Place **STOP_LOSS_LIMIT** orders (bonus)
- Supports **BUY** and **SELL**
- Validates CLI input before API calls
- Prints order summary, response, and success/failure messages
- Logs API requests, responses, and errors to log files

## Tech Stack
- Python 3.11
- `python-binance`
- `typer`
- `python-dotenv`
- standard `logging` module

## Project Structure
```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── logs/
│   ├── market_order.log
│   ├── limit_order.log
│
├── .env.example
├── cli.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup
1. Clone and enter project directory.
2. Create virtual environment:
   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create environment file:
   ```bash
   cp .env.example .env
   ```
5. Add your Binance Futures Testnet credentials to `.env`.

## How to Obtain Binance Futures Testnet API Keys
1. Visit: https://testnet.binancefuture.com
2. Sign in (or create a testnet account).
3. Open API Management.
4. Create an API key.
5. Copy values into `.env`:
   ```env
   BINANCE_API_KEY=...
   BINANCE_API_SECRET=...
   ```

## Usage
Run commands from `trading_bot/` root.

### MARKET Order
```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order
```bash
python cli.py place-order --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

### STOP-LOSS-LIMIT Order
```bash
python cli.py place-order --symbol BTCUSDT --side SELL --type STOP_LOSS_LIMIT --quantity 0.001 --price 64800 --stop-price 64900
```

## Sample Output
```text
--- Order Summary ---
Symbol     : BTCUSDT
Side       : BUY
Type       : MARKET
Quantity   : 0.001

✅ Order placed successfully.

--- Order Response ---
{
  "orderId": 123456789,
  "symbol": "BTCUSDT",
  "status": "FILLED"
}
```

## Assumptions
- You are using Binance **USDT-M Futures Testnet** endpoint.
- Quantity/price precision must satisfy Binance symbol filters.
- STOP_LOSS_LIMIT requires both `--price` and `--stop-price`.
- Internet access is available while executing trades.

## Logging
- Market order logs: `logs/market_order.log`
- Limit/stop-limit logs: `logs/limit_order.log`

# Binance Futures Testnet Trading Bot

A production-quality Python command-line interface (CLI) bot designed to place **MARKET**, **LIMIT**, and **STOP_LIMIT** orders on the **Binance USDT-M Futures Testnet** environment.

This project uses the official `python-binance` library and incorporates strict, custom input validation and robust error handling.

## Features

- **USDT-M Futures Testnet Integration**: Uses testnet endpoints to ensure safe testing of strategies.
- **Robust Input Validation**: Validates symbol, side, type, quantity, limit price, and trigger stop price before reaching the API.
- **Detailed JSON Logging**: Request and response objects are securely logged into rotating log files (`logs/trading.log`) following a clean pipe-delimited format.
- **Comprehensive Command Line Interface**: Clear, descriptive flags using `argparse`.
- **Hedge & One-way Position Modes**: Works seamlessly on accounts with default settings.
- **Stop-Limit Orders Support**: Allows conditional triggers via the `--type STOP_LIMIT` flag (bonus feature).

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py          # Marks bot as a Python package
│   ├── client.py            # Client wrapper for credentials & testnet connection checks
│   ├── orders.py            # Order placement helper functions (MARKET, LIMIT, STOP_LIMIT)
│   ├── validators.py        # Strict input validation checks & custom exceptions
│   ├── logging_config.py    # Rotating file logging configuration
│
├── cli.py                   # CLI entry point parsing flags and executing orders
├── .env.example             # Template file showing expected environment variables
├── README.md                # Documentation & Setup instructions
├── requirements.txt         # Package dependencies list
│
├── logs/
│   └── trading.log          # Rotated logger file storing bot actions
│
└── examples/
    ├── market_order_log.txt # Mock log output snippet for MARKET order
    └── limit_order_log.txt  # Mock log output snippet for LIMIT order
```

---

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repo_url>
   cd trading_bot
   ```

2. **Set up a Python virtual environment (Recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## Environment Setup

1. Register or log in to the [Binance Futures Testnet platform](https://testnet.binancefuture.com) to generate your API keys.
2. Create a `.env` file in the root directory:
   ```bash
   copy .env.example .env
   ```
3. Open `.env` and fill in your keys:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_SECRET_KEY=your_testnet_secret_key_here
   ```

---

## Running Examples

### 1. Market Order Example
Place a market buy order for `0.001 BTC`:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 2. Limit Order Example
Place a limit buy order for `0.001 BTC` at `$50,000`:
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### 3. Stop Limit Example (Bonus Feature)
Place a stop limit buy order for `0.001 BTC` triggering at `$49,000` with limit price `$48,950`:
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 48950 --stop-price 49000
```

---

## Output Format Examples

### Success
```text
====================================
ORDER REQUEST SUMMARY
====================================
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

====================================
ORDER RESPONSE
====================================
Order ID: 123456
Status: FILLED
Executed Qty: 0.001
Average Price: 49850.12

SUCCESS: Order executed.
```

### Validation Failure
```text
ERROR: Invalid quantity: -0.001. Quantity must be greater than 0.
```

### API Rejection Failure
```text
ERROR: Binance API rejected order.
Binance Error: Account has insufficient balance for requested action. (Code: -2019)
```

---

## Logging Format

All requests, responses, and errors are written to `logs/trading.log`:

```text
2025-01-01 12:00:00 | INFO | Request Sent: {"symbol": "BTCUSDT", "side": "BUY", "type": "MARKET", "quantity": 0.001}
2025-01-01 12:00:01 | INFO | Response Received: {"orderId": 123456, "status": "FILLED", "executedQty": "0.001", "avgPrice": "49850.12"}
2025-01-01 12:00:02 | ERROR | API Error: Account has insufficient balance for requested action. (Code: -2019)
```

---

## Assumptions & Design Choices

- **Client validation on init**: The bot checks network connectivity (using public ping) AND API key authenticity (using signed private account fetch) on start to prevent order failures due to expired keys.
- **Stop Limit mapping**: A stop limit order requires a triggering trigger price (`stopPrice`) and an execution price (`price`). In Binance Futures REST API, this corresponds to type `STOP` with both fields provided.
- **USDT-M Futures**: Testnet API is explicitly designated for USDT-Margined contracts. Symbol validation expects typical format standard for USDT quote assets (e.g. `BTCUSDT`).

---

## Screenshots & Visuals

*(Placeholder section for future application screenshots)*
- **CLI Execution Demo**: (Include screenshot here)
- **Binance Testnet Dashboard Logs**: (Include dashboard view screenshot here)

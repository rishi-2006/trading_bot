import sys
import argparse
from bot.logging_config import logger
from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order
from bot.validators import (
    ValidationError,
    validate_symbol,
    validate_quantity,
    validate_side,
    validate_order_type,
    validate_price,
    validate_stop_price
)
from binance.exceptions import BinanceAPIException
import requests

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot. Supports MARKET, LIMIT, and STOP_LIMIT orders."
    )
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side (BUY or SELL)")
    parser.add_argument("--type", required=True, help="Order type (MARKET, LIMIT, STOP_LIMIT)")
    parser.add_argument("--quantity", required=True, help="Quantity to trade (greater than 0)")
    parser.add_argument("--price", help="Limit execution price (required for LIMIT and STOP_LIMIT)")
    parser.add_argument("--stop-price", help="Trigger stop price (required for STOP_LIMIT)")
    
    args = parser.parse_args()

    # 1. Input Validation
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)
    except ValidationError as e:
        # Log and print friendly validation error
        logger.error(f"Validation Error: {str(e)}")
        print(f"ERROR: {str(e)}")
        sys.exit(1)

    # 2. Output Request Summary
    print("====================================")
    print("ORDER REQUEST SUMMARY")
    print("====================================")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {quantity}")
    if order_type in {"LIMIT", "STOP_LIMIT"}:
        print(f"Price: {price}")
    if order_type == "STOP_LIMIT":
        print(f"Stop Price: {stop_price}")
    print()

    # 3. Connection and Client Initialization
    try:
        client_wrapper = BinanceFuturesClient()
        client = client_wrapper.get_client()
    except (ValueError, ConnectionError) as e:
        # ValueError represents missing keys; ConnectionError represents network or credentials reject
        print(f"ERROR: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR: Client connection failed. Unexpected error: {str(e)}")
        sys.exit(1)

    # 4. Order Execution
    try:
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)
        elif order_type == "STOP_LIMIT":
            response = place_stop_limit_order(client, symbol, side, quantity, price, stop_price)
        else:
            raise ValueError(f"Unsupported order type: {order_type}")
        
        # 5. Parse and Print Response
        order_id = response.get("orderId") or response.get("algoId")
        status = response.get("status") or response.get("algoStatus")
        executed_qty = response.get("executedQty", "0.0")
        avg_price = response.get("avgPrice", "0.0")
        
        # If order type is LIMIT or STOP_LIMIT, and average price in response is 0,
        # fallback to printing the specified price to keep summary informative.
        try:
            if float(avg_price) == 0.0 and order_type in {"LIMIT", "STOP_LIMIT"}:
                avg_price = response.get("price", str(price))
        except (ValueError, TypeError):
            pass

        print("====================================")
        print("ORDER RESPONSE")
        print("====================================")
        print(f"Order ID: {order_id}")
        print(f"Status: {status}")
        print(f"Executed Qty: {executed_qty}")
        print(f"Average Price: {avg_price}")
        print()
        print("SUCCESS: Order executed.")

    except BinanceAPIException as e:
        print("ERROR: Binance API rejected order.")
        # Log details are handled in orders.py, let's output a user-friendly message
        print(f"Binance Error: {e.message} (Code: {e.code})")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print("ERROR: Binance API rejected order.")
        print(f"Network Error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print("ERROR: Binance API rejected order.")
        print(f"Unexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

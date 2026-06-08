import json
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger

def place_market_order(client: Client, symbol: str, side: str, quantity: float) -> dict:
    """
    Places a MARKET order on Binance USDT-M Futures Testnet.
    
    Args:
        client: The initialized binance.client.Client.
        symbol: The token symbol (e.g. 'BTCUSDT').
        side: Side of the trade ('BUY' or 'SELL').
        quantity: The order quantity.
        
    Returns:
        The dictionary response from the Binance API.
    """
    payload = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity
    }
    
    logger.info(f"Request Sent: {json.dumps(payload)}")
    
    try:
        response = client.futures_create_order(**payload)
        logger.info(f"Response Received: {json.dumps(response)}")
        return response
    except BinanceAPIException as e:
        logger.error(f"API Error: {e.message} (Code: {e.code})")
        raise e
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")
        raise e


def place_limit_order(client: Client, symbol: str, side: str, quantity: float, price: float) -> dict:
    """
    Places a LIMIT order on Binance USDT-M Futures Testnet.
    
    Args:
        client: The initialized binance.client.Client.
        symbol: The token symbol (e.g. 'BTCUSDT').
        side: Side of the trade ('BUY' or 'SELL').
        quantity: The order quantity.
        price: The limit execution price.
        
    Returns:
        The dictionary response from the Binance API.
    """
    payload = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC"
    }
    
    logger.info(f"Request Sent: {json.dumps(payload)}")
    
    try:
        response = client.futures_create_order(**payload)
        logger.info(f"Response Received: {json.dumps(response)}")
        return response
    except BinanceAPIException as e:
        logger.error(f"API Error: {e.message} (Code: {e.code})")
        raise e
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")
        raise e


def place_stop_limit_order(client: Client, symbol: str, side: str, quantity: float, price: float, stop_price: float) -> dict:
    """
    Places a STOP_LIMIT order on Binance USDT-M Futures Testnet.
    In the Binance Futures API, a stop-limit style order is represented by a type 'STOP'
    order with both price and stopPrice parameters.
    
    Args:
        client: The initialized binance.client.Client.
        symbol: The token symbol (e.g. 'BTCUSDT').
        side: Side of the trade ('BUY' or 'SELL').
        quantity: The order quantity.
        price: The limit execution price.
        stop_price: The trigger/stop price.
        
    Returns:
        The dictionary response from the Binance API.
    """
    payload = {
        "symbol": symbol,
        "side": side,
        "type": "STOP",
        "quantity": quantity,
        "price": price,
        "stopPrice": stop_price,
        "timeInForce": "GTC"
    }
    
    logger.info(f"Request Sent: {json.dumps(payload)}")
    
    try:
        response = client.futures_create_order(**payload)
        logger.info(f"Response Received: {json.dumps(response)}")
        return response
    except BinanceAPIException as e:
        logger.error(f"API Error: {e.message} (Code: {e.code})")
        raise e
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")
        raise e

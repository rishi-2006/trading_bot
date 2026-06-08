import re

class ValidationError(Exception):
    """Base exception for all trading bot validation errors."""
    pass

class InvalidSymbolError(ValidationError):
    """Raised when the trading symbol format is invalid."""
    pass

class InvalidQuantityError(ValidationError):
    """Raised when the order quantity is invalid."""
    pass

class InvalidSideError(ValidationError):
    """Raised when the order side is invalid."""
    pass

class InvalidOrderTypeError(ValidationError):
    """Raised when the order type is invalid."""
    pass

class InvalidPriceError(ValidationError):
    """Raised when the price for LIMIT/STOP_LIMIT orders is invalid."""
    pass

class InvalidStopPriceError(ValidationError):
    """Raised when the stop price for STOP_LIMIT orders is invalid."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validates the trading symbol format.
    Binance symbols are uppercase alphanumeric (e.g. BTCUSDT, ETHUSDT).
    """
    if not symbol:
        raise InvalidSymbolError("Symbol cannot be empty.")
    if not isinstance(symbol, str):
        raise InvalidSymbolError("Symbol must be a string.")
    
    symbol_clean = symbol.strip().upper()
    # General symbol format check (5 to 20 uppercase letters/numbers)
    pattern = r"^[A-Z0-9]{5,20}$"
    if not re.match(pattern, symbol_clean):
        raise InvalidSymbolError(
            f"Invalid symbol: '{symbol}'. Symbol must be alphanumeric, uppercase, and 5-20 characters long."
        )
    return symbol_clean


def validate_quantity(quantity: str) -> float:
    """
    Validates that the quantity is a positive float.
    """
    if quantity is None:
        raise InvalidQuantityError("Quantity is required.")
        
    try:
        qty_val = float(quantity)
    except (ValueError, TypeError):
        raise InvalidQuantityError(f"Invalid quantity: '{quantity}'. Quantity must be a valid number.")

    if qty_val <= 0:
        raise InvalidQuantityError(f"Invalid quantity: {qty_val}. Quantity must be greater than 0.")
        
    return qty_val


def validate_side(side: str) -> str:
    """
    Validates the order side. Must be BUY or SELL.
    """
    if not side:
        raise InvalidSideError("Side is required.")
        
    side_clean = side.strip().upper()
    if side_clean not in {"BUY", "SELL"}:
        raise InvalidSideError(f"Invalid side: '{side}'. Side must be either BUY or SELL.")
        
    return side_clean


def validate_order_type(order_type: str) -> str:
    """
    Validates the order type. Must be MARKET, LIMIT, or STOP_LIMIT.
    """
    if not order_type:
        raise InvalidOrderTypeError("Order type is required.")
        
    type_clean = order_type.strip().upper()
    if type_clean not in {"MARKET", "LIMIT", "STOP_LIMIT"}:
        raise InvalidOrderTypeError(
            f"Invalid order type: '{order_type}'. Supported types: MARKET, LIMIT, STOP_LIMIT."
        )
        
    return type_clean


def validate_price(price: str, order_type: str) -> float:
    """
    Validates the limit price. Required and must be positive if LIMIT or STOP_LIMIT order.
    """
    order_type_upper = order_type.upper()
    if order_type_upper in {"LIMIT", "STOP_LIMIT"}:
        if price is None or str(price).strip() == "":
            raise InvalidPriceError(f"Price is required for {order_type_upper} orders.")
            
        try:
            price_val = float(price)
        except (ValueError, TypeError):
            raise InvalidPriceError(f"Invalid price: '{price}'. Price must be a valid number.")
            
        if price_val <= 0:
            raise InvalidPriceError(f"Invalid price: {price_val}. Price must be greater than 0.")
            
        return price_val
        
    return 0.0


def validate_stop_price(stop_price: str, order_type: str) -> float:
    """
    Validates the trigger/stop price. Required and must be positive for STOP_LIMIT orders.
    """
    order_type_upper = order_type.upper()
    if order_type_upper == "STOP_LIMIT":
        if stop_price is None or str(stop_price).strip() == "":
            raise InvalidStopPriceError("Stop price is required for STOP_LIMIT orders.")
            
        try:
            stop_price_val = float(stop_price)
        except (ValueError, TypeError):
            raise InvalidStopPriceError(f"Invalid stop price: '{stop_price}'. Stop price must be a valid number.")
            
        if stop_price_val <= 0:
            raise InvalidStopPriceError(f"Invalid stop price: {stop_price_val}. Stop price must be greater than 0.")
            
        return stop_price_val
        
    return 0.0

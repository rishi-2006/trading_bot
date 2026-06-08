import os
import logging
from logging.handlers import RotatingFileHandler

def setup_logging():
    """
    Sets up a logger with a RotatingFileHandler that logs to logs/trading.log.
    Creates logs/ directory if it doesn't exist.
    """
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_file = os.path.join(log_dir, "trading.log")
    
    # Configure formatter: timestamp | level | message
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 5 MB limit per log file, keep 3 backup files
    file_handler = RotatingFileHandler(
        log_file, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.INFO)

    # Get root/bot-level logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)
    
    # Prevent duplicate handlers if module is imported multiple times
    if not logger.handlers:
        logger.addHandler(file_handler)
        
    return logger

# Globally available logger instance
logger = setup_logging()

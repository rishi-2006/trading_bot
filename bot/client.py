import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
import requests
from bot.logging_config import logger

# Load environment variables from the .env file
load_dotenv()

class BinanceFuturesClient:
    """
    Wrapper for initializing the official python-binance client,
    configuring it specifically for USDT-M Futures Testnet, and validating credentials.
    """
    def __init__(self) -> None:
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_SECRET_KEY")
        self.client = None

    def get_client(self) -> Client:
        """
        Loads API credentials from environment, initializes the python-binance Client
        with testnet=True, and verifies connectivity and signature authenticity.
        
        Returns:
            An initialized binance.client.Client instance.
            
        Raises:
            ValueError: If API keys are missing in the .env configuration.
            ConnectionError: If network connectivity or API key authentication fails.
        """
        if not self.api_key or not self.api_secret:
            error_msg = "BINANCE_API_KEY or BINANCE_SECRET_KEY is missing in the environment or .env file."
            logger.error(f"Configuration Error: {error_msg}")
            raise ValueError(error_msg)

        try:
            # Initialize python-binance client with testnet=True
            self.client = Client(
                api_key=self.api_key,
                api_secret=self.api_secret,
                testnet=True
            )
            
            # 1. Calculate time offset to prevent recvWindow error (-1021)
            import time
            try:
                server_time_resp = self.client.futures_time()
                server_time = server_time_resp['serverTime']
                local_time = int(time.time() * 1000)
                self.client.timestamp_offset = server_time - local_time
                logger.info(f"Synchronized time offset: {self.client.timestamp_offset} ms")
            except Exception as time_err:
                logger.warning(f"Could not synchronize time offset: {str(time_err)}")
            
            # 2. Perform network connectivity ping (public endpoint)
            self.client.futures_ping()
            
            # 3. Verify API signature and key permission validity (private endpoint)
            # This checks if keys are valid and not expired/rejected by Binance Testnet
            self.client.futures_account()
            
            return self.client
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Network connection failed: {str(e)}"
            logger.error(f"Network Error: {error_msg}")
            raise ConnectionError(error_msg)
            
        except BinanceAPIException as e:
            error_msg = f"Binance API rejected authentication/request: {e.message} (Code: {e.code})"
            logger.error(f"API Error: {error_msg}")
            raise ConnectionError(error_msg)
            
        except Exception as e:
            error_msg = f"Unexpected client initialization failure: {str(e)}"
            logger.error(f"Unexpected Error: {error_msg}")
            raise ConnectionError(error_msg)

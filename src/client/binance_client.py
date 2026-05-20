from binance.client import Client
from binance.enums import *
from binance.exceptions import BinanceAPIException
from src.utils.logger import logger
from src.utils.config import Config

class BinanceFuturesClient:
    def __init__(self):
        Config.validate()
        # Initialize the client. python-binance uses standard testnet URLs when testnet=True.
        self.client = Client(
            Config.BINANCE_API_KEY, 
            Config.BINANCE_API_SECRET, 
            testnet=True
        )
        
        # Explicitly set the futures URL as requested by the user
        # In python-binance, futures methods use this attribute
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        self.client.FUTURES_TESTNET_URL = "https://testnet.binancefuture.com/fapi"
        logger.info("Binance Futures Client initialized for Testnet.")

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Places a futures order (Market or Limit)."""
        try:
            logger.info(f"Attempting to place {order_type} {side} order for {symbol} (Qty: {quantity}, Price: {price})")
            
            # Common parameters
            params = {
                'symbol': symbol.upper(),
                'side': side.upper(),
                'type': order_type.upper(),
                'quantity': quantity
            }
            
            # Add price for LIMIT orders
            if order_type.upper() == ORDER_TYPE_LIMIT:
                if price is None:
                    raise ValueError("Price is required for LIMIT orders.")
                params['price'] = str(price)
                params['timeInForce'] = TIME_IN_FORCE_GTC  # Good 'Til Canceled

            # Place the order
            response = self.client.futures_create_order(**params)
            
            logger.info(f"Order placed successfully: {response.get('orderId')}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {str(e)}")
            raise

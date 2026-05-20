import os
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()

class Config:
    BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
    BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")
    BINANCE_BASE_URL = "https://testnet.binancefuture.com"
    
    @classmethod
    def validate(cls):
        """Validates that necessary environment variables are set."""
        if not cls.BINANCE_API_KEY or not cls.BINANCE_API_SECRET:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in the .env file.")

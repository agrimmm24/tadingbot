import logging
import os
from pathlib import Path

def setup_logger(name: str = "trading_bot", log_file: str = "logs/trading_bot.log", level=logging.INFO):
    """Function to set up a logger; can be used across multiple modules."""
    
    # Ensure logs directory exists
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # File handler
    handler = logging.FileHandler(log_file)        
    handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid adding multiple handlers if setup is called multiple times
    if not logger.handlers:
        logger.addHandler(handler)
        logger.addHandler(console_handler)

    return logger

# Default logger instance
logger = setup_logger()

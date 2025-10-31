# utils/logging_setup.py

import logging
import sys
from logging.handlers import RotatingFileHandler
import os

# Import configuration safely
try:
    from config import config
except ImportError:
    # If config is not found, it might be because the script is run from a different directory.
    # Add project root to path. This is a common pattern.
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from config import config


class TradingBotFormatter(logging.Formatter):
    """Custom Formatter for Trading Bot Logs"""

    grey = "\x1b[38;20m"
    yellow = "\x1b[33;20m"
    green = "\x1b[32;20m"
    blue = "\x1b[34;20m"
    red = "\x1b[31;20m"
    bold_red = "\x1b[31;1m"
    reset = "\x1b[0m"

    # Define format strings
    format_str = "[%(asctime)s] - [%(name)s] - [%(levelname)-8s] - %(message)s (%(filename)s:%(lineno)d)"

    FORMATS = {
        logging.DEBUG: grey + format_str + reset,
        logging.INFO: green + format_str + reset,
        logging.WARNING: yellow + format_str + reset,
        logging.ERROR: red + format_str + reset,
        logging.CRITICAL: bold_red + format_str + reset
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt, datefmt='%Y-%m-%d %H:%M:%S')
        return formatter.format(record)


def setup_logging(level=config.LOG_LEVEL, log_to_console=True, log_to_file=True):
    """
    Set up the root logger for the trading bot.
    """
    # Create logs directory if it doesn't exist
    log_dir = os.path.dirname(config.LOG_FILE_PATH)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # Get the root logger
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Clear existing handlers to avoid duplicate logs
    if logger.hasHandlers():
        logger.handlers.clear()

    # Console Handler
    if log_to_console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(TradingBotFormatter())
        logger.addHandler(console_handler)

    # File Handler
    if log_to_file:
        file_handler = RotatingFileHandler(
            config.LOG_FILE_PATH,
            maxBytes=10 * 1024 * 1024,  # 10 MB
            backupCount=5
        )
        file_formatter = logging.Formatter(
            "[%(asctime)s] - [%(name)s] - [%(levelname)-8s] - %(message)s (%(filename)s:%(lineno)d)",
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    logging.info("Logging system initialized.")
    return logger

# Example usage:
if __name__ == '__main__':
    # This block is for testing the logging setup independently.
    logger = setup_logging(level="DEBUG")
    logger.debug("This is a debug message.")
    logger.info("This is an info message.")
    logger.warning("This is a warning message.")
    logger.error("This is an error message.")
    logger.critical("This is a critical message.")

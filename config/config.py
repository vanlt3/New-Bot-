# config/config.py

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ================== API & WEBHOOK KEYS ==================

# OANDA API Configuration
OANDA_API_KEY = os.getenv("OANDA_API_KEY", "814bb04d60580a8a9b0ce5542f70d5f7-b33dbed32efba816c1d16c393369ec8d")
OANDA_ACCOUNT_ID = os.getenv("OANDA_ACCOUNT_ID", "YOUR_OANDA_ACCOUNT_ID")  # Add your account ID
OANDA_BASE_URL = "https://api-fxtrade.oanda.com"
OANDA_STREAM_URL = "https://stream-fxtrade.oanda.com"

# Discord Webhook for Alerts
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "YOUR_DISCORD_WEBHOOK_URL")

# Google AI (Gemini) API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyBCexoODvgrN2QRG8_iKv3p5VTJ5jaJ_B0")

# Finnhub API Key
FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY", "d1b3ichr01qjhvtsbj8g")

# Marketaux API Key
MARKETAUX_API_KEY = os.getenv("MARKETAUX_API_KEY", "CkuQmx9sPsjw0FRDeSkoO8U3O9Jj3HWnUYMJNEql")

# NewsAPI.org API Key
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "abd8f43b808f42fdb8d28fb1c429af72")

# EODHD API Key
EODHD_API_KEY = os.getenv("EODHD_API_KEY", "68bafd7d44a7f0.25202650")

# Economic Data APIs (Free or require different handling)
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY", "free")
YAHOO_FINANCE_API_KEY = None  # Typically no key needed
FRED_API_KEY = os.getenv("FRED_API_KEY", "YOUR_FRED_API_KEY") # Get a free key from their website
FOREX_FACTORY_BASE_URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"


# ================== TRADING PARAMETERS ==================

# Instruments and Timeframes
INSTRUMENT = "EUR_USD"
TIMEFRAMES = ["H1", "H4", "D"]

# Risk Management
STOP_LOSS_PIPS = 20
TAKE_PROFIT_PIPS = 40
RISK_PER_TRADE = 0.01  # 1% of account balance

# ================== MODEL & DATA SETTINGS ==================

# Database
DB_PATH = "data/trading_bot.db"
TRADES_TABLE = "trades"

# Model Storage
MODEL_SAVE_PATH = "models/"
MODEL_METADATA_FILE = "model_metadata.json"
LATEST_MODEL_NAME = "latest_ensemble_model.pkl"

# Data Storage
DATA_STORAGE_PATH = "data/"


# ================== LOGGING CONFIGURATION ==================
LOG_FILE_PATH = "logs/trading_bot.log"
LOG_LEVEL = "INFO" # e.g., DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_ROTATION_SIZE = "10 MB"
LOG_RETENTION_TIME = "30 days"

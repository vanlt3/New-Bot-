# main.py

import logging
import pandas as pd

# Import project modules
from utils.logging_setup import setup_logging
from utils.notifications import send_discord_alert
from data_manager.data_manager import EnhancedDataManager
from features.feature_engineering import AdvancedFeatureEngineer
from config import config

def main():
    """
    Main execution function for the trading bot - Stage 1.
    """
    # 1. Setup Logging
    # The logger is configured once and can be accessed by name in other modules.
    logger = setup_logging()
    logger.info("=============================================")
    logger.info("===== TRADING BOT STAGE 1 INITIALIZING =====")
    logger.info("=============================================")

    # 2. Send Startup Notification
    send_discord_alert(
        title="Bot Started",
        message="The trading bot has been successfully initialized. Stage 1 sequence initiated.",
        level="info"
    )

    # 3. Initialize Core Components
    try:
        data_manager = EnhancedDataManager()
        feature_engineer = AdvancedFeatureEngineer()
    except ConnectionError as e:
        logger.critical(f"Failed to initialize core components: {e}")
        send_discord_alert(
            title="CRITICAL: Initialization Failed",
            message=f"Could not connect to OANDA API. Bot is shutting down. Error: {e}",
            level="error"
        )
        return # Exit if we can't connect

    # 4. Fetch Data
    instrument = config.INSTRUMENT
    timeframe = "H1" # For Stage 1, we focus on a single timeframe
    logger.info(f"Attempting to fetch {timeframe} data for {instrument}...")

    # Check if Account ID is set before making a request
    if "YOUR_OANDA_ACCOUNT_ID" in config.OANDA_ACCOUNT_ID:
        logger.error("OANDA Account ID is not configured in config.py or .env file.")
        send_discord_alert(
            title="Configuration Error",
            message="OANDA Account ID is missing. Please configure it before running the bot.",
            level="error"
        )
        return

    df = data_manager.fetch_candles(instrument, timeframe, count=500)

    if df.empty:
        logger.error(f"Failed to fetch data for {instrument}. The returned DataFrame is empty.")
        send_discord_alert(
            title="Data Fetching Failed",
            message=f"Could not retrieve candle data for {instrument} on {timeframe}. Check API logs for details.",
            level="error"
        )
        return

    logger.info(f"Successfully fetched {len(df)} data points for {instrument}.")

    # 5. Calculate Features
    logger.info("Calculating basic technical indicators...")
    df_with_features = feature_engineer.add_basic_indicators(df)

    if df_with_features.empty:
        logger.error("Feature calculation resulted in an empty DataFrame. Check indicator parameters.")
        send_discord_alert(
            title="Feature Calculation Failed",
            message="The process of adding technical indicators resulted in an empty dataset. Bot will stop.",
            level="error"
        )
        return

    logger.info("Successfully calculated and added features.")
    logger.debug(f"DataFrame with features tail:\n{df_with_features.tail()}")

    # 6. Send Success Notification
    success_message = (
        f"Successfully loaded and processed {len(df_with_features)} candles for **{instrument} ({timeframe})**.\n"
        f"**RSI(14)** of the last candle: `{df_with_features['RSI_14'].iloc[-1]:.2f}`"
    )
    send_discord_alert(
        title="Data Loaded & Processed",
        message=success_message,
        level="success"
    )

    logger.info("===== STAGE 1 EXECUTION COMPLETE =====")


if __name__ == "__main__":
    main()

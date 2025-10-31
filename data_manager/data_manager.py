# data_manager/data_manager.py

import logging
import pandas as pd
from oandapyV20 import API
from oandapyV20.contrib.requests import MarketOrderRequest, TakeProfitDetails, StopLossDetails
from oandapyV20.exceptions import V20Error
import time

# Import configuration safely
try:
    from config import config
except ImportError:
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from config import config

logger = logging.getLogger(__name__)

class EnhancedDataManager:
    """
    Manages data fetching, storage, and interaction with the OANDA API.
    """
    def __init__(self):
        """
        Initializes the Data Manager with API configuration.
        """
        try:
            self.api = API(access_token=config.OANDA_API_KEY, environment="practice") # Use "live" for real trading
            self.account_id = config.OANDA_ACCOUNT_ID
        except Exception as e:
            logger.critical(f"Failed to initialize OANDA API. Check API Key and environment. Error: {e}", exc_info=True)
            raise ConnectionError("Could not connect to OANDA API.") from e

    def fetch_candles(self, instrument: str, granularity: str, count: int = 500) -> pd.DataFrame:
        """
        Fetches historical candle data for a given instrument and granularity.

        Args:
            instrument (str): The trading instrument (e.g., 'EUR_USD').
            granularity (str): The candle timeframe (e.g., 'H1', 'M15').
            count (int): The number of candles to fetch.

        Returns:
            pd.DataFrame: A DataFrame with candle data, or an empty DataFrame if an error occurs.
        """
        params = {
            'count': count,
            'granularity': granularity,
            'price': 'M',  # Midpoint candles
        }
        try:
            r = self.api.instruments.InstrumentsCandles(instrument=instrument, params=params)
            self.api.request(r)

            data = []
            for candle in r.response.get('candles', []):
                data.append({
                    'time': pd.to_datetime(candle['time']),
                    'open': float(candle['mid']['o']),
                    'high': float(candle['mid']['h']),
                    'low': float(candle['mid']['l']),
                    'close': float(candle['mid']['c']),
                    'volume': int(candle['volume'])
                })

            df = pd.DataFrame(data)
            df.set_index('time', inplace=True)
            logger.info(f"Successfully fetched {len(df)} candles for {instrument} on {granularity} timeframe.")
            return df

        except V20Error as e:
            logger.error(f"OANDA API error while fetching candles for {instrument} ({granularity}): {e}")
        except Exception as e:
            logger.error(f"An unexpected error occurred while fetching candles: {e}", exc_info=True)

        return pd.DataFrame() # Return empty DataFrame on failure

    def fetch_multi_timeframe_data(self, instrument: str, timeframes: list) -> dict:
        """
        Fetches data for multiple timeframes for a single instrument.

        Args:
            instrument (str): The trading instrument.
            timeframes (list): A list of timeframes to fetch (e.g., ['M15', 'H1', 'H4']).

        Returns:
            dict: A dictionary where keys are timeframes and values are DataFrames.
        """
        multi_data = {}
        for tf in timeframes:
            multi_data[tf] = self.fetch_candles(instrument, tf)
            time.sleep(0.5) # Small delay to avoid hitting API rate limits

        logger.info(f"Fetched data for {instrument} across {len(timeframes)} timeframes.")
        return multi_data

# Example usage:
if __name__ == '__main__':
    # You need to set up logging to see the output of the logger
    # and have a valid config.py
    from utils.logging_setup import setup_logging
    setup_logging()

    # NOTE: To run this test, you must have your OANDA_API_KEY and OANDA_ACCOUNT_ID
    # set correctly in your .env file or directly in config.py.
    if "YOUR_OANDA_ACCOUNT_ID" in config.OANDA_ACCOUNT_ID:
        logger.warning("OANDA Account ID is not set. Skipping EnhancedDataManager example.")
    else:
        try:
            data_manager = EnhancedDataManager()

            # Test fetching single timeframe
            print("\n--- Fetching H1 data for EUR_USD ---")
            df_h1 = data_manager.fetch_candles("EUR_USD", "H1", count=10)
            if not df_h1.empty:
                print(df_h1.head())
            else:
                print("Failed to fetch H1 data.")

            # Test fetching multiple timeframes
            print("\n--- Fetching multi-timeframe data for EUR_USD ---")
            multi_data = data_manager.fetch_multi_timeframe_data("EUR_USD", ["M15", "H1"])
            for tf, df in multi_data.items():
                if not df.empty:
                    print(f"\n--- Data for {tf} ---")
                    print(df.head())
                else:
                    print(f"Failed to fetch data for {tf}.")

        except ConnectionError as e:
            logger.error(f"Could not run example: {e}")
        except Exception as e:
            logger.error(f"An unexpected error occurred during the example run: {e}", exc_info=True)

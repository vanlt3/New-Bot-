# features/feature_engineering.py

import logging
import pandas as pd
import pandas_ta as ta

logger = logging.getLogger(__name__)

class AdvancedFeatureEngineer:
    """
    Handles the creation of technical analysis features and other advanced signals.
    """
    def __init__(self):
        """
        Initializes the feature engineer.
        """
        logger.info("AdvancedFeatureEngineer initialized.")
        # In the future, this could load configuration for feature parameters.

    def add_basic_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Adds a set of basic technical indicators to the dataframe.
        Indicators: RSI, EMA, ATR, MACD.

        Args:
            df (pd.DataFrame): The input dataframe with OHLCV data.
                               Must have 'open', 'high', 'low', 'close', 'volume' columns.

        Returns:
            pd.DataFrame: The dataframe with the new indicator columns appended.
        """
        if df.empty:
            logger.warning("Input DataFrame is empty. Cannot add indicators.")
            return df

        try:
            # Calculate Relative Strength Index (RSI)
            df.ta.rsi(length=14, append=True)

            # Calculate Exponential Moving Averages (EMAs)
            df.ta.ema(length=50, append=True)
            df.ta.ema(length=200, append=True)

            # Calculate Average True Range (ATR)
            df.ta.atr(length=14, append=True)

            # Calculate Moving Average Convergence Divergence (MACD)
            df.ta.macd(fast=12, slow=26, signal=9, append=True)

            # Drop rows with NaN values created by the indicators
            df.dropna(inplace=True)

            logger.info(f"Added basic indicators (RSI, EMA, ATR, MACD) to DataFrame. Shape is now {df.shape}.")

        except Exception as e:
            logger.error(f"Error adding basic indicators: {e}", exc_info=True)

        return df

    def create_wyckoff_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Placeholder for Wyckoff analysis features.
        To be implemented in a future stage.
        """
        logger.info("Wyckoff feature creation is not yet implemented.")
        # Example: df['wyckoff_phase'] = 'A'
        return df

    def create_supply_demand_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Placeholder for Supply/Demand zone identification.
        To be implemented in a future stage.
        """
        logger.info("Supply/Demand feature creation is not yet implemented.")
        # Example: df['is_supply_zone'] = False
        return df

    def create_market_structure_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Placeholder for Market Structure signals (e.g., HH, LL, BOS, CHoCH).
        To be implemented in a future stage.
        """
        logger.info("Market Structure signal creation is not yet implemented.")
        # Example: df['market_structure'] = 'BULLISH'
        return df

# Example usage:
if __name__ == '__main__':
    # You need to set up logging to see the output of the logger
    from utils.logging_setup import setup_logging
    setup_logging(level="DEBUG")

    # Create a sample DataFrame similar to what OANDA provides
    data = {
        'open': [1.1, 1.11, 1.12, 1.11, 1.13, 1.14, 1.15, 1.12, 1.13, 1.15, 1.16, 1.17, 1.18, 1.19, 1.2, 1.18, 1.17, 1.16, 1.15, 1.14, 1.13, 1.12, 1.11, 1.1, 1.09, 1.08, 1.07, 1.08, 1.09, 1.1],
        'high': [1.12, 1.12, 1.13, 1.12, 1.14, 1.15, 1.16, 1.13, 1.14, 1.16, 1.17, 1.18, 1.19, 1.2, 1.21, 1.19, 1.18, 1.17, 1.16, 1.15, 1.14, 1.13, 1.12, 1.11, 1.1, 1.09, 1.08, 1.09, 1.1, 1.11],
        'low': [1.09, 1.1, 1.11, 1.1, 1.12, 1.13, 1.14, 1.11, 1.12, 1.14, 1.15, 1.16, 1.17, 1.18, 1.19, 1.17, 1.16, 1.15, 1.14, 1.13, 1.12, 1.11, 1.1, 1.09, 1.08, 1.07, 1.06, 1.07, 1.08, 1.09],
        'close': [1.11, 1.12, 1.11, 1.13, 1.14, 1.15, 1.12, 1.13, 1.15, 1.16, 1.17, 1.18, 1.19, 1.2, 1.18, 1.17, 1.16, 1.15, 1.14, 1.13, 1.12, 1.11, 1.1, 1.09, 1.08, 1.07, 1.08, 1.09, 1.1, 1.11],
        'volume': [100]*30
    }
    sample_df = pd.DataFrame(data)
    # pandas-ta requires the columns to be lowercase
    sample_df.columns = sample_df.columns.str.lower()


    print("--- Original DataFrame ---")
    print(sample_df.head())

    feature_engineer = AdvancedFeatureEngineer()
    df_with_features = feature_engineer.add_basic_indicators(sample_df)

    print("\n--- DataFrame with Basic Indicators ---")
    # Using .tail() because the first several rows will be NaN
    print(df_with_features.tail())
    print("\nColumns added:")
    print([col for col in df_with_features.columns if col not in ['open', 'high', 'low', 'close', 'volume']])

"""
Indicator Engine Module
Provides technical indicators for trading strategies.
"""

import pandas as pd
import numpy as np


def add_sma(df: pd.DataFrame, fast: int = 20, slow: int = 50) -> pd.DataFrame:
    """
    Adds Simple Moving Average (SMA) columns to the DataFrame.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data (must have 'Close' column)
    fast : int
        Window size for fast moving average (default: 20)
    slow : int
        Window size for slow moving average (default: 50)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added SMA_fast and SMA_slow columns
    """
    
    df = df.copy()
    
    df[f'SMA_{fast}'] = df['Close'].rolling(window=fast).mean()
    df[f'SMA_{slow}'] = df['Close'].rolling(window=slow).mean()
    
    print(f"✅ Added SMA indicators: SMA_{fast}, SMA_{slow}")
    
    return df


def add_zscore(df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    """
    Adds z-score indicator columns to the DataFrame.
    Z-score = (price - rolling_mean) / rolling_std
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data (must have 'Close' column)
    window : int
        Rolling window size for calculating mean and std (default: 20)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added rolling_mean, rolling_std, and zscore columns
    """
    
    df = df.copy()
    
    # Calculate rolling statistics
    df['rolling_mean'] = df['Close'].rolling(window=window).mean()
    df['rolling_std'] = df['Close'].rolling(window=window).std()
    
    # Calculate z-score
    df['zscore'] = (df['Close'] - df['rolling_mean']) / df['rolling_std']
    
    # Replace infinite values with NaN
    df['zscore'].replace([np.inf, -np.inf], np.nan, inplace=True)
    
    print(f"✅ Added Z-score indicator with window={window}")
    
    return df


def add_rsi(df: pd.DataFrame, window: int = 14) -> pd.DataFrame:
    """
    Adds Relative Strength Index (RSI) indicator.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data (must have 'Close' column)
    window : int
        Window size for RSI calculation (default: 14)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added RSI column
    """
    
    df = df.copy()
    
    # Calculate price changes
    delta = df['Close'].diff()
    
    # Separate gains and losses
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    
    # Calculate RS and RSI
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    
    print(f"✅ Added RSI indicator with window={window}")
    
    return df


def add_bollinger_bands(df: pd.DataFrame, window: int = 20, num_std: float = 2.0) -> pd.DataFrame:
    """
    Adds Bollinger Bands indicators.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data (must have 'Close' column)
    window : int
        Window size for moving average (default: 20)
    num_std : float
        Number of standard deviations for bands (default: 2.0)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added BB_middle, BB_upper, BB_lower columns
    """
    
    df = df.copy()
    
    # Calculate middle band (SMA)
    df['BB_middle'] = df['Close'].rolling(window=window).mean()
    
    # Calculate standard deviation
    rolling_std = df['Close'].rolling(window=window).std()
    
    # Calculate upper and lower bands
    df['BB_upper'] = df['BB_middle'] + (rolling_std * num_std)
    df['BB_lower'] = df['BB_middle'] - (rolling_std * num_std)
    
    print(f"✅ Added Bollinger Bands with window={window}, std={num_std}")
    
    return df


def add_ema(df: pd.DataFrame, fast: int = 12, slow: int = 26) -> pd.DataFrame:
    """
    Adds Exponential Moving Average (EMA) columns to the DataFrame.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data (must have 'Close' column)
    fast : int
        Span for fast EMA (default: 12)
    slow : int
        Span for slow EMA (default: 26)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added EMA_fast and EMA_slow columns
    """
    
    df = df.copy()
    
    df[f'EMA_{fast}'] = df['Close'].ewm(span=fast, adjust=False).mean()
    df[f'EMA_{slow}'] = df['Close'].ewm(span=slow, adjust=False).mean()
    
    print(f"✅ Added EMA indicators: EMA_{fast}, EMA_{slow}")
    
    return df


def add_macd(df: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    """
    Adds MACD (Moving Average Convergence Divergence) indicator.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data (must have 'Close' column)
    fast : int
        Fast EMA period (default: 12)
    slow : int
        Slow EMA period (default: 26)
    signal : int
        Signal line EMA period (default: 9)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added MACD, MACD_signal, and MACD_hist columns
    """
    
    df = df.copy()
    
    # Calculate MACD line
    ema_fast = df['Close'].ewm(span=fast, adjust=False).mean()
    ema_slow = df['Close'].ewm(span=slow, adjust=False).mean()
    df['MACD'] = ema_fast - ema_slow
    
    # Calculate signal line
    df['MACD_signal'] = df['MACD'].ewm(span=signal, adjust=False).mean()
    
    # Calculate histogram
    df['MACD_hist'] = df['MACD'] - df['MACD_signal']
    
    print(f"✅ Added MACD indicator (fast={fast}, slow={slow}, signal={signal})")
    
    return df

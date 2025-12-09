"""
Trading Strategies Module
Implements various trading strategies that generate buy/sell signals.
"""

import pandas as pd
import numpy as np


def sma_crossover(df: pd.DataFrame, fast: int = 20, slow: int = 50) -> pd.DataFrame:
    """
    Simple Moving Average Crossover Strategy.
    
    Rules:
    - Buy signal (1) when fast SMA crosses above slow SMA
    - Sell signal (0) when fast SMA crosses below slow SMA
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with SMA_fast and SMA_slow columns
    fast : int
        Fast SMA window size
    slow : int
        Slow SMA window size
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added 'signal' column (1 = long, 0 = flat)
    """
    
    df = df.copy()
    
    # Ensure SMA columns exist
    sma_fast_col = f'SMA_{fast}'
    sma_slow_col = f'SMA_{slow}'
    
    if sma_fast_col not in df.columns or sma_slow_col not in df.columns:
        raise ValueError(f"DataFrame must have {sma_fast_col} and {sma_slow_col} columns. "
                        f"Run add_sma() first.")
    
    # Generate signals: 1 when fast > slow, 0 otherwise
    df['signal'] = np.where(df[sma_fast_col] > df[sma_slow_col], 1, 0)
    
    # Count signal changes
    signal_changes = (df['signal'].diff() != 0).sum()
    long_signals = (df['signal'] == 1).sum()
    
    print(f"📈 SMA Crossover Strategy Applied:")
    print(f"   Fast SMA: {fast}, Slow SMA: {slow}")
    print(f"   Total signal changes: {signal_changes}")
    print(f"   Days in long position: {long_signals} ({long_signals/len(df)*100:.1f}%)")
    
    return df


def mean_reversion(df: pd.DataFrame, window: int = 20, 
                   z_entry: float = 1.0, z_exit: float = 0.2) -> pd.DataFrame:
    """
    Mean Reversion Strategy based on Z-score.
    
    Rules:
    - Go Long (+1) when z-score < -z_entry
    - Close Long (0) when z-score > -z_exit
    - Go Short (-1) when z-score > z_entry
    - Close Short (0) when z-score < z_exit
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with zscore column
    window : int
        Z-score calculation window
    z_entry : float
        Z-score threshold for entry (default: 1.0)
    z_exit : float
        Z-score threshold for exit (default: 0.2)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added 'signal' column (+1 = long, -1 = short, 0 = flat)
    """
    
    df = df.copy()
    
    # Ensure zscore column exists
    if 'zscore' not in df.columns:
        raise ValueError("DataFrame must have 'zscore' column. Run add_zscore() first.")
    
    # Initialize signal column
    df['signal'] = 0
    
    # Track current position
    position = 0
    signals = []
    
    for i in range(len(df)):
        z = df.iloc[i]['zscore']
        
        # Skip NaN values
        if pd.isna(z):
            signals.append(0)
            continue
        
        # Entry conditions
        if position == 0:
            if z < -z_entry:
                position = 1  # Go long
            elif z > z_entry:
                position = -1  # Go short
        
        # Exit conditions
        elif position == 1:  # Currently long
            if z > -z_exit:
                position = 0  # Close long
        
        elif position == -1:  # Currently short
            if z < z_exit:
                position = 0  # Close short
        
        signals.append(position)
    
    df['signal'] = signals
    
    # Calculate statistics
    long_signals = (df['signal'] == 1).sum()
    short_signals = (df['signal'] == -1).sum()
    flat_signals = (df['signal'] == 0).sum()
    signal_changes = (df['signal'].diff() != 0).sum()
    
    print(f"📊 Mean Reversion Strategy Applied:")
    print(f"   Window: {window}, Entry Z: ±{z_entry}, Exit Z: ±{z_exit}")
    print(f"   Long positions: {long_signals} days ({long_signals/len(df)*100:.1f}%)")
    print(f"   Short positions: {short_signals} days ({short_signals/len(df)*100:.1f}%)")
    print(f"   Flat positions: {flat_signals} days ({flat_signals/len(df)*100:.1f}%)")
    print(f"   Total trades: {signal_changes}")
    
    return df


def momentum_strategy(df: pd.DataFrame, lookback: int = 10, 
                      entry_threshold: float = 0.02) -> pd.DataFrame:
    """
    Momentum Strategy based on price changes.
    
    Rules:
    - Go Long when price momentum > entry_threshold
    - Go Short when price momentum < -entry_threshold
    - Flat otherwise
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with Close price
    lookback : int
        Lookback period for momentum calculation
    entry_threshold : float
        Momentum threshold for entry (default: 2%)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added 'signal' column
    """
    
    df = df.copy()
    
    # Calculate momentum
    df['momentum'] = df['Close'].pct_change(periods=lookback)
    
    # Generate signals
    df['signal'] = np.where(df['momentum'] > entry_threshold, 1,
                           np.where(df['momentum'] < -entry_threshold, -1, 0))
    
    # Statistics
    long_signals = (df['signal'] == 1).sum()
    short_signals = (df['signal'] == -1).sum()
    
    print(f"🚀 Momentum Strategy Applied:")
    print(f"   Lookback: {lookback} days, Threshold: ±{entry_threshold*100:.1f}%")
    print(f"   Long positions: {long_signals} days ({long_signals/len(df)*100:.1f}%)")
    print(f"   Short positions: {short_signals} days ({short_signals/len(df)*100:.1f}%)")
    
    return df


def rsi_strategy(df: pd.DataFrame, oversold: float = 30, 
                 overbought: float = 70) -> pd.DataFrame:
    """
    RSI-based Mean Reversion Strategy.
    
    Rules:
    - Go Long when RSI < oversold threshold
    - Go Short when RSI > overbought threshold
    - Flat otherwise
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with RSI column
    oversold : float
        RSI oversold threshold (default: 30)
    overbought : float
        RSI overbought threshold (default: 70)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added 'signal' column
    """
    
    df = df.copy()
    
    if 'RSI' not in df.columns:
        raise ValueError("DataFrame must have 'RSI' column. Run add_rsi() first.")
    
    # Generate signals
    df['signal'] = np.where(df['RSI'] < oversold, 1,
                           np.where(df['RSI'] > overbought, -1, 0))
    
    # Statistics
    long_signals = (df['signal'] == 1).sum()
    short_signals = (df['signal'] == -1).sum()
    
    print(f"📉 RSI Strategy Applied:")
    print(f"   Oversold: {oversold}, Overbought: {overbought}")
    print(f"   Long signals: {long_signals} days ({long_signals/len(df)*100:.1f}%)")
    print(f"   Short signals: {short_signals} days ({short_signals/len(df)*100:.1f}%)")
    
    return df


def bollinger_breakout(df: pd.DataFrame) -> pd.DataFrame:
    """
    Bollinger Bands Breakout Strategy.
    
    Rules:
    - Go Long when price breaks above upper band
    - Go Short when price breaks below lower band
    - Flat otherwise
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with BB_upper and BB_lower columns
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with added 'signal' column
    """
    
    df = df.copy()
    
    if 'BB_upper' not in df.columns or 'BB_lower' not in df.columns:
        raise ValueError("DataFrame must have Bollinger Band columns. Run add_bollinger_bands() first.")
    
    # Generate signals
    df['signal'] = np.where(df['Close'] > df['BB_upper'], 1,
                           np.where(df['Close'] < df['BB_lower'], -1, 0))
    
    # Statistics
    long_signals = (df['signal'] == 1).sum()
    short_signals = (df['signal'] == -1).sum()
    
    print(f"📊 Bollinger Breakout Strategy Applied:")
    print(f"   Long signals: {long_signals} days ({long_signals/len(df)*100:.1f}%)")
    print(f"   Short signals: {short_signals} days ({short_signals/len(df)*100:.1f}%)")
    
    return df

"""
Backtesting Engine Module
Simulates trading strategies and calculates performance metrics.
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple


def run_backtest(df: pd.DataFrame, transaction_cost: float = 0.0) -> Tuple[Dict, pd.DataFrame]:
    """
    Runs backtest on a DataFrame with signals and returns performance metrics.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with 'signal' and 'returns' columns
    transaction_cost : float
        Transaction cost as a percentage (e.g., 0.001 for 0.1%)
    
    Returns:
    --------
    tuple
        (metrics_dict, augmented_dataframe)
        
    Metrics include:
    - total_return: Final cumulative return
    - annualized_return: Return annualized (assuming 252 trading days)
    - sharpe_ratio: Risk-adjusted return metric
    - max_drawdown: Maximum peak-to-trough decline
    - win_rate: Percentage of profitable days
    - total_trades: Number of position changes
    """
    
    df = df.copy()
    
    # Validate required columns
    if 'signal' not in df.columns:
        raise ValueError("DataFrame must have 'signal' column. Run a strategy first.")
    if 'returns' not in df.columns:
        raise ValueError("DataFrame must have 'returns' column.")
    
    print("🔄 Running backtest...")
    
    # Step 1: Generate positions (shift to avoid look-ahead bias)
    df['position'] = df['signal'].shift(1)
    
    # Step 2: Calculate position changes (for transaction costs)
    df['position_change'] = df['position'].diff().abs()
    
    # Step 3: Calculate daily strategy returns
    df['strategy_returns'] = df['position'] * df['returns']
    
    # Step 4: Apply transaction costs
    if transaction_cost > 0:
        df['strategy_returns'] = df['strategy_returns'] - (df['position_change'] * transaction_cost)
    
    # Step 5: Calculate cumulative returns
    df['cumulative_returns'] = (1 + df['strategy_returns']).cumprod()
    df['buy_hold_returns'] = (1 + df['returns']).cumprod()
    
    # Step 6: Calculate metrics
    metrics = calculate_metrics(df, transaction_cost)
    
    # Print results
    print_backtest_results(metrics)
    
    return metrics, df


def calculate_metrics(df: pd.DataFrame, transaction_cost: float = 0.0) -> Dict:
    """
    Calculate performance metrics from backtest results.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with strategy_returns and cumulative_returns
    transaction_cost : float
        Transaction cost percentage
    
    Returns:
    --------
    dict
        Dictionary of performance metrics
    """
    
    # Total return
    total_return = df['cumulative_returns'].iloc[-1] - 1
    buy_hold_return = df['buy_hold_returns'].iloc[-1] - 1
    
    # Annualized return (assuming 252 trading days per year)
    num_years = len(df) / 252
    if num_years > 0:
        annualized_return = (1 + total_return) ** (1 / num_years) - 1
        annualized_bh_return = (1 + buy_hold_return) ** (1 / num_years) - 1
    else:
        annualized_return = 0
        annualized_bh_return = 0
    
    # Sharpe Ratio (annualized)
    strategy_returns_clean = df['strategy_returns'].dropna()
    if len(strategy_returns_clean) > 0 and strategy_returns_clean.std() > 0:
        sharpe_ratio = np.sqrt(252) * strategy_returns_clean.mean() / strategy_returns_clean.std()
    else:
        sharpe_ratio = 0
    
    # Buy & Hold Sharpe
    returns_clean = df['returns'].dropna()
    if len(returns_clean) > 0 and returns_clean.std() > 0:
        buy_hold_sharpe = np.sqrt(252) * returns_clean.mean() / returns_clean.std()
    else:
        buy_hold_sharpe = 0
    
    # Maximum Drawdown
    cumulative = df['cumulative_returns']
    running_max = cumulative.cummax()
    drawdown = (cumulative - running_max) / running_max
    max_drawdown = drawdown.min()
    
    # Buy & Hold Max Drawdown
    bh_cumulative = df['buy_hold_returns']
    bh_running_max = bh_cumulative.cummax()
    bh_drawdown = (bh_cumulative - bh_running_max) / bh_running_max
    bh_max_drawdown = bh_drawdown.min()
    
    # Win Rate (percentage of positive return days)
    positive_days = (strategy_returns_clean > 0).sum()
    total_days = len(strategy_returns_clean)
    win_rate = positive_days / total_days if total_days > 0 else 0
    
    # Total Trades (number of position changes)
    total_trades = (df['position'].diff() != 0).sum()
    
    # Volatility (annualized)
    volatility = strategy_returns_clean.std() * np.sqrt(252)
    
    # Calmar Ratio (annualized return / max drawdown)
    calmar_ratio = annualized_return / abs(max_drawdown) if max_drawdown != 0 else 0
    
    # Sortino Ratio (like Sharpe but only considers downside volatility)
    downside_returns = strategy_returns_clean[strategy_returns_clean < 0]
    if len(downside_returns) > 0 and downside_returns.std() > 0:
        sortino_ratio = np.sqrt(252) * strategy_returns_clean.mean() / downside_returns.std()
    else:
        sortino_ratio = 0
    
    return {
        'total_return': total_return,
        'annualized_return': annualized_return,
        'sharpe_ratio': sharpe_ratio,
        'max_drawdown': max_drawdown,
        'win_rate': win_rate,
        'total_trades': total_trades,
        'volatility': volatility,
        'calmar_ratio': calmar_ratio,
        'sortino_ratio': sortino_ratio,
        'buy_hold_return': buy_hold_return,
        'buy_hold_sharpe': buy_hold_sharpe,
        'buy_hold_max_drawdown': bh_max_drawdown,
        'annualized_bh_return': annualized_bh_return,
        'transaction_cost': transaction_cost,
        'trading_days': len(df),
        'years': num_years
    }


def print_backtest_results(metrics: Dict) -> None:
    """
    Pretty print backtest results.
    
    Parameters:
    -----------
    metrics : dict
        Dictionary of performance metrics
    """
    
    print("\n" + "="*60)
    print("📊 BACKTEST RESULTS")
    print("="*60)
    
    print(f"\n{'STRATEGY PERFORMANCE':^60}")
    print("-"*60)
    print(f"  Total Return:           {metrics['total_return']:>12.2%}")
    print(f"  Annualized Return:      {metrics['annualized_return']:>12.2%}")
    print(f"  Sharpe Ratio:           {metrics['sharpe_ratio']:>12.2f}")
    print(f"  Sortino Ratio:          {metrics['sortino_ratio']:>12.2f}")
    print(f"  Calmar Ratio:           {metrics['calmar_ratio']:>12.2f}")
    print(f"  Max Drawdown:           {metrics['max_drawdown']:>12.2%}")
    print(f"  Volatility (annual):    {metrics['volatility']:>12.2%}")
    print(f"  Win Rate:               {metrics['win_rate']:>12.2%}")
    
    print(f"\n{'BUY & HOLD BENCHMARK':^60}")
    print("-"*60)
    print(f"  Total Return:           {metrics['buy_hold_return']:>12.2%}")
    print(f"  Annualized Return:      {metrics['annualized_bh_return']:>12.2%}")
    print(f"  Sharpe Ratio:           {metrics['buy_hold_sharpe']:>12.2f}")
    print(f"  Max Drawdown:           {metrics['buy_hold_max_drawdown']:>12.2%}")
    
    print(f"\n{'TRADING ACTIVITY':^60}")
    print("-"*60)
    print(f"  Total Trades:           {metrics['total_trades']:>12.0f}")
    print(f"  Trading Days:           {metrics['trading_days']:>12.0f}")
    print(f"  Period (years):         {metrics['years']:>12.1f}")
    print(f"  Transaction Cost:       {metrics['transaction_cost']:>12.3%}")
    
    # Performance comparison
    outperformance = metrics['total_return'] - metrics['buy_hold_return']
    print(f"\n{'ALPHA':^60}")
    print("-"*60)
    print(f"  Outperformance:         {outperformance:>12.2%}")
    
    if outperformance > 0:
        print(f"\n  ✅ Strategy outperformed buy & hold by {outperformance:.2%}")
    else:
        print(f"\n  ❌ Strategy underperformed buy & hold by {abs(outperformance):.2%}")
    
    print("="*60 + "\n")


def calculate_drawdown_series(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate drawdown series for plotting.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with cumulative_returns column
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with drawdown column added
    """
    
    df = df.copy()
    
    cumulative = df['cumulative_returns']
    running_max = cumulative.cummax()
    df['drawdown'] = (cumulative - running_max) / running_max
    
    return df

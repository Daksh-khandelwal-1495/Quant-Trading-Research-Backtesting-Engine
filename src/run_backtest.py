"""
Main Script to Run Backtests
Orchestrates the entire backtesting workflow.
"""

import sys
import os
from datetime import datetime

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__)))

from data_loader import load_data
from indicators import add_sma, add_zscore, add_rsi, add_bollinger_bands
from strategies import sma_crossover, mean_reversion, rsi_strategy
from backtester import run_backtest, calculate_drawdown_series
from results import plot_all_results, create_summary_report


def run_sma_strategy(symbol: str = "AAPL", fast: int = 20, slow: int = 50,
                     start_date: str = None, end_date: str = None,
                     transaction_cost: float = 0.001):
    """
    Run SMA Crossover Strategy backtest.
    
    Parameters:
    -----------
    symbol : str
        Stock ticker symbol
    fast : int
        Fast SMA window
    slow : int
        Slow SMA window
    start_date : str
        Start date for backtest (YYYY-MM-DD)
    end_date : str
        End date for backtest (YYYY-MM-DD)
    transaction_cost : float
        Transaction cost percentage
    """
    
    print("\n" + "="*70)
    print(f"🚀 RUNNING SMA CROSSOVER STRATEGY BACKTEST")
    print("="*70)
    print(f"Symbol: {symbol}")
    print(f"Fast SMA: {fast}, Slow SMA: {slow}")
    print(f"Transaction Cost: {transaction_cost*100:.2f}%")
    print("="*70 + "\n")
    
    # Load data
    df = load_data(symbol, source="yfinance", start_date=start_date, end_date=end_date)
    
    # Add indicators
    df = add_sma(df, fast=fast, slow=slow)
    
    # Apply strategy
    df = sma_crossover(df, fast=fast, slow=slow)
    
    # Run backtest
    metrics, df_results = run_backtest(df, transaction_cost=transaction_cost)
    
    # Calculate drawdown
    df_results = calculate_drawdown_series(df_results)
    
    # Generate visualizations
    plot_all_results(df_results, strategy_name=f"SMA Crossover ({fast}/{slow})", 
                    fast=fast, slow=slow)
    
    # Create summary report
    summary = create_summary_report(metrics, df_results, 
                                   strategy_name=f"SMA {fast}/{slow}")
    print("\n📋 Summary Report:")
    print(summary.to_string(index=False))
    
    return metrics, df_results


def run_mean_reversion_strategy(symbol: str = "AAPL", window: int = 20,
                                z_entry: float = 1.0, z_exit: float = 0.2,
                                start_date: str = None, end_date: str = None,
                                transaction_cost: float = 0.001):
    """
    Run Mean Reversion Strategy backtest.
    
    Parameters:
    -----------
    symbol : str
        Stock ticker symbol
    window : int
        Z-score calculation window
    z_entry : float
        Entry threshold
    z_exit : float
        Exit threshold
    start_date : str
        Start date for backtest
    end_date : str
        End date for backtest
    transaction_cost : float
        Transaction cost percentage
    """
    
    print("\n" + "="*70)
    print(f"🚀 RUNNING MEAN REVERSION STRATEGY BACKTEST")
    print("="*70)
    print(f"Symbol: {symbol}")
    print(f"Window: {window}, Entry Z: ±{z_entry}, Exit Z: ±{z_exit}")
    print(f"Transaction Cost: {transaction_cost*100:.2f}%")
    print("="*70 + "\n")
    
    # Load data
    df = load_data(symbol, source="yfinance", start_date=start_date, end_date=end_date)
    
    # Add indicators
    df = add_zscore(df, window=window)
    
    # Apply strategy
    df = mean_reversion(df, window=window, z_entry=z_entry, z_exit=z_exit)
    
    # Run backtest
    metrics, df_results = run_backtest(df, transaction_cost=transaction_cost)
    
    # Calculate drawdown
    df_results = calculate_drawdown_series(df_results)
    
    # Generate visualizations
    plot_all_results(df_results, 
                    strategy_name=f"Mean Reversion (Z={z_entry})", 
                    fast=window, slow=window)
    
    # Create summary report
    summary = create_summary_report(metrics, df_results, 
                                   strategy_name=f"Mean Rev (W={window})")
    print("\n📋 Summary Report:")
    print(summary.to_string(index=False))
    
    return metrics, df_results


def compare_strategies(symbol: str = "AAPL", start_date: str = None, 
                      end_date: str = None):
    """
    Compare multiple strategies side by side.
    
    Parameters:
    -----------
    symbol : str
        Stock ticker symbol
    start_date : str
        Start date for backtest
    end_date : str
        End date for backtest
    """
    
    print("\n" + "="*70)
    print(f"📊 COMPARING MULTIPLE STRATEGIES FOR {symbol}")
    print("="*70 + "\n")
    
    results = {}
    
    # Strategy 1: SMA Crossover (20/50)
    print("\n--- Strategy 1: SMA Crossover (20/50) ---")
    m1, _ = run_sma_strategy(symbol, fast=20, slow=50, 
                            start_date=start_date, end_date=end_date)
    results['SMA 20/50'] = m1
    
    # Strategy 2: SMA Crossover (50/200)
    print("\n--- Strategy 2: SMA Crossover (50/200) ---")
    m2, _ = run_sma_strategy(symbol, fast=50, slow=200, 
                            start_date=start_date, end_date=end_date)
    results['SMA 50/200'] = m2
    
    # Strategy 3: Mean Reversion
    print("\n--- Strategy 3: Mean Reversion ---")
    m3, _ = run_mean_reversion_strategy(symbol, window=20, z_entry=1.0, 
                                       z_exit=0.2, start_date=start_date, 
                                       end_date=end_date)
    results['Mean Reversion'] = m3
    
    # Create comparison table
    print("\n" + "="*70)
    print("📊 STRATEGY COMPARISON")
    print("="*70)
    
    import pandas as pd
    comparison = pd.DataFrame({
        'Strategy': list(results.keys()),
        'Total Return': [f"{m['total_return']:.2%}" for m in results.values()],
        'Sharpe Ratio': [f"{m['sharpe_ratio']:.2f}" for m in results.values()],
        'Max Drawdown': [f"{m['max_drawdown']:.2%}" for m in results.values()],
        'Win Rate': [f"{m['win_rate']:.2%}" for m in results.values()],
        'Total Trades': [f"{m['total_trades']:.0f}" for m in results.values()]
    })
    
    print(comparison.to_string(index=False))
    print("="*70 + "\n")
    
    return results


if __name__ == "__main__":
    """
    Example usage:
    
    Run a single strategy:
    >>> metrics, df = run_sma_strategy("AAPL", fast=20, slow=50, start_date="2020-01-01")
    
    Run mean reversion:
    >>> metrics, df = run_mean_reversion_strategy("AAPL", window=20)
    
    Compare multiple strategies:
    >>> results = compare_strategies("AAPL", start_date="2020-01-01")
    """
    
    # Example: Run SMA Crossover Strategy
    print("Running example backtest...")
    print("Feel free to modify the parameters below:\n")
    
    # Uncomment one of the following to run:
    
    # Example 1: SMA Crossover
    metrics, df = run_sma_strategy(
        symbol="AAPL",           # Change to any stock (e.g., "TCS.NS", "MSFT")
        fast=20,                 # Fast SMA window
        slow=50,                 # Slow SMA window
        start_date="2020-01-01", # Start date
        end_date=None,           # End date (None = today)
        transaction_cost=0.001   # 0.1% transaction cost
    )
    
    # Example 2: Mean Reversion
    # metrics, df = run_mean_reversion_strategy(
    #     symbol="AAPL",
    #     window=20,
    #     z_entry=1.0,
    #     z_exit=0.2,
    #     start_date="2020-01-01"
    # )
    
    # Example 3: Compare Strategies
    # results = compare_strategies("AAPL", start_date="2020-01-01")

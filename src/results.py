"""
Results Visualization Module
Provides plotting functions for backtesting results.
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from typing import Optional


def plot_equity_curve(df: pd.DataFrame, title: str = "Equity Curve", 
                     figsize: tuple = (14, 7), save_path: Optional[str] = None) -> None:
    """
    Plot cumulative returns (equity curve) for strategy vs buy & hold.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with cumulative_returns and buy_hold_returns columns
    title : str
        Plot title
    figsize : tuple
        Figure size (width, height)
    save_path : str, optional
        Path to save the plot
    """
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot equity curves
    ax.plot(df['Date'], df['cumulative_returns'], label='Strategy', linewidth=2, color='#2E86AB')
    ax.plot(df['Date'], df['buy_hold_returns'], label='Buy & Hold', 
            linewidth=2, linestyle='--', color='#A23B72')
    
    # Add horizontal line at 1.0 (initial capital)
    ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5)
    
    # Formatting
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_ylabel('Cumulative Returns', fontsize=12, fontweight='bold')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.legend(loc='best', fontsize=11)
    ax.grid(True, alpha=0.3)
    
    # Format y-axis as percentage
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.2f}x'))
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"💾 Saved equity curve to {save_path}")
    
    plt.show()


def plot_indicators(df: pd.DataFrame, fast: int = 20, slow: int = 50,
                   title: str = "Price & Indicators", figsize: tuple = (14, 7),
                   save_path: Optional[str] = None) -> None:
    """
    Plot price along with technical indicators.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with Close, SMA columns, and optional signal
    fast : int
        Fast SMA window
    slow : int
        Slow SMA window
    title : str
        Plot title
    figsize : tuple
        Figure size
    save_path : str, optional
        Path to save the plot
    """
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot price
    ax.plot(df['Date'], df['Close'], label='Close Price', linewidth=1.5, color='black', alpha=0.7)
    
    # Plot SMAs if available
    sma_fast_col = f'SMA_{fast}'
    sma_slow_col = f'SMA_{slow}'
    
    if sma_fast_col in df.columns:
        ax.plot(df['Date'], df[sma_fast_col], label=f'SMA {fast}', 
                linewidth=2, color='#06A77D', alpha=0.8)
    
    if sma_slow_col in df.columns:
        ax.plot(df['Date'], df[sma_slow_col], label=f'SMA {slow}', 
                linewidth=2, color='#D62246', alpha=0.8)
    
    # Add buy/sell markers if signal column exists
    if 'signal' in df.columns and 'position' in df.columns:
        # Find buy signals (position changes from 0 to 1)
        buy_signals = (df['position'].diff() > 0)
        sell_signals = (df['position'].diff() < 0)
        
        ax.scatter(df.loc[buy_signals, 'Date'], df.loc[buy_signals, 'Close'],
                  marker='^', color='green', s=100, label='Buy', zorder=5)
        ax.scatter(df.loc[sell_signals, 'Date'], df.loc[sell_signals, 'Close'],
                  marker='v', color='red', s=100, label='Sell', zorder=5)
    
    # Formatting
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_ylabel('Price', fontsize=12, fontweight='bold')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.legend(loc='best', fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"💾 Saved indicators plot to {save_path}")
    
    plt.show()


def plot_drawdown(df: pd.DataFrame, title: str = "Drawdown Chart",
                 figsize: tuple = (14, 5), save_path: Optional[str] = None) -> None:
    """
    Plot drawdown over time.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with drawdown column (or will calculate it)
    title : str
        Plot title
    figsize : tuple
        Figure size
    save_path : str, optional
        Path to save the plot
    """
    
    # Calculate drawdown if not present
    if 'drawdown' not in df.columns:
        cumulative = df['cumulative_returns']
        running_max = cumulative.cummax()
        df['drawdown'] = (cumulative - running_max) / running_max
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot drawdown
    ax.fill_between(df['Date'], df['drawdown'], 0, color='#D62246', alpha=0.3)
    ax.plot(df['Date'], df['drawdown'], color='#D62246', linewidth=2)
    
    # Add horizontal line at 0
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    
    # Formatting
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_ylabel('Drawdown', fontsize=12, fontweight='bold')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    # Format y-axis as percentage
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.1%}'))
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"💾 Saved drawdown chart to {save_path}")
    
    plt.show()


def plot_returns_distribution(df: pd.DataFrame, title: str = "Returns Distribution",
                              figsize: tuple = (14, 5), save_path: Optional[str] = None) -> None:
    """
    Plot histogram of strategy returns.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with strategy_returns column
    title : str
        Plot title
    figsize : tuple
        Figure size
    save_path : str, optional
        Path to save the plot
    """
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
    
    # Histogram
    returns = df['strategy_returns'].dropna()
    ax1.hist(returns, bins=50, color='#2E86AB', alpha=0.7, edgecolor='black')
    ax1.axvline(x=0, color='red', linestyle='--', linewidth=2)
    ax1.axvline(x=returns.mean(), color='green', linestyle='--', linewidth=2, 
                label=f'Mean: {returns.mean():.4f}')
    ax1.set_xlabel('Daily Returns', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Frequency', fontsize=11, fontweight='bold')
    ax1.set_title('Returns Histogram', fontsize=12, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Q-Q plot (approximate normality check)
    from scipy import stats
    stats.probplot(returns, dist="norm", plot=ax2)
    ax2.set_title('Q-Q Plot (Normality Check)', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    
    plt.suptitle(title, fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"💾 Saved returns distribution to {save_path}")
    
    plt.show()


def plot_all_results(df: pd.DataFrame, strategy_name: str = "Strategy",
                    fast: int = 20, slow: int = 50, 
                    save_dir: Optional[str] = None) -> None:
    """
    Generate all visualization plots.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with backtest results
    strategy_name : str
        Name of the strategy for titles
    fast : int
        Fast SMA window (if applicable)
    slow : int
        Slow SMA window (if applicable)
    save_dir : str, optional
        Directory to save plots
    """
    
    print("\n📊 Generating visualizations...")
    
    # Plot 1: Price & Indicators
    save_path = f"{save_dir}/indicators.png" if save_dir else None
    plot_indicators(df, fast, slow, title=f"{strategy_name} - Price & Indicators", 
                   save_path=save_path)
    
    # Plot 2: Equity Curve
    save_path = f"{save_dir}/equity_curve.png" if save_dir else None
    plot_equity_curve(df, title=f"{strategy_name} - Equity Curve", save_path=save_path)
    
    # Plot 3: Drawdown
    save_path = f"{save_dir}/drawdown.png" if save_dir else None
    plot_drawdown(df, title=f"{strategy_name} - Drawdown", save_path=save_path)
    
    # Plot 4: Returns Distribution
    save_path = f"{save_dir}/returns_distribution.png" if save_dir else None
    plot_returns_distribution(df, title=f"{strategy_name} - Returns Distribution", 
                             save_path=save_path)
    
    print("✅ All visualizations generated!")


def create_summary_report(metrics: dict, df: pd.DataFrame, 
                         strategy_name: str = "Strategy") -> pd.DataFrame:
    """
    Create a summary report DataFrame for easy comparison.
    
    Parameters:
    -----------
    metrics : dict
        Performance metrics dictionary
    df : pd.DataFrame
        Backtest results DataFrame
    strategy_name : str
        Name of the strategy
    
    Returns:
    --------
    pd.DataFrame
        Summary report
    """
    
    summary = pd.DataFrame({
        'Metric': [
            'Strategy',
            'Total Return',
            'Annualized Return',
            'Sharpe Ratio',
            'Sortino Ratio',
            'Max Drawdown',
            'Win Rate',
            'Total Trades',
            'Trading Days',
            'Period (Years)'
        ],
        'Value': [
            strategy_name,
            f"{metrics['total_return']:.2%}",
            f"{metrics['annualized_return']:.2%}",
            f"{metrics['sharpe_ratio']:.2f}",
            f"{metrics['sortino_ratio']:.2f}",
            f"{metrics['max_drawdown']:.2%}",
            f"{metrics['win_rate']:.2%}",
            f"{metrics['total_trades']:.0f}",
            f"{metrics['trading_days']:.0f}",
            f"{metrics['years']:.1f}"
        ]
    })
    
    return summary

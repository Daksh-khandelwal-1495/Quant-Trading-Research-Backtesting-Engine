"""
Example: Complete Backtest Workflow
This script demonstrates a complete backtesting workflow from start to finish.
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from data_loader import load_data
from indicators import add_sma, add_zscore
from strategies import sma_crossover, mean_reversion
from backtester import run_backtest, calculate_drawdown_series
from results import plot_all_results, create_summary_report
import pandas as pd


def example_complete_workflow():
    """
    A complete example showing the full workflow.
    """
    
    print("\n" + "="*80)
    print("🚀 COMPLETE BACKTESTING WORKFLOW EXAMPLE")
    print("="*80)
    
    # ==================== STEP 1: LOAD DATA ====================
    print("\n📥 STEP 1: Loading historical data...")
    
    symbol = "AAPL"  # Change this to any stock you want to test
    start_date = "2020-01-01"
    
    df = load_data(symbol, source="yfinance", start_date=start_date)
    
    print(f"\n✅ Loaded {len(df)} days of data for {symbol}")
    print(f"   Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"   Price range: ${df['Close'].min():.2f} - ${df['Close'].max():.2f}")
    
    # ==================== STEP 2: ADD INDICATORS ====================
    print("\n📊 STEP 2: Adding technical indicators...")
    
    # Add SMA indicators
    df = add_sma(df, fast=20, slow=50)
    
    # ==================== STEP 3: APPLY STRATEGY ====================
    print("\n🎯 STEP 3: Applying trading strategy...")
    
    df = sma_crossover(df, fast=20, slow=50)
    
    # ==================== STEP 4: RUN BACKTEST ====================
    print("\n⚙️  STEP 4: Running backtest simulation...")
    
    transaction_cost = 0.001  # 0.1% per trade
    metrics, df_results = run_backtest(df, transaction_cost=transaction_cost)
    
    # Calculate additional metrics
    df_results = calculate_drawdown_series(df_results)
    
    # ==================== STEP 5: ANALYZE RESULTS ====================
    print("\n📈 STEP 5: Analyzing results...")
    
    # Create summary report
    summary = create_summary_report(metrics, df_results, 
                                   strategy_name="SMA Crossover (20/50)")
    
    print("\n" + "="*80)
    print("📋 SUMMARY REPORT")
    print("="*80)
    print(summary.to_string(index=False))
    
    # Show trade details
    trades = (df_results['position'].diff() != 0).sum()
    long_days = (df_results['position'] == 1).sum()
    flat_days = (df_results['position'] == 0).sum()
    
    print("\n" + "="*80)
    print("📊 TRADING STATISTICS")
    print("="*80)
    print(f"  Total Trades: {trades}")
    print(f"  Days in Position: {long_days} ({long_days/len(df_results)*100:.1f}%)")
    print(f"  Days Flat: {flat_days} ({flat_days/len(df_results)*100:.1f}%)")
    print(f"  Avg Days per Trade: {long_days/trades if trades > 0 else 0:.1f}")
    
    # Show best and worst days
    print("\n" + "="*80)
    print("💰 BEST & WORST TRADING DAYS")
    print("="*80)
    
    strategy_returns = df_results['strategy_returns'].dropna()
    best_day = strategy_returns.max()
    worst_day = strategy_returns.min()
    avg_positive = strategy_returns[strategy_returns > 0].mean()
    avg_negative = strategy_returns[strategy_returns < 0].mean()
    
    print(f"  Best Day Return: {best_day:.2%}")
    print(f"  Worst Day Return: {worst_day:.2%}")
    print(f"  Avg Winning Day: {avg_positive:.2%}")
    print(f"  Avg Losing Day: {avg_negative:.2%}")
    
    # ==================== STEP 6: VISUALIZE ====================
    print("\n" + "="*80)
    print("📊 STEP 6: Generating visualizations...")
    print("="*80)
    
    plot_all_results(df_results, strategy_name=f"{symbol} - SMA Crossover (20/50)", 
                    fast=20, slow=50)
    
    # ==================== STEP 7: EXPORT RESULTS ====================
    print("\n" + "="*80)
    print("💾 STEP 7: Exporting results...")
    print("="*80)
    
    # Save results to CSV
    output_file = f"backtest_results_{symbol}.csv"
    df_results.to_csv(output_file, index=False)
    print(f"✅ Results saved to: {output_file}")
    
    # Save summary metrics
    metrics_file = f"backtest_metrics_{symbol}.txt"
    with open(metrics_file, 'w') as f:
        f.write(f"Backtest Metrics for {symbol}\n")
        f.write("="*50 + "\n\n")
        for key, value in metrics.items():
            f.write(f"{key}: {value}\n")
    
    print(f"✅ Metrics saved to: {metrics_file}")
    
    print("\n" + "="*80)
    print("✅ WORKFLOW COMPLETE!")
    print("="*80)
    print("\n📌 Next steps:")
    print("   1. Review the generated charts")
    print("   2. Analyze the CSV results file")
    print("   3. Try different parameters")
    print("   4. Test on other stocks")
    print("   5. Compare with other strategies")
    print("\n")
    
    return metrics, df_results


if __name__ == "__main__":
    # Run the complete workflow
    metrics, results_df = example_complete_workflow()
    
    # Optional: Show final performance comparison
    print("\n🎯 FINAL PERFORMANCE COMPARISON:")
    print("-"*50)
    print(f"Strategy Return:     {metrics['total_return']:>10.2%}")
    print(f"Buy & Hold Return:   {metrics['buy_hold_return']:>10.2%}")
    print(f"Outperformance:      {metrics['total_return'] - metrics['buy_hold_return']:>10.2%}")
    print("-"*50)
    
    if metrics['total_return'] > metrics['buy_hold_return']:
        print("\n✅ Strategy OUTPERFORMED buy & hold! 🎉")
    else:
        print("\n⚠️  Strategy UNDERPERFORMED buy & hold.")
        print("   Try adjusting parameters or testing a different strategy.")
    
    print("\n" + "="*80)

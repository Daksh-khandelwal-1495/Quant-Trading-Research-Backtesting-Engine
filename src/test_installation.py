"""
Quick Test Script
Run this to verify that all modules are working correctly.
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__)))

print("="*70)
print("🧪 BACKTESTING ENGINE - QUICK TEST")
print("="*70)
print("\nTesting all modules...\n")

# Test 1: Import all modules
print("Test 1: Importing modules...")
try:
    from data_loader import load_data, get_data_info
    from indicators import add_sma, add_zscore, add_rsi, add_bollinger_bands, add_ema, add_macd
    from strategies import sma_crossover, mean_reversion, rsi_strategy, momentum_strategy, bollinger_breakout
    from backtester import run_backtest, calculate_metrics, calculate_drawdown_series
    from results import plot_equity_curve, plot_indicators, plot_drawdown, create_summary_report
    print("✅ All modules imported successfully!")
except Exception as e:
    print(f"❌ Import failed: {e}")
    sys.exit(1)

# Test 2: Check dependencies
print("\nTest 2: Checking dependencies...")
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import yfinance as yf
    print("✅ All dependencies available!")
    print(f"   - pandas: {pd.__version__}")
    print(f"   - numpy: {np.__version__}")
    print(f"   - matplotlib: {plt.matplotlib.__version__}")
except Exception as e:
    print(f"❌ Dependency check failed: {e}")
    print("\nPlease install missing dependencies:")
    print("pip install -r requirements.txt")
    sys.exit(1)

# Test 3: Test data loading
print("\nTest 3: Testing data loader...")
try:
    # Use a short date range for quick testing
    df = load_data("AAPL", source="yfinance", start_date="2024-01-01", end_date="2024-01-31")
    
    # Validate data
    assert len(df) > 0, "No data loaded"
    assert 'Close' in df.columns, "Missing Close column"
    assert 'returns' in df.columns, "Missing returns column"
    
    print(f"✅ Data loader working! Loaded {len(df)} rows")
except Exception as e:
    print(f"❌ Data loader test failed: {e}")
    print("\nNote: This test requires internet connection to download data.")
    sys.exit(1)

# Test 4: Test indicators
print("\nTest 4: Testing indicators...")
try:
    df_test = df.copy()
    
    # Test SMA
    df_test = add_sma(df_test, fast=5, slow=10)
    assert 'SMA_5' in df_test.columns, "SMA not added"
    
    # Test Z-score
    df_test = add_zscore(df_test, window=10)
    assert 'zscore' in df_test.columns, "Z-score not added"
    
    # Test RSI
    df_test = add_rsi(df_test, window=14)
    assert 'RSI' in df_test.columns, "RSI not added"
    
    print("✅ All indicators working!")
except Exception as e:
    print(f"❌ Indicator test failed: {e}")
    sys.exit(1)

# Test 5: Test strategies
print("\nTest 5: Testing strategies...")
try:
    # Test SMA Crossover
    df_sma = df.copy()
    df_sma = add_sma(df_sma, fast=5, slow=10)
    df_sma = sma_crossover(df_sma, fast=5, slow=10)
    assert 'signal' in df_sma.columns, "SMA strategy failed"
    
    # Test Mean Reversion
    df_mr = df.copy()
    df_mr = add_zscore(df_mr, window=10)
    df_mr = mean_reversion(df_mr, window=10, z_entry=1.0, z_exit=0.2)
    assert 'signal' in df_mr.columns, "Mean reversion strategy failed"
    
    print("✅ All strategies working!")
except Exception as e:
    print(f"❌ Strategy test failed: {e}")
    sys.exit(1)

# Test 6: Test backtester
print("\nTest 6: Testing backtester...")
try:
    metrics, df_results = run_backtest(df_sma, transaction_cost=0.001)
    
    # Validate metrics
    required_metrics = ['total_return', 'sharpe_ratio', 'max_drawdown', 'win_rate']
    for metric in required_metrics:
        assert metric in metrics, f"Missing metric: {metric}"
    
    # Validate results DataFrame
    assert 'cumulative_returns' in df_results.columns, "Missing cumulative returns"
    assert 'strategy_returns' in df_results.columns, "Missing strategy returns"
    
    print("✅ Backtester working!")
    print(f"   - Total Return: {metrics['total_return']:.2%}")
    print(f"   - Sharpe Ratio: {metrics['sharpe_ratio']:.2f}")
except Exception as e:
    print(f"❌ Backtester test failed: {e}")
    sys.exit(1)

# Test 7: Test results module
print("\nTest 7: Testing results module...")
try:
    # Test summary report (don't display plots in test)
    summary = create_summary_report(metrics, df_results, strategy_name="Test Strategy")
    assert len(summary) > 0, "Summary report empty"
    
    print("✅ Results module working!")
except Exception as e:
    print(f"❌ Results module test failed: {e}")
    sys.exit(1)

# Test 8: Quick integration test
print("\nTest 8: Running integration test...")
try:
    # Run a complete workflow (small dataset)
    df_int = load_data("MSFT", source="yfinance", start_date="2024-01-01", end_date="2024-01-31")
    df_int = add_sma(df_int, fast=3, slow=7)
    df_int = sma_crossover(df_int, fast=3, slow=7)
    metrics_int, df_int_results = run_backtest(df_int, transaction_cost=0.001)
    
    print("✅ Integration test passed!")
    print(f"   - Backtest period: {len(df_int)} days")
    print(f"   - Strategy return: {metrics_int['total_return']:.2%}")
except Exception as e:
    print(f"❌ Integration test failed: {e}")
    sys.exit(1)

# All tests passed!
print("\n" + "="*70)
print("✅ ALL TESTS PASSED!")
print("="*70)
print("\n🎉 Your backtesting engine is ready to use!")
print("\nNext steps:")
print("  1. Run a full backtest: python run_backtest.py")
print("  2. Try the example: python example_workflow.py")
print("  3. Explore the notebook: jupyter notebook ../notebooks/experiments.ipynb")
print("\n" + "="*70)

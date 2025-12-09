# 🏗️ Architecture & Data Flow

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    BACKTESTING ENGINE                            │
│                                                                   │
│  ┌────────────────┐                                              │
│  │  Data Sources  │                                              │
│  │                │                                              │
│  │  • yFinance    │                                              │
│  │  • CSV Files   │                                              │
│  └───────┬────────┘                                              │
│          │                                                        │
│          ▼                                                        │
│  ┌──────────────────────────────────────────────────────┐        │
│  │         DATA LOADER MODULE (data_loader.py)          │        │
│  │  • Download historical data                          │        │
│  │  • Validate OHLCV format                             │        │
│  │  • Calculate daily returns                           │        │
│  └──────────────────┬───────────────────────────────────┘        │
│                     │                                             │
│                     ▼                                             │
│  ┌──────────────────────────────────────────────────────┐        │
│  │       INDICATOR ENGINE (indicators.py)               │        │
│  │  • SMA (Simple Moving Average)                       │        │
│  │  • EMA (Exponential Moving Average)                  │        │
│  │  • Z-score (Mean Reversion)                          │        │
│  │  • RSI (Relative Strength Index)                     │        │
│  │  • Bollinger Bands                                   │        │
│  │  • MACD                                              │        │
│  └──────────────────┬───────────────────────────────────┘        │
│                     │                                             │
│                     ▼                                             │
│  ┌──────────────────────────────────────────────────────┐        │
│  │        STRATEGY MODULE (strategies.py)               │        │
│  │  • SMA Crossover (trend following)                   │        │
│  │  • Mean Reversion (z-score based)                    │        │
│  │  • RSI Strategy (overbought/oversold)                │        │
│  │  • Momentum Strategy                                 │        │
│  │  • Bollinger Breakout                                │        │
│  └──────────────────┬───────────────────────────────────┘        │
│                     │                                             │
│                     ▼                                             │
│  ┌──────────────────────────────────────────────────────┐        │
│  │       BACKTESTING ENGINE (backtester.py)             │        │
│  │  • Position generation (avoid look-ahead)            │        │
│  │  • Strategy returns calculation                      │        │
│  │  • Transaction cost modeling                         │        │
│  │  • Performance metrics:                              │        │
│  │    - Total/Annualized Return                         │        │
│  │    - Sharpe/Sortino/Calmar Ratios                    │        │
│  │    - Maximum Drawdown                                │        │
│  │    - Win Rate, Volatility                            │        │
│  └──────────────────┬───────────────────────────────────┘        │
│                     │                                             │
│                     ▼                                             │
│  ┌──────────────────────────────────────────────────────┐        │
│  │        RESULTS MODULE (results.py)                   │        │
│  │  • Equity curve plots                                │        │
│  │  • Price & indicators visualization                  │        │
│  │  • Drawdown charts                                   │        │
│  │  • Returns distribution analysis                     │        │
│  │  • Summary reports                                   │        │
│  └──────────────────────────────────────────────────────┘        │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
┌──────────┐
│  INPUT   │
│  Symbol  │
│   Date   │
└────┬─────┘
     │
     ▼
┌─────────────────┐
│  Load Data      │ ← yFinance / CSV
│  (OHLCV + Date) │
└────┬────────────┘
     │
     ▼
┌─────────────────┐
│ Add Indicators  │
│ (SMA, RSI, etc) │
└────┬────────────┘
     │
     ▼
┌─────────────────┐
│ Apply Strategy  │
│ (Generate      │
│  Signals)       │
└────┬────────────┘
     │
     ▼
┌─────────────────┐
│ Run Backtest    │
│ (Simulate       │
│  Trades)        │
└────┬────────────┘
     │
     ▼
┌─────────────────┐
│ Calculate       │
│ Metrics         │
└────┬────────────┘
     │
     ▼
┌─────────────────┐
│  Visualize &    │
│  Report         │
└────┬────────────┘
     │
     ▼
┌──────────┐
│  OUTPUT  │
│ • Charts │
│ • Metrics│
│ • CSV    │
└──────────┘
```

## Module Interactions

```
┌──────────────────────────────────────────────────────────────┐
│                     User Interface Layer                      │
│                                                                │
│  ┌─────────────────┐  ┌──────────────────┐  ┌─────────────┐ │
│  │  run_backtest   │  │  example_workflow │  │  Jupyter    │ │
│  │      .py        │  │       .py         │  │  Notebook   │ │
│  └────────┬────────┘  └─────────┬────────┘  └──────┬──────┘ │
│           │                     │                    │        │
└───────────┼─────────────────────┼────────────────────┼────────┘
            │                     │                    │
            └─────────────────────┼────────────────────┘
                                  │
┌─────────────────────────────────┼────────────────────────────┐
│                        Core Logic Layer                       │
│                                 │                             │
│    ┌────────────────────────────┼──────────────┐             │
│    │                            ▼               │             │
│    │        ┌──────────────────────────────┐   │             │
│    │        │     data_loader.py           │   │             │
│    │        │  (Load & validate data)      │   │             │
│    │        └──────────┬───────────────────┘   │             │
│    │                   │                        │             │
│    │        ┌──────────▼───────────────────┐   │             │
│    │        │     indicators.py            │   │             │
│    │        │  (Calculate indicators)      │   │             │
│    │        └──────────┬───────────────────┘   │             │
│    │                   │                        │             │
│    │        ┌──────────▼───────────────────┐   │             │
│    │        │     strategies.py            │   │             │
│    │        │  (Generate signals)          │   │             │
│    │        └──────────┬───────────────────┘   │             │
│    │                   │                        │             │
│    │        ┌──────────▼───────────────────┐   │             │
│    │        │     backtester.py            │   │             │
│    │        │  (Simulate & calculate)      │   │             │
│    │        └──────────┬───────────────────┘   │             │
│    │                   │                        │             │
│    │        ┌──────────▼───────────────────┐   │             │
│    │        │     results.py               │   │             │
│    │        │  (Visualize & report)        │   │             │
│    │        └──────────────────────────────┘   │             │
│    │                                            │             │
│    └────────────────────────────────────────────┘             │
│                                                                │
└────────────────────────────────────────────────────────────────┘

                                  │
┌─────────────────────────────────┼────────────────────────────┐
│                        Data Layer                             │
│                                 ▼                             │
│    ┌──────────────┐      ┌──────────────┐                    │
│    │   yFinance   │      │   CSV Files  │                    │
│    │     API      │      │   (data/)    │                    │
│    └──────────────┘      └──────────────┘                    │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

## Signal Flow in Backtesting

```
Day 1:  Price=$100  SMA_fast=$98   SMA_slow=$95   
        → Signal=1 (buy)  → Position=0 (previous day)  → No trade

Day 2:  Price=$102  SMA_fast=$99   SMA_slow=$96   
        → Signal=1 (hold) → Position=1 (today)        → Buy executed
        → Return=+2%      → Strategy Return=+2%

Day 3:  Price=$101  SMA_fast=$100  SMA_slow=$97   
        → Signal=1 (hold) → Position=1 (maintain)     → Hold
        → Return=-1%      → Strategy Return=-1%

Day 4:  Price=$99   SMA_fast=$99.5 SMA_slow=$98.5
        → Signal=0 (sell) → Position=1 (still long)   → Hold
        → Return=-2%      → Strategy Return=-2%

Day 5:  Price=$100  SMA_fast=$99   SMA_slow=$99.2
        → Signal=0 (flat) → Position=0 (sell executed) → Sell executed
        → Return=+1%      → Strategy Return=0%

Cumulative Return = (1.02 * 0.99 * 0.98 * 1.00) - 1 = -1.02%
```

## File Dependencies

```
run_backtest.py
    ├── imports data_loader.py
    ├── imports indicators.py
    ├── imports strategies.py
    ├── imports backtester.py
    └── imports results.py

example_workflow.py
    ├── imports data_loader.py
    ├── imports indicators.py
    ├── imports strategies.py
    ├── imports backtester.py
    └── imports results.py

experiments.ipynb
    ├── imports data_loader.py
    ├── imports indicators.py
    ├── imports strategies.py
    ├── imports backtester.py
    └── imports results.py

[Core Modules - No interdependencies]
data_loader.py      → pandas, numpy, yfinance
indicators.py       → pandas, numpy
strategies.py       → pandas, numpy
backtester.py       → pandas, numpy
results.py          → pandas, numpy, matplotlib
```

## Class & Function Relationships

```
data_loader.py
    └── load_data(symbol, source, csv_path, start_date, end_date)
        └── Returns: DataFrame[Date, OHLCV, returns]

indicators.py
    ├── add_sma(df, fast, slow)
    ├── add_zscore(df, window)
    ├── add_rsi(df, window)
    ├── add_bollinger_bands(df, window, num_std)
    ├── add_ema(df, fast, slow)
    └── add_macd(df, fast, slow, signal)
        └── Returns: DataFrame with indicator columns

strategies.py
    ├── sma_crossover(df, fast, slow)
    ├── mean_reversion(df, window, z_entry, z_exit)
    ├── rsi_strategy(df, oversold, overbought)
    ├── momentum_strategy(df, lookback, threshold)
    └── bollinger_breakout(df)
        └── Returns: DataFrame with 'signal' column

backtester.py
    ├── run_backtest(df, transaction_cost)
    │   ├── Calls: calculate_metrics(df)
    │   └── Returns: (metrics_dict, df_results)
    ├── calculate_metrics(df, transaction_cost)
    │   └── Returns: metrics_dict
    └── calculate_drawdown_series(df)
        └── Returns: DataFrame with drawdown column

results.py
    ├── plot_equity_curve(df, title, figsize, save_path)
    ├── plot_indicators(df, fast, slow, title, figsize, save_path)
    ├── plot_drawdown(df, title, figsize, save_path)
    ├── plot_returns_distribution(df, title, figsize, save_path)
    ├── plot_all_results(df, strategy_name, fast, slow, save_dir)
    └── create_summary_report(metrics, df, strategy_name)
        └── Returns: Summary DataFrame
```

---

This architecture ensures:
- ✅ Clear separation of concerns
- ✅ Modular design
- ✅ Easy to extend
- ✅ Minimal coupling
- ✅ Maximum cohesion

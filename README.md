# 📊 Quant Trading Research & Backtesting Engine

**Version:** 1.0  
**Author:** Daksh Khandelwal  
**Tech Stack:** Python, Pandas, NumPy, Matplotlib

A lightweight, modular backtesting engine for simulating trading strategies using historical stock price data.

---

## 🎯 Project Overview

This backtesting engine allows you to:

✅ Load historical stock data from yFinance or CSV files  
✅ Calculate technical indicators (SMA, Z-score, RSI, Bollinger Bands, MACD)  
✅ Implement custom trading strategies (SMA Crossover, Mean Reversion, etc.)  
✅ Backtest strategies with realistic performance metrics  
✅ Visualize results with comprehensive charts  
✅ Compare multiple strategies side-by-side  

---

## 📁 Project Structure

```
quant-backtester/
│
├── data/                    # Store CSV data files here
│   └── stocks.csv
│
├── src/                     # Core modules
│   ├── __init__.py
│   ├── data_loader.py      # Load data from yFinance or CSV
│   ├── indicators.py       # Technical indicators (SMA, Z-score, RSI, etc.)
│   ├── strategies.py       # Trading strategies
│   ├── backtester.py       # Backtesting engine & metrics
│   ├── results.py          # Visualization tools
│   └── run_backtest.py     # Main orchestration script
│
├── notebooks/               # Jupyter notebooks for experiments
│   └── experiments.ipynb
│
├── README.md
└── requirements.txt
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd quant-backtester

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Your First Backtest

```python
# Navigate to src folder
cd src

# Run the example backtest
python run_backtest.py
```

This will:
- Download AAPL stock data from Yahoo Finance
- Apply SMA Crossover strategy (20/50)
- Display performance metrics
- Generate visualization charts

---

## 📖 Usage Guide

### Example 1: SMA Crossover Strategy

```python
from data_loader import load_data
from indicators import add_sma
from strategies import sma_crossover
from backtester import run_backtest
from results import plot_all_results

# Load data
df = load_data("AAPL", source="yfinance", start_date="2020-01-01")

# Add indicators
df = add_sma(df, fast=20, slow=50)

# Apply strategy
df = sma_crossover(df, fast=20, slow=50)

# Run backtest
metrics, df_results = run_backtest(df, transaction_cost=0.001)

# Visualize
plot_all_results(df_results, strategy_name="SMA 20/50", fast=20, slow=50)
```

### Example 2: Mean Reversion Strategy

```python
from indicators import add_zscore
from strategies import mean_reversion

# Load data
df = load_data("MSFT", source="yfinance", start_date="2019-01-01")

# Add Z-score indicator
df = add_zscore(df, window=20)

# Apply mean reversion strategy
df = mean_reversion(df, window=20, z_entry=1.0, z_exit=0.2)

# Backtest
metrics, df_results = run_backtest(df)

# Visualize
plot_all_results(df_results, strategy_name="Mean Reversion")
```

### Example 3: Using CSV Data

```python
# Load from local CSV file
df = load_data("TCS", source="csv", csv_path="data/TCS_historical.csv")

# Continue with strategy as usual...
```

---

## 📊 Available Strategies

### 1. **SMA Crossover**
- **Buy:** When fast SMA > slow SMA
- **Sell:** When fast SMA < slow SMA
- **Parameters:** `fast`, `slow` (window sizes)

### 2. **Mean Reversion (Z-score)**
- **Long:** When z-score < -z_entry
- **Short:** When z-score > z_entry
- **Exit:** When z-score returns to ±z_exit
- **Parameters:** `window`, `z_entry`, `z_exit`

### 3. **RSI Strategy**
- **Long:** When RSI < oversold threshold
- **Short:** When RSI > overbought threshold
- **Parameters:** `oversold` (default: 30), `overbought` (default: 70)

### 4. **Bollinger Bands Breakout**
- **Long:** When price breaks above upper band
- **Short:** When price breaks below lower band

### 5. **Momentum Strategy**
- **Long:** When momentum > threshold
- **Short:** When momentum < -threshold
- **Parameters:** `lookback`, `entry_threshold`

---

## 📈 Performance Metrics

The backtester calculates:

| Metric | Description |
|--------|-------------|
| **Total Return** | Overall return from strategy |
| **Annualized Return** | Return normalized to yearly basis |
| **Sharpe Ratio** | Risk-adjusted return (higher is better) |
| **Sortino Ratio** | Like Sharpe but only considers downside risk |
| **Calmar Ratio** | Return / Max Drawdown |
| **Max Drawdown** | Largest peak-to-trough decline |
| **Win Rate** | Percentage of profitable days |
| **Total Trades** | Number of position changes |
| **Volatility** | Annualized standard deviation |

---

## 📉 Visualization

The engine generates 4 types of charts:

1. **Price & Indicators** - Shows price with SMA lines and buy/sell markers
2. **Equity Curve** - Strategy returns vs Buy & Hold benchmark
3. **Drawdown Chart** - Visualizes peak-to-trough declines
4. **Returns Distribution** - Histogram and Q-Q plot of returns

---

## 🛠️ API Reference

### Data Loader

```python
load_data(symbol, source="yfinance", csv_path=None, start_date=None, end_date=None)
```

### Indicators

```python
add_sma(df, fast=20, slow=50)
add_zscore(df, window=20)
add_rsi(df, window=14)
add_bollinger_bands(df, window=20, num_std=2.0)
add_ema(df, fast=12, slow=26)
add_macd(df, fast=12, slow=26, signal=9)
```

### Strategies

```python
sma_crossover(df, fast=20, slow=50)
mean_reversion(df, window=20, z_entry=1.0, z_exit=0.2)
rsi_strategy(df, oversold=30, overbought=70)
bollinger_breakout(df)
momentum_strategy(df, lookback=10, entry_threshold=0.02)
```

### Backtester

```python
run_backtest(df, transaction_cost=0.0)
# Returns: (metrics_dict, dataframe_with_results)
```

### Results

```python
plot_equity_curve(df)
plot_indicators(df, fast=20, slow=50)
plot_drawdown(df)
plot_returns_distribution(df)
plot_all_results(df, strategy_name="My Strategy")
```

---

## 🎓 Using Jupyter Notebooks

For interactive experimentation:

```bash
cd notebooks
jupyter notebook experiments.ipynb
```

The notebook includes:
- Step-by-step tutorial
- Parameter optimization examples
- Strategy comparison workflows
- Custom indicator creation

---

## 🔧 Advanced Features

### Transaction Costs

```python
metrics, df = run_backtest(df, transaction_cost=0.001)  # 0.1% per trade
```

### Custom Date Ranges

```python
df = load_data("AAPL", start_date="2015-01-01", end_date="2023-12-31")
```

### Strategy Comparison

```python
from run_backtest import compare_strategies

results = compare_strategies("AAPL", start_date="2020-01-01")
```

---

## 📌 Important Notes

### ✅ What This Engine Does:
- Daily-level backtesting
- Vectorized calculations (fast!)
- Clean, modular code
- Free data sources
- Easy to extend

### ❌ What's Out of Scope:
- Tick-level or intraday data
- Market microstructure modeling
- Machine learning models
- Multi-asset portfolios
- Live trading execution

---

## 🚀 Future Extensions

Potential enhancements:
- Volatility-adjusted position sizing
- Walk-forward optimization
- Monte Carlo simulation
- Portfolio-level backtesting
- Integration with paper trading APIs

---

## 📝 Example Output

```
📊 BACKTEST RESULTS
============================================================

                    STRATEGY PERFORMANCE                    
------------------------------------------------------------
  Total Return:                 45.32%
  Annualized Return:            12.87%
  Sharpe Ratio:                  1.85
  Sortino Ratio:                 2.43
  Calmar Ratio:                  2.14
  Max Drawdown:                -15.23%
  Volatility (annual):          18.45%
  Win Rate:                     54.32%

                   BUY & HOLD BENCHMARK                    
------------------------------------------------------------
  Total Return:                 38.21%
  Annualized Return:            11.02%
  Sharpe Ratio:                  1.52
  Max Drawdown:                -22.14%

                    TRADING ACTIVITY                       
------------------------------------------------------------
  Total Trades:                     45
  Trading Days:                    756
  Period (years):                  3.0
  Transaction Cost:              0.100%

                         ALPHA                            
------------------------------------------------------------
  Outperformance:                7.11%

  ✅ Strategy outperformed buy & hold by 7.11%
```

---

## 📧 Contact

**Author:** Daksh Khandelwal  
**Project:** Quant Trading Research & Backtesting Engine  
**Version:** 1.0

---

## 📄 License

This project is for educational and research purposes.

---

Happy Backtesting! 🚀📈

# 🚀 Quick Start Guide - Quant Backtesting Engine

## Installation

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running Your First Backtest

### Option 1: Using the Python Script

```bash
cd src
python run_backtest.py
```

This will run a default SMA Crossover strategy on AAPL stock.

### Option 2: Using Jupyter Notebook

```bash
cd notebooks
jupyter notebook experiments.ipynb
```

Then run the cells sequentially to see interactive examples.

### Option 3: Custom Python Script

Create a new file (e.g., `my_backtest.py`):

```python
import sys
sys.path.append('src')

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

# Backtest
metrics, df_results = run_backtest(df, transaction_cost=0.001)

# Visualize
plot_all_results(df_results, strategy_name="My SMA Strategy", fast=20, slow=50)
```

## Example Strategies to Try

### 1. SMA Crossover (20/50)
```python
from run_backtest import run_sma_strategy
metrics, df = run_sma_strategy("AAPL", fast=20, slow=50, start_date="2020-01-01")
```

### 2. Mean Reversion
```python
from run_backtest import run_mean_reversion_strategy
metrics, df = run_mean_reversion_strategy("MSFT", window=20, z_entry=1.0, z_exit=0.2)
```

### 3. Compare Multiple Strategies
```python
from run_backtest import compare_strategies
results = compare_strategies("TSLA", start_date="2020-01-01")
```

## Stocks to Test

Popular tickers (US markets):
- AAPL (Apple)
- MSFT (Microsoft)
- GOOGL (Google)
- TSLA (Tesla)
- AMZN (Amazon)
- NVDA (NVIDIA)
- META (Meta/Facebook)

Indian stocks (add .NS suffix):
- TCS.NS (Tata Consultancy)
- INFY.NS (Infosys)
- RELIANCE.NS (Reliance Industries)

## Modifying Parameters

### SMA Crossover
- `fast`: Fast moving average window (typical: 10-50)
- `slow`: Slow moving average window (typical: 50-200)
- `transaction_cost`: Transaction cost % (e.g., 0.001 = 0.1%)

### Mean Reversion
- `window`: Z-score calculation window (typical: 20-50)
- `z_entry`: Entry threshold (typical: 0.5-2.0)
- `z_exit`: Exit threshold (typical: 0.1-0.5)

## Understanding the Output

### Metrics Explained:

- **Total Return**: Overall profit/loss
- **Sharpe Ratio**: Risk-adjusted returns (>1 is good, >2 is excellent)
- **Max Drawdown**: Worst peak-to-trough decline
- **Win Rate**: % of profitable trading days
- **Total Trades**: Number of position changes

### Charts:

1. **Price & Indicators**: Shows entry/exit signals
2. **Equity Curve**: Strategy vs Buy & Hold
3. **Drawdown**: Risk visualization
4. **Returns Distribution**: Statistical analysis

## Troubleshooting

### Data Download Issues
If yfinance fails, try:
- Check internet connection
- Use a different ticker symbol
- Add `.NS` for Indian stocks
- Try a different date range

### Import Errors
Make sure you're in the right directory:
```bash
cd BacktestingProject
python src/run_backtest.py
```

Or add the src path:
```python
import sys
sys.path.append('src')
```

## Next Steps

1. ✅ Run the example backtests
2. ✅ Modify parameters and observe changes
3. ✅ Test on different stocks
4. ✅ Compare strategies
5. ✅ Experiment in Jupyter notebook
6. ✅ Create your own custom strategy

## Need Help?

Check the full documentation in `README.md`

---

Happy Backtesting! 📊🚀

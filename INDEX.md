# 📚 PROJECT INDEX - Quick Navigation Guide

Welcome to the Quant Trading Research & Backtesting Engine!

---

## 🚀 GETTING STARTED (Choose Your Path)

### Path 1: "I want to run something NOW!" ⚡
1. Install: `pip install -r requirements.txt`
2. Test: `cd src && python test_installation.py`
3. Run: `python run_backtest.py`

### Path 2: "I want to understand first" 📖
1. Read: `QUICKSTART.md` (5 min read)
2. Read: `README.md` (comprehensive guide)
3. Explore: `ARCHITECTURE.md` (system design)

### Path 3: "I'm a visual learner" 📊
1. Open: `notebooks/experiments.ipynb`
2. Run cells sequentially
3. Modify and experiment

---

## 📁 FILE GUIDE - What's What?

### 📄 Documentation Files (Start Here!)

| File | Purpose | Read Time | For Who? |
|------|---------|-----------|----------|
| **README.md** | Complete documentation | 15 min | Everyone |
| **QUICKSTART.md** | Quick start tutorial | 5 min | Beginners |
| **PROJECT_SUMMARY.md** | Project overview & features | 10 min | Managers/Reviewers |
| **ARCHITECTURE.md** | System design & flow | 8 min | Developers |
| **INDEX.md** | This file - navigation | 3 min | Everyone |

### 🐍 Python Modules (Core Code)

| File | Lines | Purpose | Key Functions |
|------|-------|---------|---------------|
| **data_loader.py** | 157 | Load stock data | `load_data()`, `get_data_info()` |
| **indicators.py** | 163 | Technical indicators | `add_sma()`, `add_zscore()`, `add_rsi()` |
| **strategies.py** | 194 | Trading strategies | `sma_crossover()`, `mean_reversion()` |
| **backtester.py** | 187 | Backtesting engine | `run_backtest()`, `calculate_metrics()` |
| **results.py** | 310 | Visualizations | `plot_equity_curve()`, `plot_all_results()` |
| **run_backtest.py** | 237 | Main orchestrator | `run_sma_strategy()`, `compare_strategies()` |
| **example_workflow.py** | 165 | Complete example | `example_complete_workflow()` |
| **test_installation.py** | 150 | Installation test | Run to verify setup |

### 📓 Notebooks & Examples

| File | Type | Purpose | Difficulty |
|------|------|---------|-----------|
| **experiments.ipynb** | Jupyter | Interactive tutorial | Beginner-Intermediate |

### 📂 Directories

| Directory | Contains | Purpose |
|-----------|----------|---------|
| **src/** | Python modules | Core backtesting code |
| **data/** | CSV files | Local data storage (optional) |
| **notebooks/** | Jupyter notebooks | Interactive experiments |

---

## 🎯 COMMON TASKS - How to...

### How to: Run Your First Backtest
```bash
cd src
python run_backtest.py
```

### How to: Test a Different Stock
Edit `src/run_backtest.py`, line 224:
```python
symbol="TSLA"  # Change from AAPL to any ticker
```

### How to: Change Strategy Parameters
Edit `src/run_backtest.py`, lines 225-226:
```python
fast=50,   # Change from 20
slow=200,  # Change from 50
```

### How to: Use Your Own CSV Data
```python
df = load_data("STOCK", source="csv", csv_path="data/mydata.csv")
```

### How to: Add a New Indicator
1. Open `src/indicators.py`
2. Add new function following existing pattern
3. Use it in your strategy

### How to: Create a Custom Strategy
1. Open `src/strategies.py`
2. Create new function that returns signal column
3. Import and use in backtest

### How to: Compare Multiple Strategies
```bash
cd src
python run_backtest.py
# Uncomment line 244 in the file
```

### How to: Export Results to CSV
Results are automatically saved by `example_workflow.py`:
```bash
cd src
python example_workflow.py
# Check backtest_results_*.csv
```

---

## 🔍 FIND WHAT YOU NEED

### "I want to understand the metrics"
→ Read `README.md`, section "Performance Metrics"

### "I want to see example code"
→ Check `src/example_workflow.py`
→ Or open `notebooks/experiments.ipynb`

### "I want to optimize parameters"
→ Open `notebooks/experiments.ipynb`
→ Go to "Experiment 5: Parameter Optimization"

### "I want to test multiple stocks"
→ Open `notebooks/experiments.ipynb`
→ Go to "Experiment 6: Test on Different Stocks"

### "I want to understand the architecture"
→ Read `ARCHITECTURE.md`

### "I need API documentation"
→ Read `README.md`, section "API Reference"

### "Something isn't working"
→ Read `QUICKSTART.md`, section "Troubleshooting"
→ Run `src/test_installation.py` to diagnose

---

## 📊 FEATURE MATRIX

### Available Indicators ✅

| Indicator | Module | Function | Parameters |
|-----------|--------|----------|------------|
| SMA | indicators.py | `add_sma()` | fast, slow |
| EMA | indicators.py | `add_ema()` | fast, slow |
| Z-score | indicators.py | `add_zscore()` | window |
| RSI | indicators.py | `add_rsi()` | window |
| Bollinger Bands | indicators.py | `add_bollinger_bands()` | window, num_std |
| MACD | indicators.py | `add_macd()` | fast, slow, signal |

### Available Strategies ✅

| Strategy | Module | Function | Best For |
|----------|--------|----------|----------|
| SMA Crossover | strategies.py | `sma_crossover()` | Trending markets |
| Mean Reversion | strategies.py | `mean_reversion()` | Range-bound |
| RSI | strategies.py | `rsi_strategy()` | Overbought/oversold |
| Momentum | strategies.py | `momentum_strategy()` | Strong trends |
| Bollinger Breakout | strategies.py | `bollinger_breakout()` | Volatility |

### Performance Metrics ✅

| Category | Metrics Included |
|----------|-----------------|
| Returns | Total, Annualized, Buy & Hold |
| Risk-Adjusted | Sharpe, Sortino, Calmar |
| Risk | Max Drawdown, Volatility |
| Trading | Win Rate, Total Trades |

### Visualizations ✅

| Chart | What It Shows |
|-------|---------------|
| Price & Indicators | Entry/exit signals |
| Equity Curve | Strategy vs benchmark |
| Drawdown | Risk over time |
| Returns Distribution | Statistical analysis |

---

## 🎓 LEARNING PATH

### Level 1: Beginner (Day 1)
1. ✅ Read `QUICKSTART.md`
2. ✅ Run `src/test_installation.py`
3. ✅ Run `src/run_backtest.py`
4. ✅ View the generated charts

### Level 2: Intermediate (Day 2-3)
1. ✅ Open `notebooks/experiments.ipynb`
2. ✅ Run all experiments
3. ✅ Modify parameters and observe changes
4. ✅ Test different stocks

### Level 3: Advanced (Week 1)
1. ✅ Read `ARCHITECTURE.md`
2. ✅ Create custom indicator
3. ✅ Implement new strategy
4. ✅ Run parameter optimization

### Level 4: Expert (Week 2+)
1. ✅ Add position sizing
2. ✅ Implement portfolio backtest
3. ✅ Add risk management rules
4. ✅ Create walk-forward analysis

---

## 📞 QUICK REFERENCE

### File Locations
```
Documentation: README.md, QUICKSTART.md
Code: src/*.py
Notebooks: notebooks/*.ipynb
Data: data/
```

### Key Commands
```bash
# Install
pip install -r requirements.txt

# Test setup
cd src && python test_installation.py

# Run backtest
cd src && python run_backtest.py

# Example workflow
cd src && python example_workflow.py

# Jupyter
cd notebooks && jupyter notebook experiments.ipynb
```

### Import Pattern
```python
import sys
sys.path.append('src')  # If running from root

from data_loader import load_data
from indicators import add_sma
from strategies import sma_crossover
from backtester import run_backtest
from results import plot_all_results
```

---

## 🏗️ PROJECT STATS

- **Total Files:** 16
- **Python Modules:** 8
- **Lines of Code:** ~1,413
- **Documentation Pages:** 5
- **Indicators:** 6
- **Strategies:** 5
- **Metrics:** 10+
- **Charts:** 4 types

---

## ✅ PROJECT CHECKLIST

Use this to verify you have everything:

### Core Files
- ✅ README.md
- ✅ QUICKSTART.md
- ✅ PROJECT_SUMMARY.md
- ✅ ARCHITECTURE.md
- ✅ INDEX.md (this file)
- ✅ requirements.txt
- ✅ .gitignore

### Source Code
- ✅ src/__init__.py
- ✅ src/data_loader.py
- ✅ src/indicators.py
- ✅ src/strategies.py
- ✅ src/backtester.py
- ✅ src/results.py
- ✅ src/run_backtest.py
- ✅ src/example_workflow.py
- ✅ src/test_installation.py

### Notebooks
- ✅ notebooks/experiments.ipynb

### Directories
- ✅ data/
- ✅ src/
- ✅ notebooks/

---

## 🎯 NEXT ACTIONS

1. **First Time User?**
   → Run `pip install -r requirements.txt`
   → Run `cd src && python test_installation.py`
   → Read `QUICKSTART.md`

2. **Want to Code?**
   → Read `ARCHITECTURE.md`
   → Open `src/example_workflow.py`
   → Modify and experiment

3. **Visual Learner?**
   → Open `notebooks/experiments.ipynb`
   → Run cells and observe
   → Modify parameters

4. **Need Documentation?**
   → Read `README.md` for complete guide
   → Check `PROJECT_SUMMARY.md` for overview

---

## 🆘 HELP & SUPPORT

### Issue: "Module not found"
**Solution:** Make sure you're in the right directory or add:
```python
import sys
sys.path.append('src')
```

### Issue: "No data downloaded"
**Solution:** Check internet connection, try different ticker

### Issue: "Charts not showing"
**Solution:** Make sure matplotlib backend is configured
```python
import matplotlib
matplotlib.use('TkAgg')  # or 'Qt5Agg'
```

### Issue: "Installation errors"
**Solution:** Try:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

---

## 📈 SUCCESS METRICS

You'll know the project is working when:

1. ✅ `test_installation.py` passes all tests
2. ✅ `run_backtest.py` generates charts
3. ✅ Jupyter notebook runs without errors
4. ✅ You can modify parameters and see different results
5. ✅ CSV output files are generated

---

**🎉 You're all set! Choose your path above and start backtesting! 🚀**

---

*Last Updated: December 9, 2025*
*Version: 1.0*

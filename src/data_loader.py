"""
Data Loader Module
Provides functionality to load historical stock price data from yfinance or CSV files.
"""

import pandas as pd
import yfinance as yf
from typing import Optional


def load_data(symbol: str, source: str = "yfinance", csv_path: Optional[str] = None, 
              start_date: Optional[str] = None, end_date: Optional[str] = None) -> pd.DataFrame:
    """
    Loads OHLCV historical data for the given symbol.
    Adds daily returns column.
    
    Parameters:
    -----------
    symbol : str
        Stock ticker symbol (e.g., 'AAPL', 'TCS.NS')
    source : str
        Data source - either 'yfinance' or 'csv' (default: 'yfinance')
    csv_path : str, optional
        Path to CSV file if source is 'csv'
    start_date : str, optional
        Start date for data download (format: 'YYYY-MM-DD')
    end_date : str, optional
        End date for data download (format: 'YYYY-MM-DD')
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with OHLCV data and returns column
        Columns: Open, High, Low, Close, Adj Close, Volume, returns
    
    Raises:
    -------
    ValueError
        If source is invalid or required parameters are missing
    FileNotFoundError
        If CSV file path is invalid
    """
    
    if source.lower() == "yfinance":
        print(f"📥 Downloading data for {symbol} from Yahoo Finance...")
        
        # Download data from yfinance
        ticker = yf.Ticker(symbol)
        df = ticker.history(start=start_date, end=end_date, auto_adjust=False)
        
        if df.empty:
            raise ValueError(f"No data found for symbol: {symbol}")
        
        # Reset index to make Date a column
        df.reset_index(inplace=True)
        
        print(f"✅ Downloaded {len(df)} rows from {df['Date'].min().date()} to {df['Date'].max().date()}")
        
    elif source.lower() == "csv":
        if csv_path is None:
            raise ValueError("csv_path must be provided when source is 'csv'")
        
        print(f"📂 Loading data from {csv_path}...")
        
        try:
            df = pd.read_csv(csv_path)
            
            # Ensure Date column exists and is parsed
            if 'Date' in df.columns:
                df['Date'] = pd.to_datetime(df['Date'])
            elif df.index.name == 'Date':
                df.reset_index(inplace=True)
                df['Date'] = pd.to_datetime(df['Date'])
            else:
                raise ValueError("CSV must have a 'Date' column")
            
            print(f"✅ Loaded {len(df)} rows from CSV")
            
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {csv_path}")
    
    else:
        raise ValueError(f"Invalid source: {source}. Must be 'yfinance' or 'csv'")
    
    # Validate required columns
    required_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
    missing_cols = [col for col in required_cols if col not in df.columns]
    
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    
    # Add Adj Close if not present
    if 'Adj Close' not in df.columns:
        df['Adj Close'] = df['Close']
    
    # Calculate daily returns
    df['returns'] = df['Close'].pct_change()
    
    # Sort by date and reset index
    df.sort_values('Date', inplace=True)
    df.reset_index(drop=True, inplace=True)
    
    # Display data summary
    print(f"\n📊 Data Summary:")
    print(f"   Period: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"   Total Days: {len(df)}")
    print(f"   Columns: {list(df.columns)}")
    
    return df


def get_data_info(df: pd.DataFrame) -> dict:
    """
    Get summary statistics about the loaded data.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame with stock data
    
    Returns:
    --------
    dict
        Dictionary containing data statistics
    """
    
    return {
        'start_date': df['Date'].min(),
        'end_date': df['Date'].max(),
        'total_days': len(df),
        'trading_days': df['Volume'].gt(0).sum(),
        'price_range': {
            'min': df['Close'].min(),
            'max': df['Close'].max(),
            'mean': df['Close'].mean(),
            'std': df['Close'].std()
        },
        'missing_values': df.isnull().sum().to_dict()
    }

"""Price data fetching tool using Yahoo Finance."""

from typing import Optional, Dict, Any
import yfinance as yf
import pandas as pd


class PriceFetcher:
    """Fetches stock price data from Yahoo Finance."""
    
    def __init__(self):
        """Initialize price fetcher."""
        self.cache = {}
    
    def fetch_history(self, ticker: str, period: str = "1mo") -> Optional[pd.DataFrame]:
        """
        Fetch historical price data for a ticker.
        
        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL')
            period: Time period ('1d', '5d', '1mo', '3mo', '1y')
        
        Returns:
            DataFrame with OHLCV data or None if error
        """
        cache_key = f"{ticker}_{period}"
        
        # Return cached data if available
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period=period)
            
            if hist.empty:
                print(f"Warning: No data available for {ticker}")
                return None
            
            self.cache[cache_key] = hist
            return hist
            
        except Exception as e:
            print(f"Error fetching {ticker}: {e}")
            return None
    
    def get_current_price(self, ticker: str) -> Optional[float]:
        """Get current price for a ticker."""
        hist = self.fetch_history(ticker, period="1d")
        if hist is not None and not hist.empty:
            return hist['Close'].iloc[-1]
        return None
    
    def get_info(self, ticker: str) -> Dict[str, Any]:
        """Get stock info (market cap, PE ratio, etc.)."""
        try:
            stock = yf.Ticker(ticker)
            return stock.info
        except Exception as e:
            print(f"Error fetching info for {ticker}: {e}")
            return {}
    
    def clear_cache(self):
        """Clear the price cache."""
        self.cache.clear()

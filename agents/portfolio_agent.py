"""Portfolio Risk Scanner Agent."""

from typing import List, Dict, Any
import pandas as pd
import numpy as np
from datetime import datetime


class PortfolioAgent:
    """Agent responsible for portfolio risk analysis and scanning."""
    
    def __init__(self, price_fetcher, security_supervisor=None):
        """
        Initialize portfolio agent.
        
        Args:
            price_fetcher: PriceFetcher instance for getting price data
            security_supervisor: SecuritySupervisor instance for monitoring
        """
        self.price_fetcher = price_fetcher
        self.security_supervisor = security_supervisor
        self.holdings_data = []
    
    def calculate_ema(self, prices: pd.Series, period: int = 20) -> float:
        """Calculate Exponential Moving Average."""
        if len(prices) < period:
            return prices.mean()
        return prices.ewm(span=period, adjust=False).mean().iloc[-1]
    
    def calculate_sma(self, prices: pd.Series, period: int = 20) -> float:
        """Calculate Simple Moving Average."""
        if len(prices) < period:
            return prices.mean()
        return prices.rolling(window=period).mean().iloc[-1]
    
    def calculate_volatility(self, prices: pd.Series) -> float:
        """Calculate volatility (standard deviation of returns)."""
        returns = prices.pct_change().dropna()
        return returns.std() if len(returns) > 0 else 0.0
    
    def analyze_holding(self, holding: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze a single holding for risk metrics.
        
        Args:
            holding: Dict with 'ticker', 'shares', 'cost_basis'
        
        Returns:
            Analysis results with metrics and alerts
        """
        ticker = holding['ticker']
        shares = holding['shares']
        cost_basis = holding['cost_basis']
        
        # Validate API call with security supervisor
        if self.security_supervisor:
            if not self.security_supervisor.validate_api_call(
                "PortfolioAgent", f"yahoo_finance_history_{ticker}", 
                {"ticker": ticker, "period": "1mo"}
            ):
                print(f"  ⚠ Security supervisor blocked API call for {ticker}")
                # Return basic data without market metrics
                position_value = cost_basis * shares
                return {
                    'ticker': ticker,
                    'shares': shares,
                    'current_price': round(cost_basis, 2),
                    'position_value': round(position_value, 2),
                    'day_change_pct': 0.0,
                    'week_volatility': 0.0,
                    'month_volatility': 0.0,
                    'trend': 'BLOCKED',
                    'unrealized_pnl': 0.0,
                    'unrealized_pnl_pct': 0.0,
                    'is_highest_move': False,
                    'max_daily_move_1m': 0.0
                }
        
        # Fetch price data
        hist_1m = self.price_fetcher.fetch_history(ticker, period="1mo")
        hist_1w = self.price_fetcher.fetch_history(ticker, period="5d")
        
        # Handle tickers not found in Yahoo Finance (e.g., mutual funds, private holdings)
        if hist_1m is None or len(hist_1m) < 2:
            print(f"  ⚠ No price data for {ticker}, using cost basis as current price")
            # Return basic data without market metrics
            position_value = cost_basis * shares
            return {
                'ticker': ticker,
                'shares': shares,
                'current_price': round(cost_basis, 2),
                'position_value': round(position_value, 2),
                'day_change_pct': 0.0,
                'week_volatility': 0.0,
                'month_volatility': 0.0,
                'trend': 'N/A',
                'unrealized_pnl': 0.0,
                'unrealized_pnl_pct': 0.0,
                'is_highest_move': False,
                'max_daily_move_1m': 0.0
            }
        
        current_price = hist_1m['Close'].iloc[-1]
        prev_close = hist_1m['Close'].iloc[-2]
        
        # Day change
        day_change_pct = ((current_price - prev_close) / prev_close) * 100
        
        # Volatility
        week_volatility = self.calculate_volatility(hist_1w['Close']) if hist_1w is not None and len(hist_1w) > 1 else 0
        month_volatility = self.calculate_volatility(hist_1m['Close'])
        
        # Trend direction (EMA vs SMA)
        if len(hist_1m) >= 20:
            ema_20 = self.calculate_ema(hist_1m['Close'], 20)
            sma_20 = self.calculate_sma(hist_1m['Close'], 20)
            trend = "Bullish" if ema_20 > sma_20 else "Bearish"
        else:
            trend = "Neutral"
        
        # Position metrics
        position_value = current_price * shares
        unrealized_pnl = (current_price - cost_basis) * shares
        unrealized_pnl_pct = ((current_price - cost_basis) / cost_basis) * 100
        
        # Check for highest daily move
        daily_returns = hist_1m['Close'].pct_change().dropna()
        max_daily_move = daily_returns.abs().max() * 100 if len(daily_returns) > 0 else 0
        is_highest_move = abs(day_change_pct) >= max_daily_move * 0.95
        
        return {
            'ticker': ticker,
            'shares': shares,
            'current_price': round(current_price, 2),
            'position_value': round(position_value, 2),
            'day_change_pct': round(day_change_pct, 2),
            'week_volatility': round(week_volatility * 100, 2),
            'month_volatility': round(month_volatility * 100, 2),
            'trend': trend,
            'unrealized_pnl': round(unrealized_pnl, 2),
            'unrealized_pnl_pct': round(unrealized_pnl_pct, 2),
            'is_highest_move': is_highest_move,
            'max_daily_move_1m': round(max_daily_move, 2)
        }
    
    def calculate_concentration_risk(self, holdings_data: List[Dict[str, Any]]) -> List[str]:
        """Calculate portfolio concentration risk."""
        total_value = sum(h['position_value'] for h in holdings_data)
        if total_value == 0:
            return []
        
        concentration_alerts = []
        
        # Individual position concentration
        for holding in holdings_data:
            concentration = (holding['position_value'] / total_value) * 100
            holding['concentration_pct'] = round(concentration, 1)
            
            if concentration > 40:
                concentration_alerts.append(
                    f"{holding['ticker']} is {concentration:.1f}% of portfolio — high concentration risk."
                )
            elif concentration > 25:
                concentration_alerts.append(
                    f"{holding['ticker']} represents {concentration:.1f}% of portfolio — consider rebalancing."
                )
        
        # Sector concentration (tech stocks)
        tech_tickers = ['AAPL', 'GOOGL', 'GOOG', 'MSFT', 'NVDA', 'META', 'TSLA', 'AMD', 'AMZN', 'NFLX']
        tech_value = sum(h['position_value'] for h in holdings_data if h['ticker'] in tech_tickers)
        tech_concentration = (tech_value / total_value) * 100
        
        if tech_concentration > 50:
            concentration_alerts.append(
                f"Your portfolio is {tech_concentration:.0f}% in tech — consider diversification."
            )
        
        return concentration_alerts
    
    def generate_risk_alerts(self, holdings_data: List[Dict[str, Any]]) -> List[str]:
        """Generate plain-English risk alerts."""
        alerts = []
        
        for holding in holdings_data:
            ticker = holding['ticker']
            
            # High daily move alert
            if holding['is_highest_move'] and abs(holding['day_change_pct']) > 2:
                direction = 'dropped' if holding['day_change_pct'] < 0 else 'jumped'
                alerts.append(
                    f"{ticker} {direction} {abs(holding['day_change_pct']):.1f}% today — "
                    f"highest daily move in 1 month."
                )
            
            # Volatility spike
            if holding['week_volatility'] > holding['month_volatility'] * 1.5 and holding['month_volatility'] > 0:
                alerts.append(
                    f"{ticker} volatility spike detected — 1-week vol is {holding['week_volatility']:.1f}% "
                    f"vs 1-month avg of {holding['month_volatility']:.1f}%."
                )
            
            # Trend reversal
            if holding['trend'] == "Bearish" and holding['day_change_pct'] < -2:
                alerts.append(
                    f"{ticker} in bearish trend and down {abs(holding['day_change_pct']):.1f}% today — "
                    f"watch for further downside."
                )
        
        return alerts
    
    def scan(self, portfolio: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Run portfolio risk scan.
        
        Args:
            portfolio: List of holdings to analyze
        
        Returns:
            Complete risk analysis results
        """
        print("[Portfolio Agent] Scanning portfolio...")
        
        holdings_data = []
        for holding in portfolio:
            analysis = self.analyze_holding(holding)
            if analysis:
                holdings_data.append(analysis)
        
        self.holdings_data = holdings_data
        
        # Generate alerts
        risk_alerts = self.generate_risk_alerts(holdings_data)
        concentration_alerts = self.calculate_concentration_risk(holdings_data)
        
        total_value = sum(h['position_value'] for h in holdings_data)
        total_pnl = sum(h['unrealized_pnl'] for h in holdings_data)
        
        results = {
            'timestamp': datetime.now().isoformat(),
            'total_value': round(total_value, 2),
            'total_unrealized_pnl': round(total_pnl, 2),
            'holdings': holdings_data,
            'risk_alerts': risk_alerts,
            'concentration_alerts': concentration_alerts
        }
        
        print(f"✓ Scanned {len(holdings_data)} holdings")
        print(f"✓ Total Portfolio Value: ${results['total_value']:,.2f}")
        print(f"✓ Found {len(risk_alerts)} risk alerts")
        
        return results

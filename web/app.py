#!/usr/bin/env python3
"""
Web UI for Stock Portfolio Monitor
Provides a dashboard to visualize portfolio data, risks, and news.
"""

import os
import sys
from flask import Flask, render_template, jsonify
from datetime import datetime
import numpy as np

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools import DataLoader, PriceFetcher, NewsFetcher
from agents import PortfolioAgent, AnalysisAgent, SummaryAgent, OptimizationAgent

app = Flask(__name__)

def convert_numpy_types(obj):
    """Convert numpy types to native Python types for JSON serialization."""
    if isinstance(obj, dict):
        return {k: convert_numpy_types(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    elif isinstance(obj, (np.integer, np.floating)):
        return obj.item()
    elif isinstance(obj, np.bool_):
        return bool(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    return obj

def get_sector_mapping():
    """Map tickers to sectors."""
    return {
        # Tech Giants
        'AAPL': 'Technology',
        'MSFT': 'Technology',
        'GOOG': 'Technology',
        'GOOGL': 'Technology',
        'AMZN': 'Technology',
        'META': 'Technology',
        'NFLX': 'Technology',
        
        # Semiconductors / AI
        'NVDA': 'Semiconductors',
        'AMD': 'Semiconductors',
        'INTC': 'Semiconductors',
        'TSM': 'Semiconductors',
        'AVGO': 'Semiconductors',
        
        # Finance
        'JPM': 'Finance',
        'BAC': 'Finance',
        'WFC': 'Finance',
        'GS': 'Finance',
        'MS': 'Finance',
        'V': 'Finance',
        'MA': 'Finance',
        'PYPL': 'Finance',
        
        # Healthcare / Pharma
        'JNJ': 'Healthcare',
        'UNH': 'Healthcare',
        'PFE': 'Healthcare',
        'ABBV': 'Healthcare',
        'TMO': 'Healthcare',
        'NVO': 'Healthcare',
        
        # Consumer / Retail
        'WMT': 'Consumer',
        'HD': 'Consumer',
        'NKE': 'Consumer',
        'SBUX': 'Consumer',
        'MCD': 'Consumer',
        'COST': 'Consumer',
        
        # Industrial
        'BA': 'Industrial',
        'CAT': 'Industrial',
        'GE': 'Industrial',
        'MMM': 'Industrial',
        'HON': 'Industrial',
        'WM': 'Industrial',
        'CPRT': 'Industrial',
        'MSI': 'Industrial',
        
        # Energy
        'XOM': 'Energy',
        'CVX': 'Energy',
        'COP': 'Energy',
        
        # Automotive / EV
        'TSLA': 'Automotive',
        'F': 'Automotive',
        'GM': 'Automotive',
        'LCID': 'Automotive',
        'RIVN': 'Automotive',
        
        # Consumer Goods
        'PG': 'Consumer Goods',
        'KO': 'Consumer Goods',
        'PEP': 'Consumer Goods',
        'CELH': 'Consumer Goods',
        
        # ETFs / Funds
        'VOO': 'ETF/Index',
        'SPY': 'ETF/Index',
        'QQQ': 'ETF/Index',
        'VTI': 'ETF/Index',
        'SWPPX': 'ETF/Index',
        'FPADX': 'ETF/Index',
        'ARKG': 'ETF/Index',
    }

def classify_holdings_by_sector(holdings):
    """Classify holdings by sector and calculate allocation percentages."""
    sector_map = get_sector_mapping()
    sector_totals = {}
    total_value = sum(h['position_value'] for h in holdings)
    
    for holding in holdings:
        ticker = holding['ticker']
        value = holding['position_value']
        
        # Classify sector
        if ticker.startswith('*'):
            sector = 'Cash/Other'
        else:
            sector = sector_map.get(ticker, 'Other')
        
        if sector not in sector_totals:
            sector_totals[sector] = 0
        sector_totals[sector] += value
    
    # Convert to list with percentages
    sector_allocation = []
    for sector, value in sector_totals.items():
        sector_allocation.append({
            'sector': sector,
            'value': value,
            'percentage': (value / total_value * 100) if total_value > 0 else 0
        })
    
    # Sort by value descending
    sector_allocation.sort(key=lambda x: x['value'], reverse=True)
    
    return sector_allocation

# Global cache for data
cache = {
    'last_update': None,
    'data': None
}

def get_portfolio_data(force_refresh=False):
    """Get portfolio data, using cache if available."""
    # Use cache if less than 5 minutes old
    if not force_refresh and cache['last_update']:
        age = (datetime.now() - cache['last_update']).seconds
        if age < 300:  # 5 minutes
            return cache['data']
    
    # Load portfolio
    loader = DataLoader('portfolio.json')
    portfolio = loader.load_portfolio()
    
    # Initialize tools and agents
    price_fetcher = PriceFetcher()
    news_fetcher = NewsFetcher()
    
    tickers = [h['ticker'] for h in portfolio]
    
    portfolio_agent = PortfolioAgent(price_fetcher)
    analysis_agent = AnalysisAgent(news_fetcher, tickers)
    summary_agent = SummaryAgent()
    optimization_agent = OptimizationAgent()
    
    # Run analysis
    risk_results = portfolio_agent.scan(portfolio)
    news_results = analysis_agent.analyze(source='yfinance')
    summary_results = summary_agent.generate(risk_results, news_results)
    optimization_results = optimization_agent.analyze(risk_results['holdings'])
    
    # Calculate sector allocation
    sector_allocation = classify_holdings_by_sector(risk_results['holdings'])
    
    # Compile data
    data = {
        'risk_scan': risk_results,
        'news_analysis': news_results,
        'daily_summary': summary_results,
        'optimization': optimization_results,
        'sector_allocation': sector_allocation,
        'timestamp': datetime.now().isoformat()
    }
    
    # Update cache
    cache['last_update'] = datetime.now()
    cache['data'] = data
    
    return data


@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('dashboard.html')


@app.route('/api/portfolio')
def api_portfolio():
    """API endpoint for portfolio data."""
    try:
        data = get_portfolio_data()
        data = convert_numpy_types(data)
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/refresh')
def api_refresh():
    """Force refresh portfolio data."""
    try:
        data = get_portfolio_data(force_refresh=True)
        data = convert_numpy_types(data)
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/holdings')
def api_holdings():
    """Get just the holdings data."""
    try:
        data = get_portfolio_data()
        holdings = convert_numpy_types(data['risk_scan']['holdings'])
        return jsonify(holdings)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/news')
def api_news():
    """Get just the news data."""
    try:
        data = get_portfolio_data()
        news = convert_numpy_types(data['news_analysis'])
        return jsonify(news)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    import sys
    
    # Get port from command line or use default
    port = 8080
    if len(sys.argv) > 1 and sys.argv[1].startswith('--port='):
        port = int(sys.argv[1].split('=')[1])
    
    print("=" * 60)
    print("Stock Portfolio Monitor - Web Dashboard")
    print("=" * 60)
    print("\nStarting web server...")
    print(f"Dashboard will be available at: http://localhost:{port}")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=port)

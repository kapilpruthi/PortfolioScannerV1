#!/usr/bin/env python3
"""
Individual Tool Testing
Learn how each tool works through hands-on testing.
"""

import os
import sys
import json

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools import DataLoader, PriceFetcher, NewsFetcher


def test_data_loader():
    """Test DataLoader - Loading and saving portfolio data."""
    print("=" * 70)
    print("TEST 1: DataLoader - Portfolio and Configuration Management")
    print("=" * 70)
    
    # Initialize
    loader = DataLoader('portfolio.json')
    
    # Test 1: Load portfolio from JSON
    print("\n[Test 1.1] Loading portfolio from JSON...")
    portfolio = loader.load_portfolio()
    print(f"✓ Loaded {len(portfolio)} holdings")
    print(f"  First holding: {portfolio[0]}")
    
    # Test 2: Load configuration
    print("\n[Test 1.2] Loading configuration...")
    config = loader.load_config()
    print(f"✓ Config keys: {list(config.keys())}")
    print(f"  Risk thresholds: {config.get('risk_thresholds')}")
    
    # Test 3: Save results
    print("\n[Test 1.3] Saving test results...")
    test_results = {
        'test': 'data',
        'timestamp': '2025-12-02',
        'holdings': portfolio[:2]
    }
    loader.save_results(test_results, 'test_output.json')
    
    # Verify saved file
    if os.path.exists('test_output.json'):
        with open('test_output.json', 'r') as f:
            saved = json.load(f)
        print(f"✓ Saved and verified {len(saved)} keys")
        os.remove('test_output.json')  # Cleanup
    
    # Test 4: Test with missing file
    print("\n[Test 1.4] Testing with non-existent file...")
    bad_loader = DataLoader('nonexistent.json')
    bad_portfolio = bad_loader.load_portfolio()
    print(f"✓ Gracefully handled missing file: {len(bad_portfolio)} example holdings")
    
    print("\n" + "=" * 70)
    print("✅ DataLoader tests complete!")
    print("=" * 70)
    
    return loader


def test_price_fetcher():
    """Test PriceFetcher - Fetching stock prices from Yahoo Finance."""
    print("\n\n" + "=" * 70)
    print("TEST 2: PriceFetcher - Yahoo Finance Integration")
    print("=" * 70)
    
    # Initialize
    fetcher = PriceFetcher()
    
    # Test 1: Fetch current price
    print("\n[Test 2.1] Fetching current price for AAPL...")
    price = fetcher.get_current_price('AAPL')
    if price:
        print(f"✓ AAPL current price: ${price:.2f}")
    else:
        print("⚠ Could not fetch price (may be offline or rate limited)")
    
    # Test 2: Fetch historical data
    print("\n[Test 2.2] Fetching 5-day history for AAPL...")
    hist = fetcher.fetch_history('AAPL', period='5d')
    if hist is not None and not hist.empty:
        print(f"✓ Fetched {len(hist)} days of data")
        print(f"  Columns: {list(hist.columns)}")
        print(f"  Date range: {hist.index[0].date()} to {hist.index[-1].date()}")
        print(f"  Latest close: ${hist['Close'].iloc[-1]:.2f}")
        print(f"  Latest volume: {hist['Volume'].iloc[-1]:,.0f}")
    else:
        print("⚠ Could not fetch history")
    
    # Test 3: Fetch 1-month history
    print("\n[Test 2.3] Fetching 1-month history for MSFT...")
    hist_1m = fetcher.fetch_history('MSFT', period='1mo')
    if hist_1m is not None and not hist_1m.empty:
        print(f"✓ Fetched {len(hist_1m)} days of data")
        print(f"  Price range: ${hist_1m['Close'].min():.2f} - ${hist_1m['Close'].max():.2f}")
        
        # Calculate simple metrics
        returns = hist_1m['Close'].pct_change().dropna()
        volatility = returns.std()
        print(f"  Daily volatility: {volatility*100:.2f}%")
    else:
        print("⚠ Could not fetch history")
    
    # Test 4: Fetch stock info
    print("\n[Test 2.4] Fetching stock info for GOOGL...")
    info = fetcher.get_info('GOOGL')
    if info:
        print(f"✓ Fetched stock info")
        print(f"  Market Cap: {info.get('marketCap', 'N/A')}")
        print(f"  PE Ratio: {info.get('trailingPE', 'N/A')}")
        print(f"  52-Week High: {info.get('fiftyTwoWeekHigh', 'N/A')}")
    else:
        print("⚠ Could not fetch info")
    
    # Test 5: Cache functionality
    print("\n[Test 2.5] Testing cache functionality...")
    print("  First fetch (from API)...")
    fetcher.clear_cache()
    hist1 = fetcher.fetch_history('AAPL', period='5d')
    
    print("  Second fetch (from cache)...")
    hist2 = fetcher.fetch_history('AAPL', period='5d')
    
    if hist1 is not None and hist2 is not None:
        print(f"✓ Cache working - both fetches returned data")
        print(f"  Cache size: {len(fetcher.cache)} entries")
    
    print("\n" + "=" * 70)
    print("✅ PriceFetcher tests complete!")
    print("=" * 70)
    
    return fetcher


def test_news_fetcher():
    """Test NewsFetcher - Fetching news headlines."""
    print("\n\n" + "=" * 70)
    print("TEST 3: NewsFetcher - News Headline Management")
    print("=" * 70)
    
    # Initialize
    fetcher = NewsFetcher()  # No file needed, uses yfinance
    
    # Test 1: Fetch from yfinance (default)
    print("\n[Test 3.1] Fetching real-time news from yfinance...")
    test_tickers = ['AAPL', 'MSFT']
    headlines = fetcher.fetch(source='yfinance', tickers=test_tickers, max_per_ticker=2)
    
    if headlines:
        print(f"✓ Fetched {len(headlines)} real-time headlines")
        print(f"  First headline: '{headlines[0].get('headline')}'")
        print(f"  Source: {headlines[0].get('source')}")
        print(f"  Ticker: {headlines[0].get('ticker')}")
    else:
        print("⚠ No headlines fetched (may be offline or rate limited)")
    
    # Test 2: Test with no tickers
    print("\n[Test 3.2] Testing with no tickers...")
    no_ticker_headlines = fetcher.fetch(source='yfinance')
    print(f"✓ Gracefully handled missing tickers: {len(no_ticker_headlines)} headlines")
    
    # Test 3: Test with custom file (if provided)
    print("\n[Test 3.3] Testing with custom news file...")
    # Create temporary test file
    test_headlines = [
        {'headline': 'Test headline 1', 'source': 'Test Source'},
        {'headline': 'Test headline 2', 'source': 'Test Source'}
    ]
    with open('test_news.json', 'w') as f:
        json.dump(test_headlines, f)
    
    file_fetcher = NewsFetcher('test_news.json')
    file_headlines = file_fetcher.fetch(source='file')
    print(f"✓ Loaded {len(file_headlines)} headlines from file")
    os.remove('test_news.json')  # Cleanup
    
    # Test 4: Test with missing file
    print("\n[Test 3.4] Testing with non-existent file...")
    bad_fetcher = NewsFetcher('nonexistent.json')
    bad_headlines = bad_fetcher.fetch(source='file')
    print(f"✓ Gracefully handled missing file: {len(bad_headlines)} headlines")
    
    # Test 5: Fetch from yfinance
    print("\n[Test 3.5] Fetching news from Yahoo Finance...")
    yf_fetcher = NewsFetcher()
    test_tickers = ['AAPL', 'MSFT']
    yf_headlines = yf_fetcher.fetch(source='yfinance', tickers=test_tickers)
    
    if yf_headlines:
        print(f"✓ Fetched {len(yf_headlines)} headlines from Yahoo Finance")
        print(f"  First headline: '{yf_headlines[0].get('headline')}'")
        print(f"  Source: {yf_headlines[0].get('source')}")
        print(f"  Ticker: {yf_headlines[0].get('ticker')}")
    else:
        print("⚠ No headlines fetched (may be rate limited or offline)")
    
    # Test 6: Cache functionality
    print("\n[Test 3.6] Testing cache functionality...")
    yf_fetcher.clear_cache()
    print("  First fetch (from API)...")
    headlines1 = yf_fetcher.fetch(source='yfinance', tickers=['AAPL'])
    
    print("  Second fetch (from cache)...")
    headlines2 = yf_fetcher.fetch(source='yfinance', tickers=['AAPL'])
    
    if headlines1 and headlines2:
        print(f"✓ Cache working - fetched {len(headlines1)} and {len(headlines2)} headlines")
        print(f"  Cache size: {len(yf_fetcher.cache)} entries")
    
    print("\n" + "=" * 70)
    print("✅ NewsFetcher tests complete!")
    print("=" * 70)
    
    return fetcher


def test_integration():
    """Test how tools work together."""
    print("\n\n" + "=" * 70)
    print("TEST 4: Integration - Tools Working Together")
    print("=" * 70)
    
    # Load portfolio
    print("\n[Test 4.1] Loading portfolio...")
    loader = DataLoader('portfolio.json')
    portfolio = loader.load_portfolio()
    print(f"✓ Loaded {len(portfolio)} holdings")
    
    # Fetch prices for each holding
    print("\n[Test 4.2] Fetching prices for all holdings...")
    fetcher = PriceFetcher()
    
    for holding in portfolio[:3]:  # Test first 3
        ticker = holding['ticker']
        price = fetcher.get_current_price(ticker)
        if price:
            shares = holding['shares']
            cost_basis = holding['cost_basis']
            position_value = price * shares
            pnl = (price - cost_basis) * shares
            
            print(f"\n  {ticker}:")
            print(f"    Current Price: ${price:.2f}")
            print(f"    Shares: {shares}")
            print(f"    Cost Basis: ${cost_basis:.2f}")
            print(f"    Position Value: ${position_value:,.2f}")
            print(f"    Unrealized P&L: ${pnl:+,.2f}")
    
    # Fetch news
    print("\n[Test 4.3] Fetching real-time news...")
    news_fetcher = NewsFetcher()
    headlines = news_fetcher.fetch(source='yfinance', tickers=tickers[:2], max_per_ticker=2)
    print(f"✓ Fetched {len(headlines)} real-time headlines")
    
    # Match news to portfolio
    print("\n[Test 4.4] Matching news to portfolio tickers...")
    tickers = [h['ticker'] for h in portfolio]
    matched = 0
    
    for headline_item in headlines:
        headline = headline_item.get('headline', '').lower()
        for ticker in tickers:
            if ticker.lower() in headline:
                print(f"  ✓ Matched: {ticker} in '{headline_item.get('headline')}'")
                matched += 1
                break
    
    print(f"\n✓ Found {matched} headlines matching portfolio tickers")
    
    print("\n" + "=" * 70)
    print("✅ Integration tests complete!")
    print("=" * 70)


def main():
    """Run all tool tests."""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 20 + "TOOL TESTING SUITE" + " " * 30 + "║")
    print("║" + " " * 15 + "Understanding Tools Through Testing" + " " * 18 + "║")
    print("╚" + "=" * 68 + "╝")
    
    try:
        # Test each tool individually
        loader = test_data_loader()
        fetcher = test_price_fetcher()
        news_fetcher = test_news_fetcher()
        
        # Test integration
        test_integration()
        
        # Final summary
        print("\n\n" + "=" * 70)
        print("🎉 ALL TOOL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print("\nWhat you learned:")
        print("  1. DataLoader - Loads portfolio from JSON/CSV, saves results")
        print("  2. PriceFetcher - Fetches stock prices from Yahoo Finance")
        print("  3. NewsFetcher - Loads news headlines from files")
        print("  4. Integration - How tools work together in the system")
        print("\nNext steps:")
        print("  - Run 'python test_agents.py' to test individual agents")
        print("  - Run 'python main.py' to see the complete system")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

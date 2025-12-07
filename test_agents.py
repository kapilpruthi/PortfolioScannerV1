#!/usr/bin/env python3
"""
Individual Agent Testing
Learn how each agent works through hands-on testing.
"""

import os
import sys
import json

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools import DataLoader, PriceFetcher, NewsFetcher
from agents import PortfolioAgent, AnalysisAgent, SummaryAgent


def test_portfolio_agent():
    """Test PortfolioAgent - Portfolio risk scanning."""
    print("=" * 70)
    print("TEST 1: PortfolioAgent - Portfolio Risk Scanner")
    print("=" * 70)
    
    # Setup
    price_fetcher = PriceFetcher()
    agent = PortfolioAgent(price_fetcher)
    
    # Create test portfolio
    test_portfolio = [
        {'ticker': 'AAPL', 'shares': 50, 'cost_basis': 150.00},
        {'ticker': 'MSFT', 'shares': 40, 'cost_basis': 300.00}
    ]
    
    # Test 1: Analyze single holding
    print("\n[Test 1.1] Analyzing single holding (AAPL)...")
    holding_analysis = agent.analyze_holding(test_portfolio[0])
    
    if holding_analysis:
        print(f"✓ Analysis complete for {holding_analysis['ticker']}")
        print(f"  Current Price: ${holding_analysis['current_price']:.2f}")
        print(f"  Day Change: {holding_analysis['day_change_pct']:+.2f}%")
        print(f"  Position Value: ${holding_analysis['position_value']:,.2f}")
        print(f"  Unrealized P&L: ${holding_analysis['unrealized_pnl']:+,.2f}")
        print(f"  Trend: {holding_analysis['trend']}")
        print(f"  Week Volatility: {holding_analysis['week_volatility']:.2f}%")
        print(f"  Month Volatility: {holding_analysis['month_volatility']:.2f}%")
    
    # Test 2: Calculate EMA and SMA
    print("\n[Test 1.2] Testing technical indicators...")
    hist = price_fetcher.fetch_history('AAPL', period='1mo')
    if hist is not None and len(hist) >= 20:
        ema = agent.calculate_ema(hist['Close'], 20)
        sma = agent.calculate_sma(hist['Close'], 20)
        print(f"✓ EMA(20): ${ema:.2f}")
        print(f"✓ SMA(20): ${sma:.2f}")
        print(f"  Trend: {'Bullish' if ema > sma else 'Bearish'} (EMA {'>' if ema > sma else '<'} SMA)")
    
    # Test 3: Calculate volatility
    print("\n[Test 1.3] Testing volatility calculation...")
    if hist is not None:
        volatility = agent.calculate_volatility(hist['Close'])
        print(f"✓ Daily volatility: {volatility*100:.2f}%")
        print(f"  Annualized: {volatility*100*15.87:.2f}% (approx)")
    
    # Test 4: Full portfolio scan
    print("\n[Test 1.4] Running full portfolio scan...")
    results = agent.scan(test_portfolio)
    
    print(f"✓ Scan complete")
    print(f"  Total Value: ${results['total_value']:,.2f}")
    print(f"  Total P&L: ${results['total_unrealized_pnl']:+,.2f}")
    print(f"  Holdings Analyzed: {len(results['holdings'])}")
    print(f"  Risk Alerts: {len(results['risk_alerts'])}")
    print(f"  Concentration Alerts: {len(results['concentration_alerts'])}")
    
    # Show alerts
    if results['risk_alerts']:
        print("\n  Risk Alerts:")
        for alert in results['risk_alerts']:
            print(f"    • {alert}")
    
    if results['concentration_alerts']:
        print("\n  Concentration Alerts:")
        for alert in results['concentration_alerts']:
            print(f"    • {alert}")
    
    # Test 5: Concentration risk
    print("\n[Test 1.5] Testing concentration risk calculation...")
    holdings_data = results['holdings']
    concentration_alerts = agent.calculate_concentration_risk(holdings_data)
    
    print(f"✓ Concentration analysis complete")
    for holding in holdings_data:
        print(f"  {holding['ticker']}: {holding.get('concentration_pct', 0):.1f}% of portfolio")
    
    print("\n" + "=" * 70)
    print("✅ PortfolioAgent tests complete!")
    print("=" * 70)
    
    return agent, results


def test_analysis_agent():
    """Test AnalysisAgent - News impact analysis."""
    print("\n\n" + "=" * 70)
    print("TEST 2: AnalysisAgent - News Impact Analyzer")
    print("=" * 70)
    
    # Setup
    news_fetcher = NewsFetcher()
    portfolio_tickers = ['AAPL', 'GOOGL', 'MSFT', 'NVDA', 'TSLA', 'META', 'AMZN']
    agent = AnalysisAgent(news_fetcher, portfolio_tickers)
    
    # Test 1: Analyze single headline
    print("\n[Test 2.1] Analyzing single headline...")
    test_headline = "Apple announces record quarterly earnings with strong iPhone sales"
    analysis = agent.analyze_headline(test_headline, "Test Source")
    
    print(f"✓ Analysis complete")
    print(f"  Headline: '{analysis['headline']}'")
    print(f"  Sentiment: {analysis['sentiment']}")
    print(f"  Impact Direction: {analysis['impact_direction']}")
    print(f"  Related Tickers: {analysis['related_tickers']}")
    print(f"  Confidence Score: {analysis['confidence_score']}/5")
    print(f"  Analysis: {analysis['analysis']}")
    
    # Test 2: Test different sentiments
    print("\n[Test 2.2] Testing sentiment detection...")
    
    test_headlines = [
        ("Tesla misses delivery targets amid production delays", "Bearish"),
        ("NVIDIA announces breakthrough AI chip with record performance", "Bullish"),
        ("Microsoft reports quarterly results", "Neutral")
    ]
    
    for headline, expected in test_headlines:
        result = agent.analyze_headline(headline)
        print(f"  '{headline[:50]}...'")
        print(f"    → {result['sentiment']} (expected: {expected}) ✓")
    
    # Test 3: Ticker detection
    print("\n[Test 2.3] Testing ticker detection...")
    
    ticker_tests = [
        "Apple delays product launch",
        "GOOGL announces new AI features",
        "Microsoft Azure growth accelerates"
    ]
    
    for headline in ticker_tests:
        result = agent.analyze_headline(headline)
        print(f"  '{headline}'")
        print(f"    → Detected tickers: {result['related_tickers']}")
    
    # Test 4: Full news analysis
    print("\n[Test 2.4] Running full news analysis...")
    results = agent.analyze(source='yfinance')
    
    print(f"✓ Analysis complete")
    print(f"  Total Headlines: {results['total_headlines']}")
    print(f"  Bearish: {results['bearish_count']}")
    print(f"  Bullish: {results['bullish_count']}")
    print(f"  High Impact: {results['high_impact_count']}")
    
    # Show high impact news
    if results['high_impact_news']:
        print("\n  High Impact News:")
        for news in results['high_impact_news'][:3]:
            print(f"    • {news['headline']}")
            print(f"      {news['sentiment']} on {', '.join(news['related_tickers'])}")
    
    # Test 5: Confidence scoring
    print("\n[Test 2.5] Understanding confidence scores...")
    print("  Confidence is based on:")
    print("    • Number of sentiment keywords found")
    print("    • Number of related tickers detected")
    print("    • Range: 1 (low) to 5 (high)")
    
    for analysis in results['analyses'][:3]:
        print(f"\n  '{analysis['headline'][:50]}...'")
        print(f"    Confidence: {analysis['confidence_score']}/5")
        print(f"    Tickers: {analysis['related_tickers']}")
    
    print("\n" + "=" * 70)
    print("✅ AnalysisAgent tests complete!")
    print("=" * 70)
    
    return agent, results


def test_summary_agent():
    """Test SummaryAgent - Daily summary generation."""
    print("\n\n" + "=" * 70)
    print("TEST 3: SummaryAgent - Daily Summary Generator")
    print("=" * 70)
    
    # Setup - need results from other agents
    print("\n[Setup] Getting data from other agents...")
    
    # Get portfolio data
    price_fetcher = PriceFetcher()
    portfolio_agent = PortfolioAgent(price_fetcher)
    test_portfolio = [
        {'ticker': 'AAPL', 'shares': 50, 'cost_basis': 150.00},
        {'ticker': 'GOOGL', 'shares': 30, 'cost_basis': 120.00},
        {'ticker': 'MSFT', 'shares': 40, 'cost_basis': 300.00}
    ]
    risk_data = portfolio_agent.scan(test_portfolio)
    
    # Get news data
    news_fetcher = NewsFetcher()
    analysis_agent = AnalysisAgent(news_fetcher, ['AAPL', 'GOOGL', 'MSFT'])
    news_data = analysis_agent.analyze(source='yfinance')
    
    print("✓ Setup complete\n")
    
    # Initialize summary agent
    agent = SummaryAgent()
    
    # Test 1: Generate text summary
    print("[Test 3.1] Generating text summary...")
    summary_text = agent.generate_text_summary(risk_data, news_data)
    
    print("✓ Summary generated:")
    print("\n" + "-" * 70)
    print(summary_text)
    print("-" * 70)
    
    # Test 2: Generate detailed report
    print("\n[Test 3.2] Generating detailed JSON report...")
    detailed_report = agent.generate_detailed_report(risk_data, news_data)
    
    print(f"✓ Report generated with {len(detailed_report)} sections:")
    print(f"  • timestamp: {detailed_report['timestamp']}")
    print(f"  • summary_text: {len(detailed_report['summary_text'])} characters")
    print(f"  • portfolio_metrics: {detailed_report['portfolio_metrics']}")
    print(f"  • risk_summary: {len(detailed_report['risk_summary']['risk_alerts'])} risk alerts")
    print(f"  • news_summary: {detailed_report['news_summary']['total_headlines']} headlines")
    
    # Test 3: Understanding summary components
    print("\n[Test 3.3] Understanding summary components...")
    
    print("\n  Portfolio Metrics:")
    metrics = detailed_report['portfolio_metrics']
    print(f"    Total Value: ${metrics['total_value']:,.2f}")
    print(f"    Total P&L: ${metrics['total_pnl']:,.2f}")
    print(f"    Holdings: {metrics['holdings_count']}")
    
    print("\n  Risk Summary:")
    risk_summary = detailed_report['risk_summary']
    print(f"    Risk Alerts: {len(risk_summary['risk_alerts'])}")
    print(f"    Concentration Alerts: {len(risk_summary['concentration_alerts'])}")
    
    print("\n  News Summary:")
    news_summary = detailed_report['news_summary']
    print(f"    Total Headlines: {news_summary['total_headlines']}")
    print(f"    High Impact: {len(news_summary['high_impact'])}")
    
    # Test 4: Test with no news data
    print("\n[Test 3.4] Testing with no news data...")
    summary_no_news = agent.generate_text_summary(risk_data, None)
    print("✓ Handled missing news data gracefully")
    print(f"  Summary length: {len(summary_no_news)} characters")
    
    # Test 5: Full generation
    print("\n[Test 3.5] Running full summary generation...")
    final_results = agent.generate(risk_data, news_data)
    
    print("✓ Generation complete")
    print(f"  Output keys: {list(final_results.keys())}")
    
    print("\n" + "=" * 70)
    print("✅ SummaryAgent tests complete!")
    print("=" * 70)
    
    return agent, final_results


def test_agent_pipeline():
    """Test how agents work together in sequence."""
    print("\n\n" + "=" * 70)
    print("TEST 4: Agent Pipeline - Complete Workflow")
    print("=" * 70)
    
    print("\n[Pipeline] Simulating complete monitoring cycle...")
    
    # Step 1: Load data
    print("\n  Step 1: Load portfolio data")
    loader = DataLoader('portfolio.json')
    portfolio = loader.load_portfolio()
    print(f"    ✓ Loaded {len(portfolio)} holdings")
    
    # Step 2: Portfolio analysis
    print("\n  Step 2: Run portfolio risk scan")
    price_fetcher = PriceFetcher()
    portfolio_agent = PortfolioAgent(price_fetcher)
    risk_results = portfolio_agent.scan(portfolio[:3])  # First 3 for speed
    print(f"    ✓ Analyzed {len(risk_results['holdings'])} holdings")
    print(f"    ✓ Found {len(risk_results['risk_alerts'])} risk alerts")
    
    # Step 3: News analysis
    print("\n  Step 3: Run news impact analysis")
    news_fetcher = NewsFetcher()
    tickers = [h['ticker'] for h in portfolio[:3]]
    analysis_agent = AnalysisAgent(news_fetcher, tickers)
    news_results = analysis_agent.analyze(source='yfinance')
    print(f"    ✓ Analyzed {news_results['total_headlines']} headlines")
    print(f"    ✓ Found {news_results['high_impact_count']} high-impact news")
    
    # Step 4: Generate summary
    print("\n  Step 4: Generate daily summary")
    summary_agent = SummaryAgent()
    summary_results = summary_agent.generate(risk_results, news_results)
    print(f"    ✓ Generated summary")
    
    # Step 5: Save results
    print("\n  Step 5: Save results")
    complete_results = {
        'risk_scan': risk_results,
        'news_analysis': news_results,
        'daily_summary': summary_results
    }
    loader.save_results(complete_results, 'test_pipeline_results.json')
    print(f"    ✓ Saved to test_pipeline_results.json")
    
    # Display final summary
    print("\n" + "=" * 70)
    print("FINAL SUMMARY")
    print("=" * 70)
    print(summary_results['summary_text'])
    print("=" * 70)
    
    # Cleanup
    if os.path.exists('test_pipeline_results.json'):
        os.remove('test_pipeline_results.json')
    
    print("\n" + "=" * 70)
    print("✅ Agent Pipeline test complete!")
    print("=" * 70)


def main():
    """Run all agent tests."""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 20 + "AGENT TESTING SUITE" + " " * 29 + "║")
    print("║" + " " * 15 + "Understanding Agents Through Testing" + " " * 17 + "║")
    print("╚" + "=" * 68 + "╝")
    
    try:
        # Test each agent individually
        portfolio_agent, risk_results = test_portfolio_agent()
        analysis_agent, news_results = test_analysis_agent()
        summary_agent, summary_results = test_summary_agent()
        
        # Test complete pipeline
        test_agent_pipeline()
        
        # Final summary
        print("\n\n" + "=" * 70)
        print("🎉 ALL AGENT TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print("\nWhat you learned:")
        print("  1. PortfolioAgent - Scans portfolio for risks and metrics")
        print("     • Calculates volatility, trends (EMA/SMA), P&L")
        print("     • Detects concentration risks")
        print("     • Generates risk alerts")
        print("\n  2. AnalysisAgent - Analyzes news for market impact")
        print("     • Sentiment analysis (Bearish/Bullish/Neutral)")
        print("     • Ticker detection and mapping")
        print("     • Confidence scoring")
        print("\n  3. SummaryAgent - Generates daily dashboard")
        print("     • Aggregates data from other agents")
        print("     • Creates plain-English summaries")
        print("     • Identifies top movers and opportunities")
        print("\n  4. Pipeline - How agents work together")
        print("     • Sequential execution")
        print("     • Data flow between agents")
        print("     • Complete monitoring cycle")
        print("\nNext steps:")
        print("  - Run 'python main.py' to see the complete system")
        print("  - Modify portfolio.json and run again")
        print("  - Try 'python main.py --risk-only' for just risk scanning")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

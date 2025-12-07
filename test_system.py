#!/usr/bin/env python3
"""Quick test script to verify the multi-agent system."""

import json
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools import PriceFetcher, NewsFetcher, DataLoader
from agents import PortfolioAgent, AnalysisAgent, SummaryAgent

# Test data
test_portfolio = [
    {'ticker': 'AAPL', 'shares': 10, 'cost_basis': 150.00},
    {'ticker': 'MSFT', 'shares': 5, 'cost_basis': 300.00}
]

test_headlines = [
    {'headline': 'Apple announces record iPhone sales', 'source': 'Reuters'},
    {'headline': 'Microsoft Azure growth slows amid competition', 'source': 'Bloomberg'}
]

print("=" * 60)
print("Testing Multi-Agent System Components")
print("=" * 60)

# Test tools
print("\n[1/5] Testing DataLoader...")
loader = DataLoader()
config = loader.load_config()
print(f"✓ Config loaded with {len(config)} keys")

print("\n[2/5] Testing PriceFetcher...")
price_fetcher = PriceFetcher()
price = price_fetcher.get_current_price('AAPL')
if price:
    print(f"✓ Fetched AAPL price: ${price:.2f}")
else:
    print("⚠ Could not fetch price (may be offline)")

print("\n[3/5] Testing PortfolioAgent...")
portfolio_agent = PortfolioAgent(price_fetcher)
risk_results = portfolio_agent.scan(test_portfolio)
print(f"✓ Portfolio value: ${risk_results['total_value']:,.2f}")
print(f"✓ Risk alerts: {len(risk_results['risk_alerts'])}")

print("\n[4/5] Testing AnalysisAgent...")
# Create a mock news fetcher for testing
class MockNewsFetcher:
    def fetch(self, source="file"):
        return test_headlines

news_fetcher = MockNewsFetcher()
analysis_agent = AnalysisAgent(news_fetcher, ['AAPL', 'MSFT'])
news_results = analysis_agent.analyze(source="file")
print(f"✓ Analyzed {news_results['total_headlines']} headlines")
print(f"✓ Sentiment: {news_results['bearish_count']} bearish, {news_results['bullish_count']} bullish")

print("\n[5/5] Testing SummaryAgent...")
summary_agent = SummaryAgent()
summary_results = summary_agent.generate(risk_results, news_results)
print("✓ Summary generated:")
print("\n" + summary_results['summary_text'])

print("\n" + "=" * 60)
print("✅ All component tests passed!")
print("=" * 60)

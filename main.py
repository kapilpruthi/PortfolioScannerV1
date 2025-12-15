#!/usr/bin/env python3
"""
Main Orchestrator for Stock Portfolio Monitor
Coordinates the three-agent system with tools.
"""

import os
import sys
from datetime import datetime

# Import tools
from tools import PriceFetcher, NewsFetcher, DataLoader

# Import agents
from agents import PortfolioAgent, AnalysisAgent, SummaryAgent, OptimizationAgent


class Orchestrator:
    """Main orchestrator that coordinates all agents and tools."""
    
    def __init__(self, portfolio_file: str = None):
        """
        Initialize orchestrator with configuration.
        
        Args:
            portfolio_file: Path to portfolio file
        """
        # Get file path from env or use default
        self.portfolio_file = portfolio_file or os.getenv('PORTFOLIO_FILE', 'portfolio.json')
        
        # Initialize tools
        print("Initializing tools...")
        self.data_loader = DataLoader(self.portfolio_file)
        self.price_fetcher = PriceFetcher()
        self.news_fetcher = NewsFetcher()  # Uses yfinance by default
        
        # Load portfolio
        self.portfolio = self.data_loader.load_portfolio()
        if not self.portfolio:
            print("Error: No portfolio data loaded")
            sys.exit(1)
        
        # Extract tickers for news analysis
        self.tickers = [h['ticker'] for h in self.portfolio]
        
        # Initialize agents
        print("Initializing agents...")
        self.portfolio_agent = PortfolioAgent(self.price_fetcher)
        self.analysis_agent = AnalysisAgent(self.news_fetcher, self.tickers)
        self.summary_agent = SummaryAgent()
        self.optimization_agent = OptimizationAgent()
        
        print(f"✓ Loaded {len(self.portfolio)} holdings")
        print(f"✓ Monitoring tickers: {', '.join(self.tickers)}\n")
    
    def run(self) -> dict:
        """
        Execute the complete monitoring cycle.
        
        Returns:
            Complete results from all agents
        """
        print("=" * 70)
        print("Stock Portfolio Monitor - Multi-Agent System")
        print("=" * 70)
        print(f"Execution Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Agent 1: Portfolio Risk Scanner
        print("\n[1/3] Running Portfolio Risk Scanner...")
        risk_results = self.portfolio_agent.scan(self.portfolio)
        
        # Agent 2: News Impact Analyzer
        print("\n[2/3] Running News Impact Analyzer...")
        news_source = os.getenv('NEWS_SOURCE', 'yfinance')  # Default to yfinance
        news_results = self.analysis_agent.analyze(source=news_source)
        
        # Agent 3: Daily Summary Generator
        print("\n[3/4] Generating Daily Summary...")
        summary_results = self.summary_agent.generate(risk_results, news_results)
        
        # Agent 4: Portfolio Optimization
        print("\n[4/4] Running Portfolio Optimization...")
        optimization_results = self.optimization_agent.analyze(risk_results['holdings'])
        
        # Display summary
        print("\n" + "=" * 70)
        print(summary_results['summary_text'])
        print("=" * 70)
        
        # Compile complete results
        results = {
            'risk_scan': risk_results,
            'news_analysis': news_results,
            'daily_summary': summary_results,
            'optimization': optimization_results
        }
        
        # Save results
        self.data_loader.save_results(results)
        
        return results
    
    def run_risk_scan_only(self) -> dict:
        """Run only the portfolio risk scanner."""
        print("Running Portfolio Risk Scanner only...")
        return self.portfolio_agent.scan(self.portfolio)
    
    def run_news_analysis_only(self) -> dict:
        """Run only the news impact analyzer."""
        print("Running News Impact Analyzer only...")
        news_source = os.getenv('NEWS_SOURCE', 'yfinance')
        return self.analysis_agent.analyze(source=news_source)


def main():
    """Main entry point."""
    # Check for command line arguments
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "--risk-only":
            orchestrator = Orchestrator()
            orchestrator.run_risk_scan_only()
            return
        elif command == "--news-only":
            orchestrator = Orchestrator()
            orchestrator.run_news_analysis_only()
            return
        elif command == "--help":
            print("""
Stock Portfolio Monitor - Usage

Commands:
  python main.py              Run complete monitoring cycle (all 3 agents)
  python main.py --risk-only  Run only portfolio risk scanner
  python main.py --news-only  Run only news impact analyzer
  python main.py --help       Show this help message

Environment Variables:
  PORTFOLIO_FILE    Path to portfolio file (default: portfolio.json)
  NEWS_SOURCE       News source: 'yfinance' (default), 'file', 'api', 'rss'

Examples:
  python main.py                      # Uses real-time news from yfinance
  PORTFOLIO_FILE=my_portfolio.json python main.py
  NEWS_SOURCE=file python main.py     # Use custom news file
  python main.py --risk-only
            """)
            return
    
    # Run complete monitoring cycle
    orchestrator = Orchestrator()
    orchestrator.run()


if __name__ == "__main__":
    main()

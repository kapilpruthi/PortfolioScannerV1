#!/usr/bin/env python3
"""
Main Orchestrator for Stock Portfolio Monitor
Coordinates the multi-agent system with security supervision.
"""

import os
import sys
from datetime import datetime

# Import tools
from tools import PriceFetcher, NewsFetcher, DataLoader

# Import agents
from agents import PortfolioAgent, AnalysisAgent, SummaryAgent, OptimizationAgent, SecuritySupervisor


class Orchestrator:
    """Main orchestrator that coordinates all agents and tools with security supervision."""
    
    def __init__(self, portfolio_file: str = None, enable_security: bool = True):
        """
        Initialize orchestrator with configuration.
        
        Args:
            portfolio_file: Path to portfolio file
            enable_security: Enable security supervisor monitoring
        """
        # Get file path from env or use default
        self.portfolio_file = portfolio_file or os.getenv('PORTFOLIO_FILE', 'portfolio.json')
        
        # Initialize security supervisor
        self.enable_security = enable_security
        if self.enable_security:
            print("Initializing security supervisor...")
            self.security_supervisor = SecuritySupervisor()
            print("✓ Security monitoring enabled\n")
        else:
            self.security_supervisor = None
        
        # Initialize tools
        print("Initializing tools...")
        self.data_loader = DataLoader(self.portfolio_file)
        self.price_fetcher = PriceFetcher()
        self.news_fetcher = NewsFetcher()  # Uses yfinance by default
        
        # Validate file access with security supervisor
        if self.security_supervisor:
            self.security_supervisor.validate_file_access(
                "Orchestrator", self.portfolio_file, "READ"
            )
        
        # Load portfolio
        self.portfolio = self.data_loader.load_portfolio()
        if not self.portfolio:
            print("Error: No portfolio data loaded")
            sys.exit(1)
        
        # Extract tickers for news analysis
        self.tickers = [h['ticker'] for h in self.portfolio]
        
        # Initialize agents with security supervisor
        print("Initializing agents...")
        self.portfolio_agent = PortfolioAgent(self.price_fetcher, self.security_supervisor)
        self.analysis_agent = AnalysisAgent(self.news_fetcher, self.tickers, self.security_supervisor)
        self.summary_agent = SummaryAgent()
        self.optimization_agent = OptimizationAgent()
        
        print(f"✓ Loaded {len(self.portfolio)} holdings")
        print(f"✓ Monitoring tickers: {', '.join(self.tickers)}\n")
    
    def run(self) -> dict:
        """
        Execute the complete monitoring cycle with security supervision.
        
        Returns:
            Complete results from all agents
        """
        print("=" * 70)
        print("Stock Portfolio Monitor - Multi-Agent System with Security")
        print("=" * 70)
        print(f"Execution Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Agent 1: Portfolio Risk Scanner
        print("\n[1/4] Running Portfolio Risk Scanner...")
        risk_results = self.portfolio_agent.scan(self.portfolio)
        
        # Agent 2: News Impact Analyzer
        print("\n[2/4] Running News Impact Analyzer...")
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
        
        # Save results with security validation
        if self.security_supervisor:
            # Validate data export
            if self.security_supervisor.validate_data_export(
                "Orchestrator", results, "monitoring_results.json"
            ):
                self.data_loader.save_results(results)
            else:
                print("⚠ Security supervisor blocked results export")
        else:
            self.data_loader.save_results(results)
        
        # Generate security report if enabled
        if self.security_supervisor:
            print("\n" + "=" * 70)
            print("Security Report")
            print("=" * 70)
            security_report = self.security_supervisor.get_security_report()
            print(f"Session ID: {security_report['session_id']}")
            print(f"Security Status: {security_report['security_status']}")
            print(f"Total Events: {security_report['total_events']}")
            print(f"Events by Severity: {security_report['events_by_severity']}")
            print(f"API Calls Tracked: {security_report['api_calls_tracked']}")
            print(f"File Accesses: {security_report['file_accesses']}")
            print("\nRecommendations:")
            for rec in security_report['recommendations']:
                print(f"  • {rec}")
            print("=" * 70)
        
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
    
    def run_security_test(self) -> dict:
        """Run security supervisor tests."""
        if not self.security_supervisor:
            print("Security supervisor not enabled")
            return {}
        
        print("Running Security Supervisor Tests...")
        print("=" * 50)
        
        # Test API rate limiting
        print("Testing API rate limiting...")
        for i in range(5):
            result = self.security_supervisor.validate_api_call(
                "TestAgent", "test_endpoint", {"test": f"call_{i}"}
            )
            print(f"  API call {i+1}: {'✓ Allowed' if result else '✗ Blocked'}")
        
        # Test file access validation
        print("\nTesting file access validation...")
        test_files = [
            ("portfolio.json", "READ"),
            ("secret.txt", "READ"),
            ("malicious.exe", "WRITE")
        ]
        
        for file_path, operation in test_files:
            result = self.security_supervisor.validate_file_access(
                "TestAgent", file_path, operation
            )
            print(f"  {operation} {file_path}: {'✓ Allowed' if result else '✗ Blocked'}")
        
        # Test data export validation
        print("\nTesting data export validation...")
        test_data = {"test": "data", "ssn": "123-45-6789"}
        result = self.security_supervisor.validate_data_export(
            "TestAgent", test_data, "output.json"
        )
        print(f"  Export with PII: {'✓ Allowed' if result else '✗ Blocked'}")
        
        # Generate security report
        return self.security_supervisor.get_security_report()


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
        elif command == "--security-test":
            orchestrator = Orchestrator()
            report = orchestrator.run_security_test()
            print(f"\nSecurity Test Complete - Status: {report.get('security_status', 'Unknown')}")
            return
        elif command == "--no-security":
            orchestrator = Orchestrator(enable_security=False)
            orchestrator.run()
            return
        elif command == "--help":
            print("""
Stock Portfolio Monitor - Usage

Commands:
  python main.py                Run complete monitoring cycle (all agents + security)
  python main.py --risk-only    Run only portfolio risk scanner
  python main.py --news-only    Run only news impact analyzer
  python main.py --security-test Run security supervisor tests
  python main.py --no-security  Run without security supervision
  python main.py --help         Show this help message

Environment Variables:
  PORTFOLIO_FILE    Path to portfolio file (default: portfolio.json)
  NEWS_SOURCE       News source: 'yfinance' (default), 'file', 'api', 'rss'

Examples:
  python main.py                      # Full system with security
  PORTFOLIO_FILE=my_portfolio.json python main.py
  NEWS_SOURCE=file python main.py     # Use custom news file
  python main.py --security-test      # Test security features
  python main.py --no-security        # Disable security monitoring
            """)
            return
    
    # Run complete monitoring cycle with security
    orchestrator = Orchestrator()
    orchestrator.run()


if __name__ == "__main__":
    main()

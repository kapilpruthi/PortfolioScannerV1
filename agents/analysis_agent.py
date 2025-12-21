"""News Impact Analysis Agent."""

from typing import List, Dict, Any
from datetime import datetime


class AnalysisAgent:
    """Agent responsible for news sentiment and impact analysis."""
    
    def __init__(self, news_fetcher, portfolio_tickers: List[str], security_supervisor=None):
        """
        Initialize analysis agent.
        
        Args:
            news_fetcher: NewsFetcher instance for getting headlines
            portfolio_tickers: List of tickers in portfolio for context
            security_supervisor: SecuritySupervisor instance for monitoring
        """
        self.news_fetcher = news_fetcher
        self.portfolio_tickers = portfolio_tickers
        self.security_supervisor = security_supervisor
    
    def analyze_headline(self, headline: str, source: str = "Unknown") -> Dict[str, Any]:
        """
        Analyze a news headline for sentiment and impact.
        
        Args:
            headline: News headline text
            source: News source name
        
        Returns:
            Analysis with sentiment, impact, and confidence
        """
        headline_lower = headline.lower()
        
        # Sentiment keywords
        bearish_keywords = [
            'delay', 'drop', 'fall', 'miss', 'cut', 'lawsuit', 'investigation',
            'decline', 'loss', 'weak', 'concern', 'risk', 'warning', 'slows',
            'disappoints', 'fails', 'struggles', 'plunge', 'crash'
        ]
        bullish_keywords = [
            'surge', 'beat', 'growth', 'record', 'innovation', 'partnership',
            'expansion', 'profit', 'strong', 'upgrade', 'breakthrough', 'soars',
            'announces', 'launches', 'wins', 'exceeds', 'rally'
        ]
        
        # Count sentiment indicators
        bearish_count = sum(1 for word in bearish_keywords if word in headline_lower)
        bullish_count = sum(1 for word in bullish_keywords if word in headline_lower)
        
        # Determine sentiment
        if bearish_count > bullish_count:
            sentiment = "Bearish"
            impact_direction = "downside"
        elif bullish_count > bearish_count:
            sentiment = "Bullish"
            impact_direction = "upside"
        else:
            sentiment = "Neutral"
            impact_direction = "neutral"
        
        # Detect related tickers
        related_tickers = [ticker for ticker in self.portfolio_tickers
                          if ticker.lower() in headline_lower]
        
        # Company name mapping
        company_map = {
            'apple': 'AAPL', 'microsoft': 'MSFT', 'google': 'GOOGL',
            'alphabet': 'GOOGL', 'amazon': 'AMZN', 'tesla': 'TSLA',
            'nvidia': 'NVDA', 'meta': 'META', 'facebook': 'META',
            'amd': 'AMD', 'netflix': 'NFLX', 'intel': 'INTC'
        }
        
        for company, ticker in company_map.items():
            if company in headline_lower and ticker in self.portfolio_tickers:
                if ticker not in related_tickers:
                    related_tickers.append(ticker)
        
        # Confidence score (1-5)
        confidence = min(5, max(1, bearish_count + bullish_count + len(related_tickers)))
        
        return {
            'headline': headline,
            'source': source,
            'sentiment': sentiment,
            'impact_direction': impact_direction,
            'related_tickers': related_tickers,
            'confidence_score': confidence,
            'analysis': self._generate_analysis(headline, sentiment, related_tickers, confidence)
        }
    
    def _generate_analysis(self, headline: str, sentiment: str,
                          tickers: List[str], confidence: int) -> str:
        """Generate plain-English analysis."""
        if not tickers:
            return f"{sentiment} sentiment detected, but no direct portfolio impact."
        
        ticker_str = ', '.join(tickers)
        impact = "Bearish" if sentiment == "Bearish" else "Bullish" if sentiment == "Bullish" else "Neutral"
        
        return f"Headline: '{headline}' → {impact} impact on {ticker_str} (Score: {confidence})."
    
    def analyze(self, source: str = "yfinance") -> Dict[str, Any]:
        """
        Run news impact analysis.
        
        Args:
            source: News source ('yfinance', 'file', 'api', 'rss')
        
        Returns:
            Complete news analysis results
        """
        print("[Analysis Agent] Analyzing news impact...")
        
        # Validate API call with security supervisor
        if self.security_supervisor:
            if not self.security_supervisor.validate_api_call(
                "AnalysisAgent", f"news_fetch_{source}", 
                {"source": source, "tickers": self.portfolio_tickers}
            ):
                print("  ⚠ Security supervisor blocked news API call")
                return {
                    'timestamp': datetime.now().isoformat(),
                    'total_headlines': 0,
                    'high_impact_count': 0,
                    'bearish_count': 0,
                    'bullish_count': 0,
                    'analyses': [],
                    'high_impact_news': [],
                    'security_blocked': True
                }
        
        # Fetch headlines (pass tickers for yfinance)
        if source == "yfinance":
            headlines = self.news_fetcher.fetch(source=source, tickers=self.portfolio_tickers)
        else:
            headlines = self.news_fetcher.fetch(source=source)
        
        if not headlines:
            print("⚠ No headlines available for analysis")
            return {
                'timestamp': datetime.now().isoformat(),
                'total_headlines': 0,
                'high_impact_count': 0,
                'bearish_count': 0,
                'bullish_count': 0,
                'analyses': [],
                'high_impact_news': []
            }
        
        # Analyze each headline
        analyses = []
        for item in headlines:
            headline = item.get('headline', item.get('title', ''))
            source_name = item.get('source', 'Unknown')
            
            if headline:
                analysis = self.analyze_headline(headline, source_name)
                analyses.append(analysis)
        
        # Aggregate insights
        high_impact = [a for a in analyses if a['confidence_score'] >= 4]
        bearish_news = [a for a in analyses if a['sentiment'] == 'Bearish']
        bullish_news = [a for a in analyses if a['sentiment'] == 'Bullish']
        
        results = {
            'timestamp': datetime.now().isoformat(),
            'total_headlines': len(analyses),
            'high_impact_count': len(high_impact),
            'bearish_count': len(bearish_news),
            'bullish_count': len(bullish_news),
            'analyses': analyses,
            'high_impact_news': high_impact
        }
        
        print(f"✓ Analyzed {results['total_headlines']} headlines")
        print(f"✓ High-impact news: {results['high_impact_count']}")
        
        return results

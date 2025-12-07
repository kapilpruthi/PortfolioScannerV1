"""News fetching tool for market headlines."""

import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
import yfinance as yf


class NewsFetcher:
    """Fetches news headlines from various sources including yfinance."""
    
    def __init__(self, news_file: Optional[str] = None):
        """
        Initialize news fetcher.
        
        Args:
            news_file: Optional path to JSON file with news headlines (for testing/fallback)
        """
        self.news_file = news_file
        self.cache = {}
    
    def fetch_from_file(self) -> List[Dict[str, str]]:
        """
        Load news headlines from JSON file.
        
        Returns:
            List of headlines with 'headline' and 'source' keys
        """
        if not self.news_file:
            print("⚠ No news file configured. Use yfinance for real-time news.")
            return []
            
        if not os.path.exists(self.news_file):
            print(f"⚠ News file {self.news_file} not found")
            return []
        
        try:
            with open(self.news_file, 'r') as f:
                headlines = json.load(f)
            return headlines
        except Exception as e:
            print(f"Error loading news file: {e}")
            return []
    
    def fetch_from_yfinance(self, tickers: List[str], max_per_ticker: int = 5) -> List[Dict[str, str]]:
        """
        Fetch news from Yahoo Finance for given tickers.
        
        Args:
            tickers: List of stock tickers to fetch news for
            max_per_ticker: Maximum news items per ticker
        
        Returns:
            List of headlines with metadata
        """
        all_news = []
        seen_titles = set()  # Avoid duplicates
        
        for ticker in tickers:
            try:
                # Check cache
                cache_key = f"news_{ticker}"
                if cache_key in self.cache:
                    all_news.extend(self.cache[cache_key])
                    continue
                
                # Fetch from yfinance
                stock = yf.Ticker(ticker)
                news = stock.news
                
                if not news:
                    print(f"  ℹ No news available for {ticker}")
                    continue
                
                ticker_news = []
                for item in news[:max_per_ticker]:
                    # Extract title from nested content structure
                    content = item.get('content', {})
                    title = content.get('title', item.get('title', ''))
                    
                    # Skip if no title or duplicate
                    if not title or title in seen_titles:
                        continue
                    seen_titles.add(title)
                    
                    # Extract provider info
                    provider = content.get('provider', item.get('provider', {}))
                    source = provider.get('displayName', 'Yahoo Finance') if isinstance(provider, dict) else 'Yahoo Finance'
                    
                    # Extract URL
                    canonical_url = content.get('canonicalUrl', item.get('canonicalUrl', {}))
                    link = canonical_url.get('url', item.get('link', '')) if isinstance(canonical_url, dict) else ''
                    
                    # Extract publish date
                    pub_date = content.get('pubDate', item.get('pubDate', ''))
                    
                    # Create news item
                    news_item = {
                        'headline': title,
                        'source': source,
                        'ticker': ticker,
                        'link': link,
                        'published': pub_date
                    }
                    ticker_news.append(news_item)
                    all_news.append(news_item)
                
                # Cache results
                self.cache[cache_key] = ticker_news
                
                print(f"  ✓ Fetched {len(ticker_news)} news items for {ticker}")
                
            except Exception as e:
                print(f"  ⚠ Error fetching news for {ticker}: {e}")
                continue
        
        return all_news
    
    def fetch_from_api(self, api_key: str = None, query: str = "stocks") -> List[Dict[str, str]]:
        """
        Fetch news from external API (NewsAPI.org example).
        
        Args:
            api_key: API key for news service
            query: Search query
        
        Returns:
            List of headlines
        """
        # Placeholder for NewsAPI integration
        # Uncomment and configure when ready:
        #
        # import requests
        # api_key = api_key or os.getenv('NEWS_API_KEY')
        # url = f'https://newsapi.org/v2/everything?q={query}&apiKey={api_key}'
        # response = requests.get(url)
        # articles = response.json()['articles']
        # return [{'headline': a['title'], 'source': a['source']['name']} 
        #         for a in articles[:20]]
        
        print("API fetching not configured. Using file-based news.")
        return self.fetch_from_file()
    
    def fetch_from_rss(self, feed_url: str = None) -> List[Dict[str, str]]:
        """
        Fetch news from RSS feed.
        
        Args:
            feed_url: RSS feed URL
        
        Returns:
            List of headlines
        """
        # Placeholder for RSS integration
        # Uncomment and install feedparser when ready:
        #
        # import feedparser
        # feed_url = feed_url or 'https://feeds.finance.yahoo.com/rss/2.0/headline'
        # feed = feedparser.parse(feed_url)
        # return [{'headline': entry.title, 'source': 'Yahoo Finance'} 
        #         for entry in feed.entries[:20]]
        
        print("RSS fetching not configured. Using file-based news.")
        return self.fetch_from_file()
    
    def fetch(self, source: str = "yfinance", tickers: Optional[List[str]] = None, **kwargs) -> List[Dict[str, str]]:
        """
        Fetch news from specified source.
        
        Args:
            source: 'yfinance' (default), 'file', 'api', or 'rss'
            tickers: List of tickers (required for yfinance)
            **kwargs: Additional arguments for specific sources
        
        Returns:
            List of headlines
        """
        if source == "yfinance":
            if not tickers:
                print("⚠ No tickers provided for yfinance.")
                return []
            return self.fetch_from_yfinance(tickers, **kwargs)
        elif source == "api":
            return self.fetch_from_api(**kwargs)
        elif source == "rss":
            return self.fetch_from_rss(**kwargs)
        elif source == "file":
            return self.fetch_from_file()
        else:
            print(f"⚠ Unknown news source: {source}. Use 'yfinance' for real-time news.")
            return []
    
    def clear_cache(self):
        """Clear the news cache."""
        self.cache.clear()

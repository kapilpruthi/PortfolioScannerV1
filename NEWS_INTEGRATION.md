# News Integration with Yahoo Finance

The system now uses **yfinance** to fetch real-time news headlines for your portfolio stocks.

## How It Works

### Automatic News Fetching

When you run the system, it automatically fetches the latest news for each stock in your portfolio:

```bash
python main.py
```

Output:
```
[2/3] Running News Impact Analyzer...
[Analysis Agent] Analyzing news impact...
  ✓ Fetched 5 news items for AAPL
  ✓ Fetched 5 news items for GOOGL
  ✓ Fetched 4 news items for MSFT
  ✓ Fetched 5 news items for NVDA
  ✓ Fetched 5 news items for TSLA
✓ Analyzed 29 headlines
```

### News Sources

The system supports multiple news sources:

1. **yfinance** (default) - Real-time news from Yahoo Finance
2. **file** - Load from `news_headlines.json`
3. **api** - NewsAPI.org (requires API key)
4. **rss** - RSS feeds (requires configuration)

## Configuration

### Use Yahoo Finance (Default)

No configuration needed! Just run:

```bash
python main.py
```

### Use File-Based News

Set environment variable:

```bash
NEWS_SOURCE=file python main.py
```

Or create `news_headlines.json`:

```json
[
  {
    "headline": "Your custom headline",
    "source": "Custom Source"
  }
]
```

### Control News Volume

Fetch more or fewer news items per ticker:

```python
from tools import NewsFetcher

fetcher = NewsFetcher()
news = fetcher.fetch(
    source='yfinance',
    tickers=['AAPL', 'MSFT'],
    max_per_ticker=10  # Default is 5
)
```

## Features

### 1. Automatic Ticker Association

News is automatically associated with the relevant ticker:

```python
{
  "headline": "Apple announces new product",
  "source": "Yahoo Finance",
  "ticker": "AAPL",  # Automatically tagged
  "link": "https://...",
  "published": "2025-12-02T..."
}
```

### 2. Duplicate Removal

The system automatically removes duplicate headlines across tickers.

### 3. Caching

News is cached to avoid redundant API calls:

```python
# First call - fetches from API
news1 = fetcher.fetch(source='yfinance', tickers=['AAPL'])

# Second call - uses cache
news2 = fetcher.fetch(source='yfinance', tickers=['AAPL'])
```

Clear cache when needed:

```python
fetcher.clear_cache()
```

### 4. Sentiment Analysis

Each headline is analyzed for sentiment:

```python
{
  "headline": "Apple stock surges on strong earnings",
  "sentiment": "Bullish",
  "impact_direction": "upside",
  "confidence_score": 4
}
```

## Examples

### Fetch News for Specific Tickers

```python
from tools import NewsFetcher

fetcher = NewsFetcher()

# Fetch news for tech stocks
news = fetcher.fetch(
    source='yfinance',
    tickers=['AAPL', 'GOOGL', 'MSFT'],
    max_per_ticker=5
)

print(f"Fetched {len(news)} headlines")

for item in news:
    print(f"{item['ticker']}: {item['headline']}")
```

### Analyze News Impact

```python
from tools import NewsFetcher
from agents import AnalysisAgent

# Setup
fetcher = NewsFetcher()
tickers = ['AAPL', 'MSFT', 'GOOGL']
agent = AnalysisAgent(fetcher, tickers)

# Analyze
results = agent.analyze(source='yfinance')

print(f"Total headlines: {results['total_headlines']}")
print(f"Bearish: {results['bearish_count']}")
print(f"Bullish: {results['bullish_count']}")
print(f"High impact: {results['high_impact_count']}")
```

### Switch Between Sources

```python
# Use Yahoo Finance
results = agent.analyze(source='yfinance')

# Use file
results = agent.analyze(source='file')

# Use API (if configured)
results = agent.analyze(source='api')
```

## News Data Structure

### Input (from yfinance)

```python
{
  "headline": "Stock market today: Dow rises...",
  "source": "Yahoo Finance",
  "ticker": "AAPL",
  "link": "https://finance.yahoo.com/...",
  "published": "2025-12-02T21:04:42Z"
}
```

### Output (after analysis)

```python
{
  "headline": "Stock market today: Dow rises...",
  "source": "Yahoo Finance",
  "sentiment": "Bullish",
  "impact_direction": "upside",
  "related_tickers": ["AAPL"],
  "confidence_score": 3,
  "analysis": "Headline: '...' → Bullish impact on AAPL (Score: 3)."
}
```

## Advanced Usage

### Custom News Fetcher

Create your own news source:

```python
class CustomNewsFetcher(NewsFetcher):
    def fetch_from_custom_source(self):
        # Your custom logic
        return [
            {'headline': '...', 'source': '...'}
        ]
```

### Filter News by Date

```python
from datetime import datetime, timedelta

# Fetch news
news = fetcher.fetch(source='yfinance', tickers=['AAPL'])

# Filter last 24 hours
recent = []
cutoff = datetime.now() - timedelta(days=1)

for item in news:
    pub_date = datetime.fromisoformat(item['published'].replace('Z', '+00:00'))
    if pub_date > cutoff:
        recent.append(item)

print(f"Found {len(recent)} recent headlines")
```

### Aggregate News by Sentiment

```python
from collections import Counter

# Analyze news
results = agent.analyze(source='yfinance')

# Count sentiments
sentiments = [a['sentiment'] for a in results['analyses']]
counts = Counter(sentiments)

print(f"Bullish: {counts['Bullish']}")
print(f"Bearish: {counts['Bearish']}")
print(f"Neutral: {counts['Neutral']}")
```

## Troubleshooting

### No News Fetched

**Problem:** `✓ Fetched 0 news items for AAPL`

**Solutions:**
1. Check internet connection
2. Verify ticker symbol is valid
3. Try again later (may be rate limited)
4. Use file-based news as fallback

### Rate Limiting

Yahoo Finance may rate limit requests.

**Solutions:**
1. Reduce `max_per_ticker`
2. Add delays between requests
3. Use caching effectively
4. Switch to file-based news

### Empty Headlines

**Problem:** Headlines are empty or missing

**Solutions:**
1. Update yfinance: `pip install --upgrade yfinance`
2. Check yfinance API changes
3. Use file-based news as fallback

## Environment Variables

```bash
# Set news source
export NEWS_SOURCE=yfinance  # or 'file', 'api', 'rss'

# Run system
python main.py
```

## Testing

Test news fetching:

```bash
# Test yfinance integration
python test_tools.py

# Test news analysis
python test_agents.py

# Test complete system
python main.py --news-only
```

## Benefits of yfinance Integration

✅ **Real-time news** - Always get the latest headlines
✅ **No API keys needed** - Free and easy to use
✅ **Automatic ticker association** - News is tagged with relevant stocks
✅ **Multiple sources** - Yahoo Finance aggregates from many publishers
✅ **No rate limits** (reasonable use) - More reliable than many APIs
✅ **Rich metadata** - Includes links, publish dates, sources

## Fallback Strategy

The system gracefully falls back to file-based news if yfinance fails:

```python
# Try yfinance first
try:
    news = fetcher.fetch(source='yfinance', tickers=tickers)
except Exception as e:
    print(f"yfinance failed: {e}")
    # Fall back to file
    news = fetcher.fetch(source='file')
```

## Next Steps

1. **Run the system** with yfinance (default)
2. **Review news analysis** in `monitoring_results.json`
3. **Customize sentiment keywords** in `agents/analysis_agent.py`
4. **Add more news sources** as needed
5. **Integrate with LLM** for advanced analysis (see `llm_news_analyzer.py`)

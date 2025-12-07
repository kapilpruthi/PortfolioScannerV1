# AgentCore Deployment Guide

## Pre-Deployment Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Portfolio configured in `portfolio.json`
- [ ] Tested locally with `python main.py`

## Deployment Steps

### 1. Prepare Your Environment

```bash
# Install dependencies
pip install -r requirements.txt

# Test the system locally
python main.py
```

### 2. Configure AgentCore

The `agentcore_config.json` is pre-configured with:
- **Schedule**: Every 15 minutes (`*/15 * * * *`)
- **Inputs**: `portfolio.json`
- **Outputs**: `monitoring_results.json`
- **News**: Real-time from Yahoo Finance (yfinance)
- **Alerts**: Email/Slack notifications for high-risk events

### 3. Deploy to AgentCore

```bash
# Deploy the agent system
agentcore deploy --config agentcore_config.json

# Verify deployment
agentcore status stock-monitor-multi-agent

# View logs
agentcore logs stock-monitor-multi-agent
```

### 4. Monitor Execution

```bash
# Check latest results
cat monitoring_results.json | jq '.daily_summary.summary_text'

# View risk alerts
cat monitoring_results.json | jq '.risk_scan.risk_alerts'

# Check news impact
cat monitoring_results.json | jq '.news_analysis.high_impact_news'
```

## Customization

### Change Execution Schedule

Edit `agentcore_config.json`:
```json
"schedule": "0 9,12,15,18 * * *"  // Run at 9am, 12pm, 3pm, 6pm
```

### Add Alert Channels

Configure Slack webhook:
```json
"alerts": {
  "enabled": true,
  "channels": ["slack"],
  "slack_webhook": "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
}
```

### Update Portfolio Dynamically

```bash
# Update portfolio file
echo '[{"ticker":"AAPL","shares":100,"cost_basis":150}]' > portfolio.json

# Trigger immediate run
agentcore run stock-monitor-multi-agent
```

## Integration with News APIs

### Option 1: NewsAPI.org

```python
import requests

def fetch_news_from_api():
    api_key = os.getenv('NEWS_API_KEY')
    url = f'https://newsapi.org/v2/everything?q=stocks&apiKey={api_key}'
    response = requests.get(url)
    articles = response.json()['articles']
    
    headlines = [{'headline': a['title'], 'source': a['source']['name']} 
                 for a in articles]
    
    with open('news_headlines.json', 'w') as f:
        json.dump(headlines, f)

# Run before main agent execution
fetch_news_from_api()
```

### Option 2: RSS Feeds

```python
import feedparser

def fetch_from_rss():
    feed = feedparser.parse('https://feeds.finance.yahoo.com/rss/2.0/headline')
    headlines = [{'headline': entry.title, 'source': 'Yahoo Finance'} 
                 for entry in feed.entries[:20]]
    
    with open('news_headlines.json', 'w') as f:
        json.dump(headlines, f)
```

## Troubleshooting

### Issue: "No data available"
- Check internet connection
- Verify ticker symbols are valid
- Try running with `--debug` flag

### Issue: "Rate limit exceeded"
- Yahoo Finance has rate limits
- Add delays between requests
- Consider using a paid data provider

### Issue: "Portfolio file not found"
- Ensure `portfolio.json` exists in the working directory
- Set `PORTFOLIO_FILE` environment variable to custom path

## Production Best Practices

1. **Data Backup**: Regularly backup `monitoring_results.json`
2. **Error Handling**: Monitor logs for API failures
3. **Rate Limiting**: Don't run more frequently than every 5 minutes
4. **Security**: Never commit API keys to version control
5. **Monitoring**: Set up alerts for agent execution failures

## Next Steps

- Integrate with LLM for advanced news analysis
- Add technical indicators (RSI, MACD, Bollinger Bands)
- Build a web dashboard for visualization
- Implement backtesting capabilities
- Add options and crypto support

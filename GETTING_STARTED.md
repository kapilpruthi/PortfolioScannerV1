# Getting Started with Stock Portfolio Monitor

Complete guide to set up and run the multi-agent portfolio monitoring system.

## Prerequisites

- Python 3.8 or higher
- Internet connection (for Yahoo Finance API)
- Basic understanding of stock tickers

## Installation

### 1. Clone or Download the Project

```bash
cd PortfolioScanner
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `yfinance` - Yahoo Finance API wrapper
- `pandas` - Data manipulation
- `numpy` - Numerical computing

### 3. Verify Installation

```bash
python test_system.py
```

You should see:
```
============================================================
Testing Multi-Agent System Components
============================================================
...
✅ All component tests passed!
```

## Configuration

### Set Up Your Portfolio

Create or edit `portfolio.json`:

```json
[
  {
    "ticker": "AAPL",
    "shares": 50,
    "cost_basis": 150.00
  },
  {
    "ticker": "GOOGL",
    "shares": 30,
    "cost_basis": 120.00
  },
  {
    "ticker": "MSFT",
    "shares": 40,
    "cost_basis": 300.00
  }
]
```

**Fields:**
- `ticker`: Stock symbol (e.g., AAPL, GOOGL, MSFT)
- `shares`: Number of shares you own
- `cost_basis`: Average price you paid per share

### News Source

The system automatically fetches **real-time news** from Yahoo Finance for all your portfolio tickers. No additional configuration needed!

The news is fetched automatically when you run the system, providing up-to-date market sentiment analysis.

## Running the System

### Complete Monitoring Cycle

Run all three agents:

```bash
python main.py
```

Output:
```
======================================================================
Stock Portfolio Monitor - Multi-Agent System
======================================================================
Execution Time: 2025-12-02 14:30:00

Initializing tools...
Initializing agents...
✓ Loaded 3 holdings
✓ Monitoring tickers: AAPL, GOOGL, MSFT

[1/3] Running Portfolio Risk Scanner...
[Portfolio Agent] Scanning portfolio...
✓ Scanned 3 holdings
✓ Total Portfolio Value: $45,234.50
✓ Found 2 risk alerts

[2/3] Running News Impact Analyzer...
[Analysis Agent] Analyzing news impact...
✓ Analyzed 2 headlines
✓ High-impact news: 1

[3/3] Generating Daily Summary...
[Summary Agent] Generating daily summary...
✓ Summary generated

======================================================================
Portfolio Summary — Dec 02

Total Value: $45,235
Daily Move: +1.2%
Unrealized P&L: +$5,234

Top Movers: AAPL +2.1%, MSFT +1.5%, GOOGL +0.3%

Risks: No significant risks detected

Opportunities: AAPL trending up, MSFT trending up

News Impact: 1 high-impact headlines detected
======================================================================

✓ Results saved to monitoring_results.json
```

### Run Individual Agents

**Portfolio Risk Scanner Only:**
```bash
python main.py --risk-only
```

**News Impact Analyzer Only:**
```bash
python main.py --news-only
```

**Show Help:**
```bash
python main.py --help
```

## Understanding the Output

### Console Output

The system prints:
1. **Initialization** - Tools and agents loaded
2. **Agent 1** - Portfolio risk scan results
3. **Agent 2** - News analysis results
4. **Agent 3** - Daily summary
5. **Final Summary** - Plain-English dashboard

### JSON Output

Results are saved to `monitoring_results.json`:

```json
{
  "risk_scan": {
    "timestamp": "2025-12-02T14:30:00",
    "total_value": 45234.50,
    "holdings": [...],
    "risk_alerts": [...],
    "concentration_alerts": [...]
  },
  "news_analysis": {
    "timestamp": "2025-12-02T14:30:00",
    "total_headlines": 2,
    "analyses": [...],
    "high_impact_news": [...]
  },
  "daily_summary": {
    "timestamp": "2025-12-02T14:30:00",
    "summary_text": "...",
    "portfolio_metrics": {...},
    "risk_summary": {...},
    "news_summary": {...}
  }
}
```

## Common Use Cases

### Daily Portfolio Check

Run once per day:
```bash
python main.py
```

Review the summary for:
- Total portfolio value
- Daily P&L
- Risk alerts
- Opportunities

### Continuous Monitoring

Set up a cron job (Linux/Mac):
```bash
# Run every 15 minutes during market hours (9:30 AM - 4:00 PM ET)
*/15 9-16 * * 1-5 cd /path/to/PortfolioScanner && python main.py
```

Or use AgentCore for automated deployment (see DEPLOYMENT.md).

### Risk-Only Scan

Quick risk check without news:
```bash
python main.py --risk-only
```

### Multiple Portfolios

Track different portfolios:
```bash
# Personal portfolio
PORTFOLIO_FILE=personal.json python main.py

# Retirement portfolio
PORTFOLIO_FILE=retirement.json python main.py
```

## Customization

### Adjust Risk Thresholds

Edit `agents/portfolio_agent.py`:

```python
# Line ~150 in generate_risk_alerts()
if abs(holding['day_change_pct']) > 2:  # Change threshold
    alerts.append(...)
```

### Add More News Sources

Edit `tools/news_fetcher.py`:

```python
def fetch_from_api(self, api_key: str = None):
    # Add your NewsAPI.org integration
    import requests
    api_key = api_key or os.getenv('NEWS_API_KEY')
    url = f'https://newsapi.org/v2/everything?q=stocks&apiKey={api_key}'
    response = requests.get(url)
    return response.json()['articles']
```

### Change Output Format

Edit `agents/summary_agent.py` to customize the summary format.

## Troubleshooting

### "No module named 'yfinance'"

**Solution:**
```bash
pip install -r requirements.txt
```

### "Portfolio file not found"

**Solution:**
Create `portfolio.json` in the project directory or specify path:
```bash
PORTFOLIO_FILE=/path/to/portfolio.json python main.py
```

### "No data available for ticker"

**Possible causes:**
- Invalid ticker symbol
- Market is closed
- Internet connection issue
- Yahoo Finance API rate limit

**Solution:**
- Verify ticker symbols are correct
- Check internet connection
- Wait a few minutes and retry

### Rate Limit Errors

Yahoo Finance has rate limits (~2000 requests/hour).

**Solution:**
- Don't run more frequently than every 5 minutes
- Reduce number of holdings
- Add delays between requests

### Empty News Analysis

**Solution:**
- Create `news_headlines.json` with headlines
- Or integrate with NewsAPI (see Customization)

## Next Steps

### 1. Deploy to AgentCore

For automated monitoring:
```bash
agentcore deploy --config agentcore_config.json
```

See `DEPLOYMENT.md` for details.

### 2. Add LLM Analysis

Upgrade news analysis with GPT-4:
- See `llm_news_analyzer.py` for example
- Replace rule-based sentiment in `AnalysisAgent`

### 3. Build Dashboard

Create a web interface:
- Read `monitoring_results.json`
- Display charts and metrics
- Add real-time updates

### 4. Add Alerts

Integrate with notification services:
- Slack webhooks
- Email (SMTP)
- SMS (Twilio)
- Discord

### 5. Extend Functionality

- Add technical indicators (RSI, MACD)
- Support options and crypto
- Implement backtesting
- Add portfolio optimization

## Resources

- **Full Documentation**: `README.md`
- **Quick Start**: `QUICKSTART.md`
- **Architecture**: `ARCHITECTURE.md`
- **Project Structure**: `PROJECT_STRUCTURE.md`
- **Visual Diagrams**: `STRUCTURE_DIAGRAM.md`
- **Deployment Guide**: `DEPLOYMENT.md`

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the documentation files
3. Test with `python test_system.py`
4. Verify your portfolio file format

## Example Workflow

```bash
# 1. Set up portfolio
vim portfolio.json

# 2. Test the system
python test_system.py

# 3. Run first scan
python main.py

# 4. Review results
cat monitoring_results.json | jq '.daily_summary.summary_text'

# 5. Set up automated monitoring
agentcore deploy --config agentcore_config.json

# 6. Check status
agentcore status stock-monitor-multi-agent
```

Happy monitoring! 📈

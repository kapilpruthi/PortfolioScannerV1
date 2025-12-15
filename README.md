# Stock Portfolio Monitor - Multi-Agent System

A modular multi-agent system that monitors your stock portfolio with risk scanning, news impact analysis, portfolio optimization, and daily summaries. Built for AgentCore deployment with clean separation of tools and agents.

## Four Core Agents

### 1. Portfolio Risk Scanner
Analyzes your holdings and generates risk alerts:
- **Day change %** for each position
- **1-week and 1-month volatility** tracking
- **Trend direction** using EMA/SMA signals
- **Portfolio concentration risk** (e.g., "AAPL is 42% of portfolio")
- Plain-English alerts like: *"NVDA dropped 3.1% today — highest daily move in 1 month"*

### 2. News Impact Analyzer
Fetches and analyzes real-time news using Yahoo Finance:
- **Real-time news fetching** from Yahoo Finance (via yfinance)
- **Sentiment analysis** (Bearish/Bullish/Neutral)
- **Potential upside/downside impact** on your holdings
- **Related tickers** detection
- **Confidence score** (1-5) for each headline
- Example: *"Headline: 'Apple delays M3 Mac launch' → Bearish impact on AAPL (Score: 3)"*

### 3. Portfolio Optimization Agent
Identifies opportunities to improve portfolio health:
- **Tax Loss Harvesting**: Suggests positions to sell to offset capital gains
- **Underperformers**: Flags stocks with >5% loss or bearish trends
- **Low Impact Holdings**: Identifies small "dust" positions (<1% allocation)

### 4. Daily Summary Generator
Creates a concise dashboard combining all insights:
```
Portfolio Summary — Dec 2

Total Value: $345,000
Daily Move: -1.3%
Unrealized P&L: +$12,450

Top Movers: TSLA -4.1%, META +2.3%, NVDA +1.8%

Risks: Tech-heavy allocation (61%), NVDA volatility spike

Opportunities: AMZN near support, MSFT trending up
```

## Features

### 🌐 Web Dashboard
- **Interactive Charts** - Portfolio allocation, sector breakdown, performance metrics
- **Real-time Data** - Auto-refresh every 5 minutes
- **Sortable Tables** - Click any column header to sort holdings
- **Responsive Design** - Beautiful gradient UI that works on all devices
- **Risk Alerts** - Visual warnings for concentration and volatility

### 📊 Analytics
- **Sector Classification** - Automatic categorization into 10+ sectors
- **Performance Tracking** - Daily and overall P&L with percentages
- **Volatility Analysis** - 1-week and 1-month volatility metrics
- **Trend Detection** - EMA/SMA-based trend signals

### 📰 News Integration
- **Real-time News** - Fetches latest headlines from Yahoo Finance
- **Sentiment Analysis** - AI-powered sentiment scoring
- **Impact Assessment** - Confidence scores for each news item

### 🎯 Portfolio Optimization
- **Tax Loss Harvesting** - Identify opportunities to offset gains
- **Performance Watchlist** - Flag significant underperformers
- **Clean Up** - Find low-impact "dust" positions

## Project Structure

```
.
├── main.py                    # Main orchestrator
├── agents/                    # Agent modules
│   ├── portfolio_agent.py     # Risk scanner
│   ├── analysis_agent.py      # News analyzer
│   ├── optimization_agent.py  # Optimization engine
│   └── summary_agent.py       # Summary generator
├── tools/                     # Tool modules
│   ├── price_fetcher.py       # Yahoo Finance integration
│   ├── news_fetcher.py        # Real-time news fetcher
│   └── data_loader.py         # Portfolio/config loader
├── web/                       # Web dashboard
│   ├── app.py                 # Flask server
│   └── templates/             # HTML templates
├── portfolio.json             # Your holdings (gitignored)
├── portfolio.example.json     # Example portfolio
└── run_dashboard.sh           # Quick start script
```

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Your Portfolio

Copy the example and add your holdings:
```bash
cp portfolio.example.json portfolio.json
```

Then edit `portfolio.json` with your actual holdings:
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
  }
]
```

**Note:** `portfolio.json` is gitignored to keep your real holdings private. The system will automatically use `portfolio.example.json` if `portfolio.json` doesn't exist.



### 3. Run the System

**Option A: Web Dashboard (Recommended)**
```bash
./run_dashboard.sh
# Or manually:
python web/app.py --port=8080
```

Then open http://localhost:8080 in your browser to see:
- 📊 **Portfolio Allocation** - Pie chart by ticker (sorted by size)
- 🏢 **Sector Allocation** - Pie chart by sector (Tech, Finance, etc.)
- 📈 **Daily Gain/Loss** - Bar chart showing today's performance
- 💰 **Overall Gain/Loss** - Bar chart showing total unrealized P&L
- ⚠️ **Risk Alerts** - Concentration and volatility warnings
- 📰 **Latest News** - Real-time news with sentiment analysis
- 📋 **Holdings Table** - Sortable table with all positions (click headers to sort)

**Option B: Command Line**
```bash
python main.py
```

Run individual agents:
```bash
python main.py --risk-only   # Portfolio risk scanner only
python main.py --news-only   # News analyzer only
python main.py --help        # Show all options
```

## Deploy to AgentCore

```bash
agentcore deploy --config agentcore_config.json
```

The system runs every 15 minutes and outputs to `monitoring_results.json`.

## Configuration

### Environment Variables
- `PORTFOLIO_FILE`: Path to portfolio file (default: `portfolio.json`)
- `NEWS_SOURCE`: News source (default: `yfinance` for real-time news)

### AgentCore Schedule
Edit `agentcore_config.json`:
```json
"schedule": "*/15 * * * *"  // Every 15 minutes
```

## Output Structure

`monitoring_results.json` contains:
```json
{
  "risk_scan": {
    "total_value": 345000,
    "holdings": [...],
    "risk_alerts": [...],
    "concentration_alerts": [...]
  },
  "news_analysis": {
    "analyses": [...],
    "high_impact_news": [...]
  },
  "optimization": {
    "tax_loss_candidates": [...],
    "underperformers": [...]
  },
  "daily_summary": {
    "summary_text": "...",
    "portfolio_metrics": {...}
  }
}
```

## Example Output

```
======================================================================
Stock Portfolio Monitor - Multi-Agent System
======================================================================
Execution Time: 2025-12-02 14:30:00

Initializing tools...
Initializing agents...
✓ Loaded 7 holdings
✓ Monitoring tickers: AAPL, GOOGL, MSFT, NVDA, TSLA, META, AMZN

[1/3] Running Portfolio Risk Scanner...
[Portfolio Agent] Scanning portfolio...
✓ Scanned 7 holdings
✓ Total Portfolio Value: $345,234.50
✓ Found 3 risk alerts

[2/3] Running News Impact Analyzer...
[Analysis Agent] Analyzing news impact...
✓ Analyzed 7 headlines
✓ High-impact news: 2

[3/4] Generating Daily Summary...
[Summary Agent] Generating daily summary...
✓ Summary generated

[4/4] Running Portfolio Optimization...
[Optimization Agent] Analyzing portfolio opportunities...
✓ Found 1 tax loss candidates
✓ Found 2 underperformers

======================================================================
Portfolio Summary — Dec 2

Total Value: $345,235
Daily Move: -1.3%
Unrealized P&L: +$12,450

Top Movers: TSLA -4.1%, META +2.3%, NVDA +1.8%

Risks: NVDA dropped 3.1% today — highest daily move in 1 month; Your portfolio is 58% in tech — consider diversification

Opportunities: AMZN near support, MSFT trending up

News Impact: 2 high-impact headlines detected
======================================================================

✓ Results saved to monitoring_results.json
```

## Extending the System

### Add LLM-Powered News Analysis
Replace the rule-based sentiment analysis in `NewsImpactAnalyzer` with an LLM call for more sophisticated reasoning.

### Custom Risk Thresholds
Modify concentration and volatility thresholds in `PortfolioRiskScanner`.

### Real-time Alerts
Integrate with Slack, email, or SMS for instant notifications when high-risk events occur.

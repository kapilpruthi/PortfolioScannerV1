# Quick Start Guide

Get your stock monitoring agent running in 5 minutes.

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Configure Your Portfolio

Edit `portfolio.json` with your actual holdings:

```json
[
  {
    "ticker": "AAPL",
    "shares": 50,
    "cost_basis": 150.00
  }
]
```

## 3. Run Locally

```bash
python main.py
```

Or test individual components:
```bash
python test_system.py        # Test all components
python main.py --risk-only   # Run only risk scanner
python main.py --news-only   # Run only news analyzer
```

You'll see output like:

```
======================================================================
Stock Portfolio Monitor - Multi-Agent System
======================================================================

[Agent 1] Running Portfolio Risk Scanner...
✓ Scanned 7 holdings
✓ Total Portfolio Value: $345,234.50
✓ Found 3 risk alerts

[Agent 2] Running News Impact Analyzer...
✓ Analyzed 7 headlines
✓ High-impact news: 2

[Agent 3] Generating Daily Summary...

======================================================================
Portfolio Summary — Dec 2

Total Value: $345,235
Daily Move: -1.3%
Unrealized P&L: +$12,450

Top Movers: TSLA -4.1%, META +2.3%, NVDA +1.8%

Risks: NVDA dropped 3.1% today — highest daily move in 1 month

Opportunities: AMZN near support, MSFT trending up
======================================================================
```

## 4. Check Results

```bash
cat monitoring_results.json
```

## 5. Deploy to AgentCore

```bash
agentcore deploy --config agentcore_config.json
```

## What's Next?

- **Customize alerts**: Edit risk thresholds in `agents/portfolio_agent.py`
- **News sources**: Uses real-time Yahoo Finance by default
- **Schedule changes**: Modify `agentcore_config.json` schedule
- **LLM integration**: See `llm_news_analyzer.py` for advanced analysis

## Common Commands

```bash
# Run complete system
python main.py

# Test all components
python test_system.py

# Run individual agents
python main.py --risk-only
python main.py --news-only

# View help
python main.py --help

# View detailed architecture
cat ARCHITECTURE.md

# Read deployment guide
cat DEPLOYMENT.md

# Check agent status (after deployment)
agentcore status stock-monitor-multi-agent

# View logs
agentcore logs stock-monitor-multi-agent

# Trigger manual run
agentcore run stock-monitor-multi-agent
```

## Troubleshooting

**"No module named 'yfinance'"**
→ Run `pip install -r requirements.txt`

**"Portfolio file not found"**
→ Create `portfolio.json` in the same directory

**"No data available"**
→ Check internet connection and verify ticker symbols

**Rate limit errors**
→ Reduce frequency or add delays between API calls

## Support

- Full documentation: `README.md`
- Architecture details: `ARCHITECTURE.md`
- Deployment guide: `DEPLOYMENT.md`

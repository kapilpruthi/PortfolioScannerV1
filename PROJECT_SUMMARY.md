# Stock Portfolio Monitor - Project Summary

## What We Built

A production-ready, three-agent system for intelligent stock portfolio monitoring, designed for AgentCore deployment.

## Three Core Agents

### 🔍 Agent 1: Portfolio Risk Scanner
- Fetches real-time price data from Yahoo Finance
- Calculates day change %, 1-week/1-month volatility
- Detects trend direction using EMA/SMA signals
- Identifies portfolio concentration risks
- Generates plain-English alerts like:
  - *"NVDA dropped 3.1% today — highest daily move in 1 month"*
  - *"Your portfolio is 58% in tech — consider diversification"*

### 📰 Agent 2: News Impact Analyzer
- Processes news headlines for sentiment analysis
- Detects related tickers and impact direction
- Assigns confidence scores (1-5)
- Outputs like:
  - *"Headline: 'Apple delays M3 Mac launch' → Bearish impact on AAPL (Score: 3)"*
- Ready for LLM enhancement (see `llm_news_analyzer.py`)

### 📊 Agent 3: Daily Summary Generator
- Aggregates insights from Agents 1 & 2
- Creates concise dashboard with:
  - Total portfolio value and daily P&L
  - Top movers
  - Risk alerts
  - Opportunities (stocks near support, trending up)
  - News impact summary

## File Structure

```
.
├── main.py                    # Main orchestrator (entry point)
│
├── agents/                    # Agent modules
│   ├── portfolio_agent.py     # Risk scanner
│   ├── analysis_agent.py      # News analyzer
│   └── summary_agent.py       # Summary generator
│
├── tools/                     # Tool modules
│   ├── data_loader.py         # Portfolio/config loader
│   ├── price_fetcher.py       # Yahoo Finance API
│   └── news_fetcher.py        # News headline fetcher
│
├── portfolio.json             # Your holdings
├── agentcore_config.json      # AgentCore deployment config
├── requirements.txt           # Python dependencies
│
├── README.md                  # Full documentation
├── QUICKSTART.md              # 5-minute setup guide
├── ARCHITECTURE.md            # System design details
├── DEPLOYMENT.md              # AgentCore deployment guide
├── PROJECT_STRUCTURE.md       # Detailed structure docs
├── STRUCTURE_DIAGRAM.md       # Visual diagrams
│
├── llm_news_analyzer.py       # Optional LLM enhancement
├── test_system.py             # Component test script
└── .gitignore                 # Git exclusions
```

## Key Features

✅ **Real-time monitoring** - Fetches live price data
✅ **Risk detection** - Volatility spikes, concentration, trend reversals
✅ **News analysis** - Sentiment and impact scoring
✅ **Plain-English output** - No jargon, actionable insights
✅ **AgentCore ready** - Configured for automated deployment
✅ **Extensible** - Easy to add LLM, more indicators, custom alerts
✅ **Production-grade** - Error handling, logging, JSON output

## Example Output

```
Portfolio Summary — Dec 2

Total Value: $345,000
Daily Move: -1.3%
Unrealized P&L: +$12,450

Top Movers: TSLA -4.1%, META +2.3%, NVDA +1.8%

Risks: NVDA dropped 3.1% today — highest daily move in 1 month; 
       Your portfolio is 58% in tech — consider diversification

Opportunities: AMZN near support, MSFT trending up

News Impact: 2 high-impact headlines detected
```

## Technology Stack

- **Python 3.8+** - Core language
- **yfinance** - Yahoo Finance API wrapper
- **pandas/numpy** - Data processing
- **AgentCore** - Deployment platform
- **Optional**: OpenAI/Anthropic for LLM news analysis

## Getting Started

### Quick Test (2 minutes)
```bash
pip install -r requirements.txt
python test_system.py    # Test all components
python main.py           # Run complete system
```

### Deploy to AgentCore (5 minutes)
```bash
# Edit portfolio.json with your holdings
# Then deploy:
agentcore deploy --config agentcore_config.json
```

### Run Individual Agents
```bash
python main.py --risk-only   # Portfolio scanner only
python main.py --news-only   # News analyzer only
python main.py --help        # Show all options
```

## Customization Options

1. **Risk Thresholds** - Adjust volatility and concentration limits
2. **Execution Schedule** - Change from 15-min to hourly/daily
3. **Alert Channels** - Add Slack, email, SMS notifications
4. **News Sources** - Integrate NewsAPI, RSS feeds, or custom sources
5. **LLM Analysis** - Upgrade to GPT-4 for sophisticated reasoning
6. **Technical Indicators** - Add RSI, MACD, Bollinger Bands
7. **Multi-Asset** - Extend to crypto, options, bonds

## Next Steps

### Immediate
- [ ] Configure your portfolio in `portfolio.json`
- [ ] Test locally with `python main.py`
- [ ] Deploy to AgentCore

### Short-term
- [ ] Add news API integration (NewsAPI.org, RSS)
- [ ] Configure Slack/email alerts
- [ ] Customize risk thresholds for your strategy

### Long-term
- [ ] Integrate LLM for advanced news analysis
- [ ] Build web dashboard for visualization
- [ ] Add backtesting capabilities
- [ ] Implement portfolio optimization suggestions

## Documentation

- **QUICKSTART.md** - Get running in 5 minutes
- **README.md** - Complete feature documentation
- **ARCHITECTURE.md** - System design and data flow
- **DEPLOYMENT.md** - Production deployment guide

## Support & Extension

The system is designed to be modular and extensible:
- Each agent is independent and can be enhanced separately
- Add new agents by following the existing pattern
- Integrate with any LLM provider (OpenAI, Anthropic, local models)
- Connect to any data source (APIs, databases, files)

## License & Usage

This is a template system. Customize it for your needs:
- Modify risk thresholds
- Add your own indicators
- Integrate with your tools
- Deploy on your infrastructure

---

**Built for AgentCore** | **Production-Ready** | **Extensible**

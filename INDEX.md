# Stock Portfolio Monitor - Documentation Index

Quick reference to all documentation files.

## 🚀 Getting Started

**New to the project? Start here:**

1. **[GETTING_STARTED.md](GETTING_STARTED.md)** - Complete setup guide
   - Installation instructions
   - Configuration steps
   - First run walkthrough
   - Troubleshooting

2. **[QUICKSTART.md](QUICKSTART.md)** - 5-minute quick start
   - Minimal steps to get running
   - Common commands
   - Basic usage

## 📚 Core Documentation

**Understanding the system:**

3. **[README.md](README.md)** - Main documentation
   - Feature overview
   - Three-agent architecture
   - Usage examples
   - Configuration options

4. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - High-level overview
   - What we built
   - Key features
   - Technology stack
   - Next steps

## 🏗️ Architecture & Structure

**Deep dive into the design:**

5. **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture
   - Component diagram
   - Data flow
   - Agent details
   - Technology stack

6. **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - File organization
   - Directory layout
   - Module responsibilities
   - Data structures
   - Extension points

7. **[STRUCTURE_DIAGRAM.md](STRUCTURE_DIAGRAM.md)** - Visual diagrams
   - Component architecture
   - Execution flow
   - File dependencies
   - Interaction matrix

## 🚢 Deployment

**Production deployment:**

8. **[DEPLOYMENT.md](DEPLOYMENT.md)** - AgentCore deployment
   - Pre-deployment checklist
   - Deployment steps
   - Configuration
   - Integration with news APIs
   - Troubleshooting

## 📁 Project Files

### Entry Points

- **`main.py`** - Main orchestrator (run this)
- **`test_system.py`** - Component tests

### Agents (Business Logic)

- **`agents/portfolio_agent.py`** - Portfolio risk scanner
- **`agents/analysis_agent.py`** - News impact analyzer
- **`agents/summary_agent.py`** - Daily summary generator

### Tools (Data & APIs)

- **`tools/data_loader.py`** - Portfolio/config loader
- **`tools/price_fetcher.py`** - Yahoo Finance integration
- **`tools/news_fetcher.py`** - News headline fetcher

### Configuration

- **`portfolio.json`** - Your holdings (JSON format)
- **`agentcore_config.json`** - AgentCore deployment config
- **`requirements.txt`** - Python dependencies

### Optional/Advanced

- **`llm_news_analyzer.py`** - LLM-powered news analysis example

## 📖 Documentation by Use Case

### I want to...

**...get started quickly**
→ Read [QUICKSTART.md](QUICKSTART.md)

**...understand the full system**
→ Read [README.md](README.md) and [ARCHITECTURE.md](ARCHITECTURE.md)

**...set up from scratch**
→ Follow [GETTING_STARTED.md](GETTING_STARTED.md)

**...deploy to production**
→ Follow [DEPLOYMENT.md](DEPLOYMENT.md)

**...understand the code structure**
→ Read [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

**...see visual diagrams**
→ Check [STRUCTURE_DIAGRAM.md](STRUCTURE_DIAGRAM.md)

**...customize the system**
→ See extension points in [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

**...add LLM integration**
→ See [llm_news_analyzer.py](llm_news_analyzer.py)

**...troubleshoot issues**
→ Check troubleshooting sections in [GETTING_STARTED.md](GETTING_STARTED.md) and [DEPLOYMENT.md](DEPLOYMENT.md)

## 🎯 Quick Command Reference

```bash
# Installation
pip install -r requirements.txt

# Testing
python test_system.py

# Running
python main.py                # Complete system
python main.py --risk-only    # Risk scanner only
python main.py --news-only    # News analyzer only
python main.py --help         # Show help

# Deployment
agentcore deploy --config agentcore_config.json
agentcore status stock-monitor-multi-agent
agentcore logs stock-monitor-multi-agent
```

## 📊 System Overview

```
┌─────────────────────────────────────┐
│         main.py                     │
│      (Orchestrator)                 │
└─────────────────────────────────────┘
                │
        ┌───────┴───────┐
        │               │
        ▼               ▼
    ┌───────┐       ┌───────┐
    │ Tools │       │Agents │
    └───────┘       └───────┘
        │               │
        └───────┬───────┘
                ▼
    monitoring_results.json
```

## 🔧 Key Components

### Three Agents
1. **PortfolioAgent** - Risk scanning and analysis
2. **AnalysisAgent** - News sentiment and impact
3. **SummaryAgent** - Daily dashboard generation

### Three Tools
1. **DataLoader** - File I/O operations
2. **PriceFetcher** - Yahoo Finance API
3. **NewsFetcher** - News headline retrieval

## 📈 Example Output

```
Portfolio Summary — Dec 02

Total Value: $345,000
Daily Move: -1.3%
Unrealized P&L: +$12,450

Top Movers: TSLA -4.1%, META +2.3%, NVDA +1.8%

Risks: NVDA dropped 3.1% today — highest daily move in 1 month

Opportunities: AMZN near support, MSFT trending up

News Impact: 2 high-impact headlines detected
```

## 🎓 Learning Path

**Beginner:**
1. Read [QUICKSTART.md](QUICKSTART.md)
2. Run `python test_system.py`
3. Run `python main.py`
4. Review output in `monitoring_results.json`

**Intermediate:**
1. Read [README.md](README.md)
2. Customize `portfolio.json`
3. Modify risk thresholds
4. Add custom news sources

**Advanced:**
1. Read [ARCHITECTURE.md](ARCHITECTURE.md)
2. Study [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
3. Extend agents with new features
4. Integrate LLM for news analysis
5. Deploy to AgentCore

## 🔗 External Resources

- **Yahoo Finance API**: [yfinance documentation](https://pypi.org/project/yfinance/)
- **AgentCore**: Deployment platform documentation
- **NewsAPI**: [newsapi.org](https://newsapi.org/) for news integration

## 📝 Version History

- **v2.0.0** - Modular architecture with tools and agents
- **v1.0.0** - Initial monolithic implementation

## 🤝 Contributing

To extend the system:
1. Add new tools in `tools/` directory
2. Add new agents in `agents/` directory
3. Update orchestrator in `main.py`
4. Add tests in `test_system.py`
5. Update documentation

## 📄 License

See project license file for details.

---

**Need help?** Start with [GETTING_STARTED.md](GETTING_STARTED.md) or [QUICKSTART.md](QUICKSTART.md)

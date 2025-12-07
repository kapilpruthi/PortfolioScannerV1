# Visual Structure Diagram

## Component Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         main.py                                  │
│                    (Orchestrator)                                │
│                                                                  │
│  • Initializes all tools and agents                             │
│  • Coordinates execution flow                                   │
│  • Handles CLI arguments                                        │
│  • Saves results                                                │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ initializes
                              ▼
        ┌─────────────────────────────────────────────┐
        │              TOOLS LAYER                    │
        │         (Data & API Access)                 │
        └─────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ DataLoader   │    │PriceFetcher  │    │NewsFetcher   │
├──────────────┤    ├──────────────┤    ├──────────────┤
│• Load JSON   │    │• Yahoo API   │    │• yfinance    │
│• Save JSON   │    │• Get prices  │    │• File (alt)  │
│• Config      │    │• Cache data  │    │• Cache       │
└──────────────┘    └──────────────┘    └──────────────┘
                              │
                              │ used by
                              ▼
        ┌─────────────────────────────────────────────┐
        │              AGENTS LAYER                   │
        │         (Business Logic)                    │
        └─────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│Portfolio     │    │Analysis      │    │Summary       │
│Agent         │    │Agent         │    │Agent         │
├──────────────┤    ├──────────────┤    ├──────────────┤
│Uses:         │    │Uses:         │    │Uses:         │
│PriceFetcher  │    │NewsFetcher   │    │Results from  │
│              │    │              │    │other agents  │
│Calculates:   │    │Analyzes:     │    │              │
│• Volatility  │    │• Sentiment   │    │Generates:    │
│• Trends      │    │• Impact      │    │• Summary     │
│• Risks       │    │• Confidence  │    │• Dashboard   │
│• Alerts      │    │              │    │• Report      │
└──────────────┘    └──────────────┘    └──────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────────┐
        │              OUTPUT                         │
        │                                             │
        │  monitoring_results.json                    │
        │  {                                          │
        │    "risk_scan": {...},                      │
        │    "news_analysis": {...},                  │
        │    "daily_summary": {...}                   │
        │  }                                          │
        └─────────────────────────────────────────────┘
```

## Execution Flow

```
START
  │
  ├─> Load portfolio.json (DataLoader)
  │
  ├─> Initialize PriceFetcher
  │
  ├─> Initialize NewsFetcher
  │
  ├─> Create PortfolioAgent(PriceFetcher)
  │
  ├─> Create AnalysisAgent(NewsFetcher, tickers)
  │
  ├─> Create SummaryAgent()
  │
  ├─> [AGENT 1] PortfolioAgent.scan()
  │   │
  │   ├─> For each holding:
  │   │   ├─> PriceFetcher.fetch_history()
  │   │   ├─> Calculate metrics
  │   │   └─> Detect risks
  │   │
  │   └─> Return risk_results
  │
  ├─> [AGENT 2] AnalysisAgent.analyze()
  │   │
  │   ├─> NewsFetcher.fetch()
  │   ├─> For each headline:
  │   │   ├─> Analyze sentiment
  │   │   ├─> Map to tickers
  │   │   └─> Score confidence
  │   │
  │   └─> Return news_results
  │
  ├─> [AGENT 3] SummaryAgent.generate()
  │   │
  │   ├─> Aggregate risk_results + news_results
  │   ├─> Identify top movers
  │   ├─> Format summary text
  │   │
  │   └─> Return summary_results
  │
  ├─> DataLoader.save_results()
  │
END
```

## File Dependencies

```
main.py
  │
  ├─ imports agents/
  │   ├─ portfolio_agent.py
  │   ├─ analysis_agent.py
  │   └─ summary_agent.py
  │
  └─ imports tools/
      ├─ data_loader.py
      ├─ price_fetcher.py
      └─ news_fetcher.py

portfolio_agent.py
  └─ uses PriceFetcher

analysis_agent.py
  └─ uses NewsFetcher

summary_agent.py
  └─ uses results from other agents

data_loader.py
  ├─ reads portfolio.json
  └─ writes monitoring_results.json

price_fetcher.py
  └─ calls Yahoo Finance API

news_fetcher.py
  └─ fetches from Yahoo Finance (yfinance)
```

## Data Structures

### Portfolio Input
```python
[
  {
    "ticker": "AAPL",
    "shares": 50,
    "cost_basis": 150.00
  }
]
```

### Risk Scan Output
```python
{
  "timestamp": "2025-12-02T14:30:00",
  "total_value": 345000.00,
  "holdings": [
    {
      "ticker": "AAPL",
      "current_price": 195.50,
      "day_change_pct": -3.1,
      "trend": "Bearish",
      "concentration_pct": 42.0
    }
  ],
  "risk_alerts": ["NVDA dropped 3.1%..."],
  "concentration_alerts": ["Portfolio is 58% tech..."]
}
```

### News Analysis Output
```python
{
  "timestamp": "2025-12-02T14:30:00",
  "total_headlines": 7,
  "analyses": [
    {
      "headline": "Apple delays launch",
      "sentiment": "Bearish",
      "related_tickers": ["AAPL"],
      "confidence_score": 3
    }
  ]
}
```

### Summary Output
```python
{
  "timestamp": "2025-12-02T14:30:00",
  "summary_text": "Portfolio Summary — Dec 2\n...",
  "portfolio_metrics": {...},
  "risk_summary": {...},
  "news_summary": {...}
}
```

## Module Interaction Matrix

```
                DataLoader  PriceFetcher  NewsFetcher
main.py              ✓            ✓            ✓
portfolio_agent      -            ✓            -
analysis_agent       -            -            ✓
summary_agent        -            -            -
```

## Command Line Interface

```
python main.py
  ├─ (no args)      → Run complete cycle
  ├─ --risk-only    → Run PortfolioAgent only
  ├─ --news-only    → Run AnalysisAgent only
  └─ --help         → Show usage

Environment Variables:
  PORTFOLIO_FILE → Override portfolio file path
  NEWS_FILE      → Override news file path
```

## Testing Strategy

```
test_system.py
  │
  ├─ Test DataLoader
  │   └─ Load config
  │
  ├─ Test PriceFetcher
  │   └─ Fetch AAPL price
  │
  ├─ Test PortfolioAgent
  │   └─ Scan test portfolio
  │
  ├─ Test AnalysisAgent
  │   └─ Analyze test headlines
  │
  └─ Test SummaryAgent
      └─ Generate summary
```

## Deployment Flow

```
Local Development
  │
  ├─ python main.py
  │
  └─ python test_system.py

AgentCore Deployment
  │
  ├─ agentcore deploy --config agentcore_config.json
  │
  ├─ Runs every 15 minutes (cron: */15 * * * *)
  │
  └─ Outputs to monitoring_results.json
```

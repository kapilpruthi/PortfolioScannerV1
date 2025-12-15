# System Architecture

## Overview

The Stock Portfolio Monitor is a modular multi-agent system with clean separation between tools and agents. The orchestrator coordinates all components for AgentCore deployment.

```
┌─────────────────────────────────────────────────────────────┐
│                    Main Orchestrator                         │
│                   (Coordinates all agents)                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │              TOOLS LAYER                │
        ├─────────────────────────────────────────┤
        │  • DataLoader (portfolio.json)          │
        │  • PriceFetcher (Yahoo Finance API)     │
        │  • NewsFetcher (headlines from yfinance)│
        └─────────────────────────────────────────┘
                              │
        ┌─────────────────────┴─────────────────────┐
        │                                           │
        ▼                                           ▼
┌──────────────────┐                    ┌──────────────────┐
│ PortfolioAgent   │                    │ AnalysisAgent    │
├──────────────────┤                    ├──────────────────┤
│ Uses:            │                    │ Uses:            │
│ • PriceFetcher   │                    │ • NewsFetcher    │
│                  │                    │                  │
│ Calculates:      │                    │ Analyzes:        │
│ • Day change %   │                    │ • Sentiment      │
│ • Volatility     │                    │ • Impact score   │
│ • EMA/SMA trend  │                    │ • Ticker mapping │
│ • Concentration  │                    │ • Confidence     │
│ • Risk alerts    │                    │                  │
└──────────────────┘                    └──────────────────┘
        │                                           │
        │                                           │
        └─────────────────────┬─────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ OptimizationAgent│
                    ├──────────────────┤
                    │ Identifies:      │
                    │ • Tax loss opps  │
                    │ • Underperformers│
                    │ • Dust positions │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  SummaryAgent    │
                    ├──────────────────┤
                    │ Aggregates:      │
                    │ • Risk data      │
                    │ • News data      │
                    │                  │
                    │ Generates:       │
                    │ • Top movers     │
                    │ • Risk summary   │
                    │ • Opportunities  │
                    │ • Plain-English  │
                    └──────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │         Output (via DataLoader)         │
        ├─────────────────────────────────────────┤
        │  • monitoring_results.json              │
        │  • Email/Slack notifications            │
        │  • Dashboard data                       │
        └─────────────────────────────────────────┘
```

## Agent Details

### Agent 1: Portfolio Risk Scanner

**Purpose**: Analyze portfolio holdings for risk metrics and concentration

**Inputs**:
- `portfolio.json` - Holdings with ticker, shares, cost_basis
- Yahoo Finance API - Historical price data

**Processing**:
1. Fetch 1-month and 1-week price history for each holding
2. Calculate metrics:
   - Current price and position value
   - Day change percentage
   - 1-week volatility (std dev of returns)
   - 1-month volatility
   - Trend direction (EMA vs SMA)
   - Unrealized P&L
3. Detect highest daily moves in 1-month period
4. Calculate portfolio concentration by position
5. Detect sector concentration (tech-heavy portfolios)

**Outputs**:
```json
{
  "total_value": 345000,
  "holdings": [
    {
      "ticker": "AAPL",
      "current_price": 195.50,
      "day_change_pct": -3.1,
      "week_volatility": 2.3,
      "month_volatility": 1.8,
      "trend": "Bearish",
      "concentration_pct": 42.0
    }
  ],
  "risk_alerts": [
    "NVDA dropped 3.1% today — highest daily move in 1 month"
  ],
  "concentration_alerts": [
    "Your portfolio is 58% in tech — consider diversification"
  ]
}
```

### Agent 2: News Impact Analyzer

**Purpose**: Process news headlines and assess impact on portfolio

**Inputs**:
- Yahoo Finance API (via yfinance) - Real-time news
- Portfolio tickers - Context for relevance

**Processing**:
1. Parse each headline
2. Sentiment analysis (rule-based or LLM)
   - Detect bearish/bullish keywords
   - Assess tone and context
3. Ticker detection
   - Direct mentions (e.g., "AAPL")
   - Company name mapping (e.g., "Apple" → AAPL)
4. Impact assessment
   - Upside/downside potential
   - Confidence score (1-5)
   - Time horizon (immediate/short/long-term)

**Outputs**:
```json
{
  "total_headlines": 7,
  "high_impact_count": 2,
  "analyses": [
    {
      "headline": "Apple delays M3 Mac launch",
      "sentiment": "Bearish",
      "related_tickers": ["AAPL"],
      "confidence_score": 3,
      "analysis": "Bearish impact on AAPL (Score: 3)"
    }
  ]
}
```

### Agent 3: Portfolio Optimization Agent

**Purpose**: Identify opportunities for tax loss harvesting and portfolio cleanup

**Inputs**:
- Risk scan results (Holdings with P&L data)

**Processing**:
1. Filter holdings with unrealized losses < 0
2. Calculate estimated tax savings (assuming 25% rate)
3. Identify underperformers (Loss > 5% or Bearish trend)
4. Identify low-impact holdings (< 1% allocation)

**Outputs**:
```json
{
  "tax_loss_candidates": [
    {
      "ticker": "INTC",
      "unrealized_pnl": -1000.0,
      "estimated_tax_savings": 250.0
    }
  ],
  "underperformers": [...],
  "low_impact_holdings": [...]
}
```

### Agent 4: Daily Summary Generator

**Purpose**: Synthesize insights into actionable dashboard

**Inputs**:
- Risk scan results (from Agent 1)
- News analysis (from Agent 2)
- Optimization results (from Agent 3)

**Processing**:
1. Calculate portfolio-level metrics
   - Total value and daily P&L
   - Weighted average daily move
2. Identify top movers (by absolute change)
3. Prioritize risks (top 3 most critical)
4. Detect opportunities
   - Bullish trends with positive momentum
   - Dips in otherwise strong stocks
5. Format as plain-English summary

**Outputs**:
```
Portfolio Summary — Dec 2

Total Value: $345,000
Daily Move: -1.3%
Unrealized P&L: +$12,450

Top Movers: TSLA -4.1%, META +2.3%, NVDA +1.8%

Risks: Tech-heavy allocation (61%), NVDA volatility spike

Opportunities: AMZN near support, MSFT trending up

News Impact: 2 high-impact headlines detected
```

## Data Flow

1. **Initialization** (every 15 min via AgentCore)
   - Load portfolio from JSON
   - Fetch news headlines from Yahoo Finance

2. **Agent 1 Execution**
   - Parallel API calls to Yahoo Finance
   - Calculate all risk metrics
   - Generate alerts

3. **Agent 2 Execution** (parallel with Agent 1)
   - Process news headlines
   - Sentiment and impact analysis
   - Ticker mapping

4. **Agent 3 & 4 Execution**
   - Run Optimization Agent on risk results
   - Run Summary Agent (aggregating all data)

5. **Output & Alerting**
   - Save to `monitoring_results.json`
   - Trigger alerts if conditions met
   - Update dashboard (if configured)

## Technology Stack

- **Language**: Python 3.8+
- **Data Source**: Yahoo Finance (yfinance)
- **Data Processing**: pandas, numpy
- **Deployment**: AgentCore
- **Alerting**: Email, Slack (configurable)
- **Optional**: OpenAI/Anthropic for LLM-powered news analysis

## Scalability Considerations

- **Rate Limiting**: Yahoo Finance has limits (~2000 requests/hour)
- **Caching**: Consider caching price data for 5-15 minutes
- **Parallel Processing**: Fetch multiple tickers concurrently
- **Error Handling**: Graceful degradation if API fails
- **Data Storage**: Archive historical results for trend analysis

## Security

- **API Keys**: Store in environment variables, never commit
- **Portfolio Data**: Sensitive - ensure proper access controls
- **Output Files**: May contain PII - secure appropriately
- **Network**: Use HTTPS for all external API calls

## Future Enhancements

1. **LLM Integration**: Replace rule-based news analysis with GPT-4
2. **Technical Indicators**: Add RSI, MACD, Bollinger Bands
3. **Backtesting**: Historical performance simulation
4. **Web Dashboard**: Real-time visualization
5. **Multi-Asset**: Support options, crypto, bonds
6. **Portfolio Optimization**: Suggest rebalancing strategies (Partially implemented)
7. **Tax Loss Harvesting**: Identify opportunities (Implemented)
8. **Correlation Analysis**: Detect portfolio diversification gaps

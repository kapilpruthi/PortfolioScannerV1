# Project Structure

## Directory Layout

```
PortfolioScanner/
├── main.py                      # Main orchestrator (entry point)
│
├── agents/                      # Agent modules
│   ├── __init__.py
│   ├── portfolio_agent.py       # Agent 1: Portfolio Risk Scanner
│   ├── analysis_agent.py        # Agent 2: News Impact Analyzer
│   ├── optimization_agent.py    # Agent 3: Portfolio Optimization
│   └── summary_agent.py         # Agent 4: Daily Summary Generator
│
├── tools/                       # Tool modules
│   ├── __init__.py
│   ├── data_loader.py           # Portfolio/config file loader
│   ├── price_fetcher.py         # Yahoo Finance price fetcher
│   └── news_fetcher.py          # News headline fetcher
│
├── portfolio.json               # Portfolio holdings (JSON format)
│
├── agentcore_config.json        # AgentCore deployment config
├── requirements.txt             # Python dependencies
│
├── test_system.py               # Component test script
│
├── README.md                    # Main documentation
├── QUICKSTART.md                # Quick start guide
├── ARCHITECTURE.md              # System architecture details
├── DEPLOYMENT.md                # Deployment guide
├── PROJECT_SUMMARY.md           # Project overview
└── PROJECT_STRUCTURE.md         # This file
```

## Module Responsibilities

### Main Orchestrator (`main.py`)
- Entry point for the system
- Initializes all tools and agents
- Coordinates execution flow
- Handles command-line arguments
- Saves final results

**Key Functions:**
- `Orchestrator.run()` - Execute complete monitoring cycle
- `Orchestrator.run_risk_scan_only()` - Run only portfolio scanner
- `Orchestrator.run_news_analysis_only()` - Run only news analyzer

### Tools Layer

#### `tools/data_loader.py`
**Purpose:** Load and save data files

**Key Methods:**
- `load_portfolio()` - Load portfolio from JSON
- `save_results()` - Save monitoring results to JSON
- `load_config()` - Load configuration settings

**Format:**
- JSON format: `portfolio.json`
- Handles numpy types for JSON serialization

#### `tools/price_fetcher.py`
**Purpose:** Fetch stock price data from Yahoo Finance

**Key Methods:**
- `fetch_history(ticker, period)` - Get historical OHLCV data
- `get_current_price(ticker)` - Get latest price
- `get_info(ticker)` - Get stock metadata
- `clear_cache()` - Clear price cache

**Features:**
- Built-in caching for performance
- Error handling for API failures
- Support for multiple time periods (1d, 5d, 1mo, 3mo, 1y)

#### `tools/news_fetcher.py`
**Purpose:** Fetch news headlines from various sources

**Key Methods:**
- `fetch(source)` - Fetch from specified source
- `fetch_from_file()` - Load from JSON file
- `fetch_from_api()` - Fetch from NewsAPI (placeholder)
- `fetch_from_rss()` - Fetch from RSS feed (placeholder)

**Extensible:**
- Easy to add new news sources
- Supports file, API, and RSS feeds

### Agents Layer

#### `agents/portfolio_agent.py`
**Purpose:** Analyze portfolio for risk metrics

**Key Methods:**
- `scan(portfolio)` - Run complete risk scan
- `analyze_holding(holding)` - Analyze single position
- `calculate_concentration_risk()` - Check portfolio concentration
- `generate_risk_alerts()` - Create plain-English alerts

**Calculates:**
- Day change percentage
- 1-week and 1-month volatility
- EMA/SMA trend direction
- Position concentration
- Unrealized P&L

**Outputs:**
- Risk alerts (volatility spikes, large moves)
- Concentration alerts (position size, sector exposure)
- Detailed holding metrics

#### `agents/analysis_agent.py`
**Purpose:** Analyze news headlines for market impact

**Key Methods:**
- `analyze(source)` - Run complete news analysis
- `analyze_headline(headline, source)` - Analyze single headline
- `_generate_analysis()` - Format analysis text

**Analyzes:**
- Sentiment (Bearish/Bullish/Neutral)
- Related tickers
- Impact direction (upside/downside)
- Confidence score (1-5)

**Features:**
- Rule-based sentiment analysis
- Company name to ticker mapping
- Portfolio-aware (only analyzes relevant news)

#### `agents/optimization_agent.py`
**Purpose:** Identify tax loss harvesting and cleanup opportunities

**Key Methods:**
- `analyze(holdings)` - Run optimization analysis

**Features:**
- Detects tax loss candidates
- Flags underperforming assets
- Identifies low-impact positions

#### `agents/summary_agent.py`
**Purpose:** Generate daily portfolio summary

**Key Methods:**
- `generate(risk_data, news_data)` - Create complete summary
- `generate_text_summary()` - Plain-English summary
- `generate_detailed_report()` - JSON report

**Aggregates:**
- Portfolio value and P&L
- Top movers
- Risk alerts
- Opportunities
- News impact

**Output Format:**
- Human-readable text summary
- Structured JSON report

## Data Flow

```
1. main.py starts
   ↓
2. Initialize tools (DataLoader, PriceFetcher, NewsFetcher)
   ↓
3. Load portfolio via DataLoader
   ↓
4. Initialize agents with tools
   ↓
5. PortfolioAgent.scan()
   ├─ Uses PriceFetcher to get prices
   └─ Returns risk analysis
   ↓
6. AnalysisAgent.analyze()
   ├─ Uses NewsFetcher to get headlines
   └─ Returns news analysis
   ↓
7. OptimizationAgent.analyze()
   └─ Integration of optimization insights
   ↓
8. SummaryAgent.generate()
   ├─ Combines risk + news + optimization data
   └─ Returns formatted summary
   ↓
9. DataLoader.save_results()
   └─ Saves to monitoring_results.json
```

## Configuration Files

### `portfolio.json`
```json
[
  {
    "ticker": "AAPL",
    "shares": 50,
    "cost_basis": 150.00
  }
]
```

### `news_headlines.json`
```json
[
  {
    "headline": "Apple announces new product",
    "source": "TechCrunch"
  }
]
```

### `agentcore_config.json`
- Deployment configuration for AgentCore
- Schedule: Every 15 minutes
- Environment variables
- Input/output file paths

## Output Files

### `monitoring_results.json`
Complete results from all agents:
```json
{
  "risk_scan": { ... },
  "news_analysis": { ... },
  "daily_summary": { ... }
}
```

## Usage Examples

### Run Complete System
```bash
python main.py
```

### Run Individual Agents
```bash
python main.py --risk-only
python main.py --news-only
```

### Test Components
```bash
python test_system.py
```

### Custom Portfolio File
```bash
PORTFOLIO_FILE=my_portfolio.json python main.py
```

## Extension Points

### Add New Tool
1. Create file in `tools/` directory
2. Implement tool class
3. Add to `tools/__init__.py`
4. Use in agents or orchestrator

### Add New Agent
1. Create file in `agents/` directory
2. Implement agent class with required methods
3. Add to `agents/__init__.py`
4. Integrate in `main.py` orchestrator

### Add New Data Source
1. Extend `NewsFetcher` or `PriceFetcher`
2. Add new fetch method
3. Update configuration

### Add LLM Integration
1. See `llm_news_analyzer.py` for example
2. Replace rule-based analysis in `AnalysisAgent`
3. Add API key configuration

## Testing

### Component Tests
```bash
python test_system.py
```

Tests each component independently:
- DataLoader
- PriceFetcher
- PortfolioAgent
- AnalysisAgent
- SummaryAgent

### Integration Test
```bash
python main.py
```

Runs complete system end-to-end.

## Deployment

### Local Development
```bash
python main.py
```

### AgentCore Production
```bash
agentcore deploy --config agentcore_config.json
```

See `DEPLOYMENT.md` for detailed instructions.

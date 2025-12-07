# Testing Guide

Complete guide to understanding the codebase through testing.

## Quick Start

```bash
# Test all tools
python test_tools.py

# Test all agents
python test_agents.py

# Test complete system
python test_system.py

# Run the actual system
python main.py
```

## Test Files Overview

### 1. `test_tools.py` - Tool Testing

Tests the three data access tools:

**DataLoader Tests:**
- Loading portfolio from JSON
- Loading configuration
- Saving results
- Error handling

**PriceFetcher Tests:**
- Fetching current prices
- Fetching historical data (5d, 1mo)
- Fetching stock info
- Cache functionality

**NewsFetcher Tests:**
- Loading headlines from file
- Generic fetch method
- Error handling
- Custom headlines

**Integration Tests:**
- Tools working together
- Matching news to portfolio
- Complete data flow

### 2. `test_agents.py` - Agent Testing

Tests the three business logic agents:

**PortfolioAgent Tests:**
- Analyzing single holdings
- Technical indicators (EMA, SMA)
- Volatility calculations
- Full portfolio scan
- Concentration risk

**AnalysisAgent Tests:**
- Single headline analysis
- Sentiment detection
- Ticker detection
- Full news analysis
- Confidence scoring

**SummaryAgent Tests:**
- Text summary generation
- Detailed JSON reports
- Component understanding
- Handling missing data
- Full generation

**Pipeline Tests:**
- Complete workflow
- Agent coordination
- Data flow
- Result saving

### 3. `test_system.py` - System Testing

Quick component verification:
- All tools working
- All agents working
- Basic integration

## Understanding Through Testing

### Tool Layer (Data Access)

```python
# DataLoader - File I/O
loader = DataLoader('portfolio.json')
portfolio = loader.load_portfolio()  # Load holdings
config = loader.load_config()        # Load settings
loader.save_results(data)            # Save output

# PriceFetcher - Yahoo Finance
fetcher = PriceFetcher()
price = fetcher.get_current_price('AAPL')     # Current price
hist = fetcher.fetch_history('AAPL', '1mo')  # Historical data
info = fetcher.get_info('AAPL')              # Stock metadata

# NewsFetcher - Headlines
news = NewsFetcher()
headlines = news.fetch(source='yfinance', tickers=['AAPL', 'MSFT'])  # Real-time news
```

### Agent Layer (Business Logic)

```python
# PortfolioAgent - Risk Analysis
agent = PortfolioAgent(price_fetcher)
results = agent.scan(portfolio)
# Returns: holdings, risk_alerts, concentration_alerts

# AnalysisAgent - News Impact
agent = AnalysisAgent(news_fetcher, tickers)
results = agent.analyze(source='file')
# Returns: analyses, sentiment counts, high_impact_news

# SummaryAgent - Dashboard
agent = SummaryAgent()
results = agent.generate(risk_data, news_data)
# Returns: summary_text, portfolio_metrics, risk_summary
```

## Test Output Examples

### Tool Test Output

```
TEST 1: DataLoader
✓ Loaded 7 holdings
✓ Config keys: ['risk_thresholds', 'news_sources', 'alert_channels']
✓ Saved and verified 3 keys

TEST 2: PriceFetcher
✓ AAPL current price: $286.19
✓ Fetched 5 days of data
✓ Daily volatility: 1.34%

TEST 3: NewsFetcher
✓ Loaded 7 headlines
✓ First headline: 'Apple delays M3 Mac launch to Q2 2025'
```

### Agent Test Output

```
TEST 1: PortfolioAgent
✓ Analysis complete for AAPL
  Current Price: $286.19
  Day Change: +1.09%
  Trend: Bullish
  Week Volatility: 0.60%

TEST 2: AnalysisAgent
✓ Analysis complete
  Sentiment: Bullish
  Related Tickers: ['AAPL']
  Confidence Score: 4/5

TEST 3: SummaryAgent
Portfolio Summary — Dec 02
Total Value: $43,384
Daily Move: +0.7%
Top Movers: AAPL +1.1%, MSFT +0.7%
```

## Learning Path

### Beginner: Start with Tools

1. Run `python test_tools.py`
2. Read the output carefully
3. Open `tools/data_loader.py` and follow along
4. Open `tools/price_fetcher.py` and see how it works
5. Open `tools/news_fetcher.py` and understand the flow

### Intermediate: Understand Agents

1. Run `python test_agents.py`
2. See how agents use tools
3. Open `agents/portfolio_agent.py` and trace the logic
4. Open `agents/analysis_agent.py` and see sentiment analysis
5. Open `agents/summary_agent.py` and see aggregation

### Advanced: Complete System

1. Run `python main.py`
2. Open `main.py` and see orchestration
3. Trace the complete data flow
4. Modify portfolio and see changes
5. Add custom features

## Key Concepts Demonstrated

### 1. Separation of Concerns

**Tools** handle data access:
- No business logic
- Just fetch/load/save
- Reusable across agents

**Agents** handle business logic:
- Use tools for data
- Implement algorithms
- Generate insights

### 2. Dependency Injection

Agents receive tools as parameters:
```python
agent = PortfolioAgent(price_fetcher)  # Inject dependency
```

Benefits:
- Easy to test (mock tools)
- Flexible (swap implementations)
- Clear dependencies

### 3. Data Flow

```
DataLoader → Portfolio Data
                ↓
PriceFetcher → PortfolioAgent → Risk Results
                                      ↓
NewsFetcher → AnalysisAgent → News Results
                                      ↓
                              SummaryAgent → Final Summary
                                      ↓
DataLoader → Save Results
```

### 4. Error Handling

All components handle errors gracefully:
- Missing files → Use defaults
- API failures → Return None
- Invalid data → Skip and continue

### 5. Caching

PriceFetcher caches API calls:
```python
# First call - hits API
hist1 = fetcher.fetch_history('AAPL', '5d')

# Second call - uses cache
hist2 = fetcher.fetch_history('AAPL', '5d')
```

## Debugging Tips

### Tool Issues

```bash
# Test individual tool
python -c "from tools import DataLoader; print(DataLoader('portfolio.json').load_portfolio())"

# Check file exists
ls -la portfolio.json

# Validate JSON
python -m json.tool portfolio.json
```

### Agent Issues

```bash
# Test with minimal data
python test_agents.py

# Run with debug output
python -u main.py

# Check specific agent
python main.py --risk-only
```

### Integration Issues

```bash
# Full system test
python test_system.py

# Check all components
python test_tools.py && python test_agents.py

# Verify output
cat monitoring_results.json | python -m json.tool
```

## Modifying Tests

### Add New Tool Test

Edit `test_tools.py`:
```python
def test_my_new_tool():
    """Test MyNewTool functionality."""
    print("Testing MyNewTool...")
    tool = MyNewTool()
    result = tool.do_something()
    print(f"✓ Result: {result}")
```

### Add New Agent Test

Edit `test_agents.py`:
```python
def test_my_new_agent():
    """Test MyNewAgent functionality."""
    print("Testing MyNewAgent...")
    agent = MyNewAgent(some_tool)
    result = agent.process()
    print(f"✓ Result: {result}")
```

## Common Test Patterns

### Setup-Execute-Verify

```python
# Setup
tool = SomeTool()
data = load_test_data()

# Execute
result = tool.process(data)

# Verify
assert result is not None
print(f"✓ Test passed: {result}")
```

### Mock External Dependencies

```python
class MockPriceFetcher:
    def get_current_price(self, ticker):
        return 100.0  # Mock price

# Use in tests
agent = PortfolioAgent(MockPriceFetcher())
```

### Test Error Conditions

```python
# Test with invalid data
result = tool.process(None)
assert result == expected_default

# Test with missing file
result = loader.load('nonexistent.json')
assert result == []
```

## Performance Testing

```bash
# Time complete system
time python main.py

# Time individual components
time python test_tools.py
time python test_agents.py

# Profile code
python -m cProfile -s cumtime main.py
```

## Next Steps

1. **Run all tests** to understand the system
2. **Read the code** alongside test output
3. **Modify tests** to experiment
4. **Add new tests** for new features
5. **Use tests** to verify changes

## Resources

- `tools/` - Tool implementations
- `agents/` - Agent implementations
- `main.py` - Orchestrator
- `PROJECT_STRUCTURE.md` - Code organization
- `ARCHITECTURE.md` - System design

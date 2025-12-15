# Changelog

## Version 2.1.0 - Portfolio Optimization (2025-12-14)

### New Features

**Added:**
- **Portfolio Optimization Agent**: New agent `agents/optimization_agent.py`
  - Tax Loss Harvesting: Identifies positions to sell to offset gains
  - Underperformer Detection: Flags assets with >5% loss or bearish trend
  - Low Impact Analysis: Finds "dust" positions (<1% allocation)
- **Dashboard Upgrade**: New "Portfolio Optimization" section in web UI
- **Integration**: `OptimizationAgent` added to main orchestrator pipeline

## Version 2.0.0 - Modular Architecture (2025-12-02)

### Major Restructuring

**Added:**
- Modular architecture with separate `agents/` and `tools/` directories
- `main.py` - New orchestrator entry point
- `agents/portfolio_agent.py` - Portfolio risk scanner agent
- `agents/analysis_agent.py` - News impact analyzer agent
- `agents/summary_agent.py` - Daily summary generator agent
- `tools/data_loader.py` - Portfolio and config file loader
- `tools/price_fetcher.py` - Yahoo Finance price fetcher
- `tools/news_fetcher.py` - News headline fetcher
- `test_system.py` - Component testing script
- Comprehensive documentation:
  - `INDEX.md` - Documentation index
  - `GETTING_STARTED.md` - Complete setup guide
  - `PROJECT_STRUCTURE.md` - Detailed structure documentation
  - `STRUCTURE_DIAGRAM.md` - Visual architecture diagrams

**Changed:**
- Refactored monolithic code into modular components
- Updated `agentcore_config.json` to use `main.py` as entry point
- Enhanced `README.md` with new structure information
- Updated `ARCHITECTURE.md` with modular design
- Improved `QUICKSTART.md` with new commands

**Removed:**
- `stock_monitor.py` - Replaced by modular architecture
- `OVERVIEW.md` - Empty file removed

**Benefits:**
- ✅ Clean separation of concerns (tools vs agents)
- ✅ Easier to test individual components
- ✅ Simpler to extend with new agents or tools
- ✅ Better code organization and maintainability
- ✅ Can run individual agents independently
- ✅ Reusable tools across different agents

### Migration Guide

**Old way (v1.0.0):**
```bash
python stock_monitor.py
```

**New way (v2.0.0):**
```bash
python main.py              # Run complete system
python main.py --risk-only  # Run only risk scanner
python main.py --news-only  # Run only news analyzer
python test_system.py       # Test all components
```

### File Structure Comparison

**Before (v1.0.0):**
```
.
├── stock_monitor.py (monolithic, ~500 lines)
├── portfolio.json
├── news_headlines.json
└── requirements.txt
```

**After (v2.0.0):**
```
.
├── main.py (orchestrator, ~150 lines)
├── agents/
│   ├── portfolio_agent.py (~208 lines)
│   ├── analysis_agent.py (~157 lines)
│   └── summary_agent.py (~131 lines)
├── tools/
│   ├── data_loader.py (~122 lines)
│   ├── price_fetcher.py (~65 lines)
│   └── news_fetcher.py (~103 lines)
├── portfolio.json
├── news_headlines.json
└── requirements.txt
```

### Code Metrics

- **Total Lines of Code:** ~950 lines (modular) vs ~500 lines (monolithic)
- **Number of Modules:** 7 (3 agents + 3 tools + 1 orchestrator)
- **Test Coverage:** Component-level testing added
- **Documentation:** 10+ comprehensive documentation files

### Breaking Changes

None - The system is backward compatible with existing `portfolio.json` and `news_headlines.json` files.

### Upgrade Instructions

1. No changes needed to your data files
2. Replace `python stock_monitor.py` with `python main.py`
3. Update any automation scripts to use new entry point
4. Update `agentcore_config.json` if deploying (already done)

---

## Version 1.0.0 - Initial Release

### Features

- Portfolio risk scanning
- News impact analysis
- Daily summary generation
- Yahoo Finance integration
- AgentCore deployment support

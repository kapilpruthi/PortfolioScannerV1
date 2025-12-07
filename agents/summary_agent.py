"""Daily Summary Generation Agent."""

from typing import Dict, Any
from datetime import datetime


class SummaryAgent:
    """Agent responsible for generating daily portfolio summaries."""
    
    def __init__(self):
        """Initialize summary agent."""
        pass
    
    def generate_text_summary(self, risk_data: Dict[str, Any],
                             news_data: Dict[str, Any]) -> str:
        """
        Generate plain-English daily summary.
        
        Args:
            risk_data: Results from PortfolioAgent
            news_data: Results from AnalysisAgent
        
        Returns:
            Formatted text summary
        """
        date_str = datetime.now().strftime("%b %d")
        
        # Portfolio overview
        total_value = risk_data.get('total_value', 0)
        total_pnl = risk_data.get('total_unrealized_pnl', 0)
        holdings = risk_data.get('holdings', [])
        
        if not holdings:
            return "No portfolio data available for summary."
        
        # Calculate daily move
        daily_move_pct = sum(h['day_change_pct'] * h.get('concentration_pct', 0) / 100
                            for h in holdings)
        
        # Top movers
        sorted_holdings = sorted(holdings, key=lambda x: abs(x['day_change_pct']), reverse=True)
        top_movers = sorted_holdings[:3] if len(sorted_holdings) >= 3 else sorted_holdings
        movers_str = ', '.join([f"{h['ticker']} {h['day_change_pct']:+.1f}%" for h in top_movers])
        
        # Risks
        risk_alerts = risk_data.get('risk_alerts', [])
        concentration_alerts = risk_data.get('concentration_alerts', [])
        all_risks = risk_alerts + concentration_alerts
        risks_str = '; '.join(all_risks[:3]) if all_risks else "No significant risks detected"
        
        # Opportunities
        opportunities = []
        for h in holdings:
            if h['trend'] == 'Bullish' and h['day_change_pct'] > 1:
                opportunities.append(f"{h['ticker']} trending up")
            elif h['day_change_pct'] < -2 and h['trend'] == 'Bullish':
                opportunities.append(f"{h['ticker']} near support")
        
        opps_str = ', '.join(opportunities[:3]) if opportunities else "Monitor for entry points"
        
        # News sentiment
        news_summary = ""
        if news_data and news_data.get('total_headlines', 0) > 0:
            high_impact = news_data.get('high_impact_count', 0)
            if high_impact > 0:
                news_summary = f"\n\nNews Impact: {high_impact} high-impact headlines detected"
        
        summary = f"""
Portfolio Summary — {date_str}

Total Value: ${total_value:,.0f}
Daily Move: {daily_move_pct:+.1f}%
Unrealized P&L: ${total_pnl:+,.0f}

Top Movers: {movers_str}

Risks: {risks_str}

Opportunities: {opps_str}{news_summary}
"""
        return summary.strip()
    
    def generate_detailed_report(self, risk_data: Dict[str, Any],
                                news_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate detailed JSON report.
        
        Args:
            risk_data: Results from PortfolioAgent
            news_data: Results from AnalysisAgent
        
        Returns:
            Complete report dictionary
        """
        return {
            'timestamp': datetime.now().isoformat(),
            'summary_text': self.generate_text_summary(risk_data, news_data),
            'portfolio_metrics': {
                'total_value': risk_data.get('total_value'),
                'total_pnl': risk_data.get('total_unrealized_pnl'),
                'holdings_count': len(risk_data.get('holdings', []))
            },
            'risk_summary': {
                'risk_alerts': risk_data.get('risk_alerts', []),
                'concentration_alerts': risk_data.get('concentration_alerts', [])
            },
            'news_summary': {
                'total_headlines': news_data.get('total_headlines', 0) if news_data else 0,
                'high_impact': news_data.get('high_impact_news', []) if news_data else []
            }
        }
    
    def generate(self, risk_data: Dict[str, Any],
                news_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run summary generation.
        
        Args:
            risk_data: Results from PortfolioAgent
            news_data: Results from AnalysisAgent
        
        Returns:
            Complete summary results
        """
        print("[Summary Agent] Generating daily summary...")
        
        detailed_report = self.generate_detailed_report(risk_data, news_data)
        
        print("✓ Summary generated")
        
        return detailed_report

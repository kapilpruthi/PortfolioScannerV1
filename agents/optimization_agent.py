"""Portfolio Optimization Agent."""

from typing import List, Dict, Any

class OptimizationAgent:
    """Agent responsible for identifying portfolio optimization opportunities."""
    
    def __init__(self, high_impact_threshold: float = 0.01, loss_threshold_pct: float = -0.05):
        """
        Initialize optimization agent.
        
        Args:
            high_impact_threshold: Min % allocation to be considered 'impactful' (default 1%)
            loss_threshold_pct: Threshold to flag 'significant' underperformance (default -5%)
        """
        self.high_impact_threshold = high_impact_threshold
        self.loss_threshold_pct = loss_threshold_pct
    
    def analyze(self, holdings: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze holdings for optimization opportunities.
        
        Args:
            holdings: List of holding dictionaries with P&L data
            
        Returns:
            Dictionary containing categorized opportunities
        """
        print("[Optimization Agent] Analyzing portfolio opportunities...")
        
        if not holdings:
            return {
                'tax_loss_candidates': [],
                'underperformers': [],
                'low_impact_holdings': [],
                'counts': {
                    'tax_loss': 0,
                    'underperformers': 0,
                    'low_impact': 0
                }
            }
            
        total_value = sum(h['position_value'] for h in holdings)
        
        tax_loss_candidates = []
        underperformers = []
        low_impact_holdings = []
        
        for holding in holdings:
            ticker = holding['ticker']
            unrealized_pnl = holding.get('unrealized_pnl', 0.0)
            unrealized_pnl_pct = holding.get('unrealized_pnl_pct', 0.0)
            position_value = holding.get('position_value', 0.0)
            trend = holding.get('trend', 'Neutral')
            
            # 1. Tax Loss Harvesting Candidates (Any position with a loss)
            if unrealized_pnl < 0:
                tax_loss_candidates.append({
                    'ticker': ticker,
                    'unrealized_pnl': unrealized_pnl,
                    'unrealized_pnl_pct': unrealized_pnl_pct,
                    'position_value': position_value,
                    'shares': holding.get('shares', 0),
                    'estimated_tax_savings': abs(unrealized_pnl) * 0.25  # Est. 25% tax rate
                })
            
            # 2. Underperformers (Significant loss OR Bearish trend)
            # Flag if loss > threshold (e.g. -5%) OR if trend is Bearish
            if unrealized_pnl_pct <= (self.loss_threshold_pct * 100) or trend == 'Bearish':
                reason = []
                if unrealized_pnl_pct <= (self.loss_threshold_pct * 100):
                    reason.append(f"High Loss ({unrealized_pnl_pct:.2f}%)")
                if trend == 'Bearish':
                    reason.append("Bearish Trend")
                
                underperformers.append({
                    'ticker': ticker,
                    'unrealized_pnl_pct': unrealized_pnl_pct,
                    'trend': trend,
                    'reason': ", ".join(reason)
                })
            
            # 3. Low Impact Holdings (Small positions)
            allocation_pct = (position_value / total_value) if total_value > 0 else 0
            if allocation_pct < self.high_impact_threshold:
                low_impact_holdings.append({
                    'ticker': ticker,
                    'position_value': position_value,
                    'allocation_pct': allocation_pct * 100
                })
        
        # Sort results for better presentation
        tax_loss_candidates.sort(key=lambda x: x['unrealized_pnl']) # Biggest losses first
        underperformers.sort(key=lambda x: x['unrealized_pnl_pct']) # Worst performance first
        low_impact_holdings.sort(key=lambda x: x['allocation_pct']) # Smallest first
        
        results = {
            'tax_loss_candidates': tax_loss_candidates,
            'underperformers': underperformers,
            'low_impact_holdings': low_impact_holdings,
            'counts': {
                'tax_loss': len(tax_loss_candidates),
                'underperformers': len(underperformers),
                'low_impact': len(low_impact_holdings)
            }
        }
        
        print(f"✓ Found {len(tax_loss_candidates)} tax loss candidates")
        print(f"✓ Found {len(underperformers)} underperformers")
        print(f"✓ Found {len(low_impact_holdings)} low impact holdings")
        
        return results

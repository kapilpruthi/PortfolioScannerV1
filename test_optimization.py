"""Test Optimization Agent."""

import unittest
from agents.optimization_agent import OptimizationAgent

class TestOptimizationAgent(unittest.TestCase):
    def setUp(self):
        self.agent = OptimizationAgent()
        self.holdings = [
            # Profitable, large position
            {
                'ticker': 'AAPL',
                'position_value': 10000.0,
                'unrealized_pnl': 2000.0,
                'unrealized_pnl_pct': 25.0,
                'trend': 'Bullish'
            },
            # Loss, tax harvest candidate
            {
                'ticker': 'INTC',
                'position_value': 5000.0,
                'unrealized_pnl': -1000.0,
                'unrealized_pnl_pct': -16.6,
                'trend': 'Bearish'
            },
            # Small "dust" position
            {
                'ticker': 'DUST',
                'position_value': 50.0,
                'unrealized_pnl': 5.0,
                'unrealized_pnl_pct': 10.0,
                'trend': 'Neutral'
            }
        ]
        
    def test_tax_loss_identification(self):
        results = self.agent.analyze(self.holdings)
        candidates = results['tax_loss_candidates']
        
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]['ticker'], 'INTC')
        self.assertEqual(candidates[0]['estimated_tax_savings'], 250.0) # 1000 * 0.25
        
    def test_underperformer_identification(self):
        results = self.agent.analyze(self.holdings)
        underperformers = results['underperformers']
        
        # INTC is both > 5% loss and Bearish
        self.assertTrue(any(u['ticker'] == 'INTC' for u in underperformers))
        
    def test_low_impact_identification(self):
        results = self.agent.analyze(self.holdings)
        low_impact = results['low_impact_holdings']
        
        self.assertEqual(len(low_impact), 1)
        self.assertEqual(low_impact[0]['ticker'], 'DUST')

    def test_empty_portfolio(self):
        results = self.agent.analyze([])
        self.assertEqual(results['counts']['tax_loss'], 0)

if __name__ == '__main__':
    unittest.main()

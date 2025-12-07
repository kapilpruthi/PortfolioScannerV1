"""Data loading tool for portfolio and configuration files."""

import json
import os
from typing import List, Dict, Any


class DataLoader:
    """Loads portfolio and configuration data from JSON files."""
    
    def __init__(self, portfolio_file: str = "portfolio.json"):
        """
        Initialize data loader.
        
        Args:
            portfolio_file: Path to portfolio JSON file
        """
        self.portfolio_file = portfolio_file
    
    def load_portfolio(self) -> List[Dict[str, Any]]:
        """
        Load portfolio from JSON file.
        Falls back to portfolio.example.json if portfolio.json doesn't exist.
        
        Returns:
            List of holdings with 'ticker', 'shares', 'cost_basis'
        """
        # Try the specified file first
        if os.path.exists(self.portfolio_file):
            try:
                with open(self.portfolio_file, 'r') as f:
                    data = json.load(f)
                print(f"✓ Loaded portfolio from {self.portfolio_file}")
                return data
            except Exception as e:
                print(f"Error loading {self.portfolio_file}: {e}")
        
        # Fall back to example file
        example_file = 'portfolio.example.json'
        if os.path.exists(example_file):
            try:
                with open(example_file, 'r') as f:
                    data = json.load(f)
                print(f"✓ Loaded example portfolio from {example_file}")
                print("  💡 Tip: Copy portfolio.example.json to portfolio.json and add your holdings")
                return data
            except Exception as e:
                print(f"Error loading {example_file}: {e}")
        
        # Last resort: use hardcoded example
        print(f"⚠ No portfolio files found. Using built-in example.")
        print("  💡 Tip: Create portfolio.json with your holdings")
        return self._get_example_portfolio()
    
    def _get_example_portfolio(self) -> List[Dict[str, Any]]:
        """Return example portfolio for testing."""
        return [
            {'ticker': 'AAPL', 'shares': 50, 'cost_basis': 150.00},
            {'ticker': 'GOOGL', 'shares': 30, 'cost_basis': 120.00},
            {'ticker': 'MSFT', 'shares': 40, 'cost_basis': 300.00},
            {'ticker': 'NVDA', 'shares': 25, 'cost_basis': 400.00},
            {'ticker': 'TSLA', 'shares': 20, 'cost_basis': 200.00}
        ]
    
    def save_results(self, results: Dict[str, Any], output_file: str = "monitoring_results.json"):
        """
        Save monitoring results to JSON file.
        
        Args:
            results: Results dictionary to save
            output_file: Output file path
        """
        try:
            # Convert numpy types to native Python types
            def convert_types(obj):
                import numpy as np
                if isinstance(obj, dict):
                    return {k: convert_types(v) for k, v in obj.items()}
                elif isinstance(obj, list):
                    return [convert_types(item) for item in obj]
                elif isinstance(obj, (np.integer, np.floating)):
                    return obj.item()
                elif isinstance(obj, np.bool_):
                    return bool(obj)
                elif isinstance(obj, np.ndarray):
                    return obj.tolist()
                return obj
            
            converted_results = convert_types(results)
            
            with open(output_file, 'w') as f:
                json.dump(converted_results, f, indent=2)
            print(f"✓ Results saved to {output_file}")
        except Exception as e:
            print(f"Error saving results: {e}")
    
    def load_config(self, config_file: str = "config.json") -> Dict[str, Any]:
        """
        Load configuration from JSON file.
        
        Args:
            config_file: Path to config file
        
        Returns:
            Configuration dictionary
        """
        if not os.path.exists(config_file):
            return self._get_default_config()
        
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading config: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Return default configuration."""
        return {
            'risk_thresholds': {
                'daily_drop': -0.05,
                'volatility_spike': 1.5,
                'concentration': 0.40
            },
            'news_sources': ['file'],
            'alert_channels': ['console']
        }

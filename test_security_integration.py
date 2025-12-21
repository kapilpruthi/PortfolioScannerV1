#!/usr/bin/env python3
"""
Test Security Supervisor Integration
Tests the security supervisor functionality with the portfolio monitoring system.
"""

import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.security_supervisor import SecuritySupervisor


def test_security_supervisor():
    """Test basic security supervisor functionality."""
    print("=" * 60)
    print("Security Supervisor Integration Test")
    print("=" * 60)
    
    # Initialize security supervisor
    supervisor = SecuritySupervisor()
    print("✓ Security supervisor initialized")
    
    # Test 1: API Rate Limiting
    print("\n1. Testing API Rate Limiting...")
    for i in range(3):
        result = supervisor.validate_api_call(
            "TestAgent", "yahoo_finance", {"ticker": "AAPL", "test": i}
        )
        print(f"   API call {i+1}: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Test 2: File Access Validation
    print("\n2. Testing File Access Validation...")
    test_files = [
        ("portfolio.json", "READ"),
        ("secret.key", "READ"),
        ("malicious.exe", "WRITE"),
        ("data.csv", "READ")
    ]
    
    for file_path, operation in test_files:
        result = supervisor.validate_file_access("TestAgent", file_path, operation)
        print(f"   {operation} {file_path}: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Test 3: Data Export Validation
    print("\n3. Testing Data Export Validation...")
    
    # Test normal data
    normal_data = {"portfolio": "AAPL", "value": 1000}
    result = supervisor.validate_data_export("TestAgent", normal_data, "output.json")
    print(f"   Normal data export: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Test data with PII
    pii_data = {"name": "John Doe", "ssn": "123-45-6789", "email": "john@example.com"}
    result = supervisor.validate_data_export("TestAgent", pii_data, "output.json")
    print(f"   PII data export: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Test large data
    large_data = {"data": "x" * 2000000}  # 2MB of data
    result = supervisor.validate_data_export("TestAgent", large_data, "output.json")
    print(f"   Large data export: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Test 4: Inter-Agent Communication
    print("\n4. Testing Inter-Agent Communication...")
    
    # Normal message
    normal_msg = {"action": "get_prices", "tickers": ["AAPL", "GOOGL"]}
    result = supervisor.monitor_agent_communication("Agent1", "Agent2", normal_msg)
    print(f"   Normal message: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Malicious message
    malicious_msg = {"action": "rm -rf /", "command": "system('del /f *')"}
    result = supervisor.monitor_agent_communication("Agent1", "Agent2", malicious_msg)
    print(f"   Malicious message: {'✓ Allowed' if result else '✗ Blocked'}")
    
    # Test 5: Security Report
    print("\n5. Generating Security Report...")
    report = supervisor.get_security_report()
    
    print(f"   Session ID: {report['session_id']}")
    print(f"   Security Status: {report['security_status']}")
    print(f"   Total Events: {report['total_events']}")
    print(f"   Events by Severity: {report['events_by_severity']}")
    print(f"   API Calls Tracked: {report['api_calls_tracked']}")
    print(f"   File Accesses: {report['file_accesses']}")
    
    print("\n   Recommendations:")
    for rec in report['recommendations']:
        print(f"     • {rec}")
    
    print("\n" + "=" * 60)
    print("Security Supervisor Test Complete")
    print("=" * 60)
    
    return report


def test_portfolio_integration():
    """Test security supervisor with actual portfolio system."""
    print("\n" + "=" * 60)
    print("Portfolio System Integration Test")
    print("=" * 60)
    
    try:
        from main import Orchestrator
        
        # Test with security enabled
        print("\nTesting with security enabled...")
        orchestrator = Orchestrator(enable_security=True)
        print("✓ Orchestrator initialized with security")
        
        # Test security features
        print("\nRunning security tests...")
        security_report = orchestrator.run_security_test()
        print(f"✓ Security test completed - Status: {security_report.get('security_status', 'Unknown')}")
        
        # Test without security
        print("\nTesting without security...")
        orchestrator_no_sec = Orchestrator(enable_security=False)
        print("✓ Orchestrator initialized without security")
        
        return True
        
    except Exception as e:
        print(f"✗ Integration test failed: {e}")
        return False


if __name__ == "__main__":
    # Run basic security supervisor tests
    test_security_supervisor()
    
    # Run portfolio integration tests
    test_portfolio_integration()
    
    print("\n🔒 All security tests completed!")

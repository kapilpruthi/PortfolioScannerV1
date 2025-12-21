# Security Supervisor Guide

## Overview

The Security Supervisor is a meta-agent that monitors and validates all activities of other agents in the portfolio monitoring system. It provides comprehensive security controls to protect sensitive financial data and prevent malicious activities.

## Features

### 1. API Rate Limiting
- **Purpose**: Prevent excessive API calls that could hit rate limits or incur costs
- **Default Limit**: 60 calls per minute
- **Monitoring**: Tracks all API calls by agent, endpoint, and timestamp
- **Action**: Blocks calls that exceed the rate limit

### 2. File Access Control
- **Purpose**: Restrict access to sensitive files and prevent unauthorized operations
- **Allowed Extensions**: `.json`, `.csv`, `.md`, `.txt`, `.log`
- **Sensitive File Detection**: Flags files containing 'password', 'secret', 'key', 'token', 'credential'
- **Operations**: Validates READ, WRITE, DELETE operations

### 3. Data Export Monitoring
- **Purpose**: Prevent data leakage and ensure compliance
- **Size Limit**: 1MB maximum export size
- **PII Detection**: Scans for SSN, credit card numbers, email addresses
- **Destination Validation**: Blocks exports to suspicious domains

### 4. Inter-Agent Communication Auditing
- **Purpose**: Monitor agent-to-agent messages for malicious content
- **Command Injection Detection**: Blocks dangerous system commands
- **Message Logging**: Audits all inter-agent communications

### 5. Security Event Logging
- **Severity Levels**: LOW, MEDIUM, HIGH, CRITICAL
- **Audit Trail**: Comprehensive logging of all security events
- **Alert Thresholds**: Configurable thresholds for different severity levels
- **Retention**: 30-day default retention for audit logs

## Configuration

### Security Config File: `security_config.json`

```json
{
  "max_api_calls_per_minute": 60,
  "max_portfolio_access_per_hour": 10,
  "allowed_file_extensions": [".json", ".csv", ".md", ".txt", ".log"],
  "blocked_domains": ["malicious.com", "phishing.net"],
  "max_data_export_size": 1048576,
  "alert_thresholds": {
    "HIGH": 5,
    "CRITICAL": 1
  },
  "audit_retention_days": 30,
  "enable_pii_detection": true,
  "enable_command_injection_detection": true,
  "log_level": "INFO"
}
```

### Customization Options

- **Rate Limits**: Adjust API call limits based on your needs
- **File Extensions**: Add/remove allowed file types
- **Alert Thresholds**: Configure when to trigger security alerts
- **PII Patterns**: Customize what constitutes personally identifiable information
- **Blocked Domains**: Add suspicious domains to block list

## Usage

### Basic Usage

```python
from agents import SecuritySupervisor

# Initialize with default config
supervisor = SecuritySupervisor()

# Initialize with custom config
supervisor = SecuritySupervisor("custom_security_config.json")
```

### Integration with Agents

```python
# Portfolio Agent with security
portfolio_agent = PortfolioAgent(price_fetcher, security_supervisor)

# Analysis Agent with security
analysis_agent = AnalysisAgent(news_fetcher, tickers, security_supervisor)
```

### Running with Security

```bash
# Full system with security (default)
python main.py

# Run without security
python main.py --no-security

# Test security features
python main.py --security-test

# Test security integration
python test_security_integration.py
```

## Security Events

### Event Types

1. **API_CALL_APPROVED** (LOW): Normal API call allowed
2. **FILE_ACCESS_APPROVED** (LOW): Normal file access allowed
3. **RATE_LIMIT_EXCEEDED** (HIGH): API rate limit exceeded
4. **BLOCKED_FILE_ACCESS** (MEDIUM): File access blocked due to extension
5. **SENSITIVE_FILE_ACCESS** (HIGH): Access to sensitive file detected
6. **DATA_EXPORT_BLOCKED** (HIGH): Data export blocked (size/PII)
7. **PII_EXPORT_DETECTED** (CRITICAL): PII detected in export
8. **MALICIOUS_COMMAND_BLOCKED** (CRITICAL): Malicious command blocked

### Security Report

The security supervisor generates comprehensive reports including:

- Session information and duration
- Event counts by severity
- Recent critical events
- API call statistics
- File access patterns
- Security recommendations

## Best Practices

### 1. Regular Monitoring
- Review security reports after each run
- Monitor for unusual patterns in API calls or file access
- Check for repeated security violations

### 2. Configuration Management
- Regularly review and update security configuration
- Adjust rate limits based on actual usage patterns
- Update blocked domains list as needed

### 3. Incident Response
- Investigate all HIGH and CRITICAL security events
- Review audit logs for suspicious activities
- Update security policies based on findings

### 4. Compliance
- Maintain audit logs for regulatory requirements
- Ensure PII detection covers all relevant data types
- Regular security assessments and updates

## Troubleshooting

### Common Issues

1. **API Calls Blocked**
   - Check rate limit configuration
   - Review API call patterns
   - Consider increasing limits if legitimate

2. **File Access Denied**
   - Verify file extension is allowed
   - Check if file contains sensitive keywords
   - Update allowed extensions if needed

3. **Data Export Blocked**
   - Check export size limits
   - Scan for PII in data
   - Verify destination is not blocked

### Debug Mode

Enable debug logging for detailed security event information:

```python
supervisor = SecuritySupervisor()
supervisor.config["log_level"] = "DEBUG"
```

## Security Metrics

The system tracks key security metrics:

- **API Call Rate**: Calls per minute by agent
- **File Access Frequency**: File operations by type
- **Export Volume**: Data export sizes and frequencies
- **Violation Rate**: Security policy violations over time
- **Response Time**: Security validation performance

## Integration Examples

### Custom Security Policies

```python
# Custom PII detection
def custom_pii_detector(data_str):
    # Add custom PII patterns
    custom_patterns = [r'\b\d{4}-\d{4}-\d{4}-\d{4}\b']  # Credit card
    # Implementation here
    
# Custom file validation
def custom_file_validator(file_path, operation):
    # Add custom file validation logic
    # Implementation here
```

### Security Alerts Integration

```python
def send_security_alert(severity, message):
    """Send security alerts to external systems."""
    if severity == "CRITICAL":
        # Send to Slack, email, etc.
        pass
```

## Compliance Features

### Financial Regulations
- **SOX Compliance**: Audit trail for financial data access
- **GDPR**: PII detection and data protection
- **SEC**: Investment data security requirements

### Audit Trail
- Complete logging of all agent activities
- Tamper-evident audit logs
- Configurable retention periods
- Export capabilities for compliance reporting

---

For more information, see the main project documentation or contact the development team.

"""
Security Supervisor Agent
Monitors and validates all agent activities for security compliance.
"""

import os
import json
import hashlib
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import logging
import numpy as np


@dataclass
class SecurityEvent:
    """Represents a security event or violation."""
    timestamp: str
    agent: str
    action: str
    severity: str  # LOW, MEDIUM, HIGH, CRITICAL
    description: str
    data: Dict[str, Any]
    resolved: bool = False


class SecuritySupervisor:
    """
    Security Supervisor Agent that monitors all agent activities.
    
    Responsibilities:
    - Monitor data access patterns
    - Validate API calls and rate limits
    - Check for data exfiltration attempts
    - Audit agent communications
    - Enforce security policies
    - Generate security alerts
    """
    
    def __init__(self, config_file: str = "security_config.json"):
        """Initialize security supervisor."""
        self.config_file = config_file
        self.config = self._load_config()
        self.events = []
        self.session_id = self._generate_session_id()
        self.start_time = datetime.now()
        
        # Security metrics
        self.api_calls = {}
        self.data_access_log = []
        self.file_access_log = []
        
        # Setup logging
        self._setup_logging()
        
        self.log_event("SYSTEM", "SUPERVISOR_START", "LOW", 
                      "Security supervisor initialized")
    
    def _load_config(self) -> Dict[str, Any]:
        """Load security configuration."""
        default_config = {
            "max_api_calls_per_minute": 60,
            "max_portfolio_access_per_hour": 10,
            "allowed_file_extensions": [".json", ".csv", ".md"],
            "blocked_domains": ["malicious.com", "phishing.net"],
            "max_data_export_size": 1024 * 1024,  # 1MB
            "alert_thresholds": {
                "HIGH": 5,
                "CRITICAL": 1
            },
            "audit_retention_days": 30
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    user_config = json.load(f)
                default_config.update(user_config)
            except Exception as e:
                self.log_event("SYSTEM", "CONFIG_ERROR", "MEDIUM", 
                              f"Error loading config: {e}")
        
        return default_config
    
    def _convert_numpy_types(self, obj):
        """Convert numpy types to native Python types for JSON serialization."""
        if isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            return float(obj)
        elif isinstance(obj, np.bool_):
            return bool(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, dict):
            return {key: self._convert_numpy_types(value) for key, value in obj.items()}
        elif isinstance(obj, list):
            return [self._convert_numpy_types(item) for item in obj]
        else:
            return obj
    
    def _setup_logging(self):
        """Setup security audit logging."""
        logging.basicConfig(
            filename='security_audit.log',
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger('SecuritySupervisor')
    
    def _generate_session_id(self) -> str:
        """Generate unique session ID."""
        return hashlib.md5(f"{time.time()}".encode()).hexdigest()[:8]
    
    def log_event(self, agent: str, action: str, severity: str, 
                  description: str, data: Dict[str, Any] = None):
        """Log a security event."""
        event = SecurityEvent(
            timestamp=datetime.now().isoformat(),
            agent=agent,
            action=action,
            severity=severity,
            description=description,
            data=data or {}
        )
        
        self.events.append(event)
        self.logger.info(f"{severity} - {agent} - {action} - {description}")
        
        # Check for alert thresholds
        self._check_alert_thresholds()
    
    def validate_api_call(self, agent: str, api_endpoint: str, 
                         parameters: Dict[str, Any] = None) -> bool:
        """
        Validate API call before execution.
        
        Returns:
            bool: True if call is allowed, False otherwise
        """
        current_time = datetime.now()
        minute_key = current_time.strftime("%Y-%m-%d %H:%M")
        
        # Track API calls per minute
        if minute_key not in self.api_calls:
            self.api_calls[minute_key] = []
        
        self.api_calls[minute_key].append({
            'agent': agent,
            'endpoint': api_endpoint,
            'timestamp': current_time.isoformat(),
            'parameters': parameters or {}
        })
        
        # Check rate limits
        calls_this_minute = len(self.api_calls[minute_key])
        if calls_this_minute > self.config["max_api_calls_per_minute"]:
            self.log_event(agent, "RATE_LIMIT_EXCEEDED", "HIGH",
                          f"Exceeded API rate limit: {calls_this_minute} calls/min",
                          {"endpoint": api_endpoint, "limit": self.config["max_api_calls_per_minute"]})
            return False
        
        # Check for suspicious patterns
        if self._detect_suspicious_api_pattern(agent, api_endpoint):
            return False
        
        self.log_event(agent, "API_CALL_APPROVED", "LOW",
                      f"API call approved: {api_endpoint}")
        return True
    
    def validate_file_access(self, agent: str, file_path: str, 
                           operation: str) -> bool:
        """
        Validate file access operations.
        
        Args:
            agent: Name of the agent requesting access
            file_path: Path to the file
            operation: READ, WRITE, DELETE
        
        Returns:
            bool: True if access is allowed
        """
        # Check file extension
        file_ext = os.path.splitext(file_path)[1].lower()
        if file_ext not in self.config["allowed_file_extensions"]:
            self.log_event(agent, "BLOCKED_FILE_ACCESS", "MEDIUM",
                          f"Blocked access to file with extension: {file_ext}",
                          {"file": file_path, "operation": operation})
            return False
        
        # Check for sensitive files
        sensitive_patterns = ['password', 'secret', 'key', 'token', 'credential']
        if any(pattern in file_path.lower() for pattern in sensitive_patterns):
            self.log_event(agent, "SENSITIVE_FILE_ACCESS", "HIGH",
                          f"Access to sensitive file: {file_path}",
                          {"operation": operation})
            # Allow but log for audit
        
        # Log file access
        self.file_access_log.append({
            'agent': agent,
            'file': file_path,
            'operation': operation,
            'timestamp': datetime.now().isoformat()
        })
        
        self.log_event(agent, "FILE_ACCESS_APPROVED", "LOW",
                      f"File access approved: {operation} {file_path}")
        return True
    
    def validate_data_export(self, agent: str, data: Any, 
                           destination: str) -> bool:
        """
        Validate data export operations.
        
        Args:
            agent: Agent attempting to export data
            data: Data being exported
            destination: Export destination (file, API, etc.)
        
        Returns:
            bool: True if export is allowed
        """
        # Calculate data size
        try:
            # Convert numpy types to native Python types for JSON serialization
            if isinstance(data, (dict, list)):
                converted_data = self._convert_numpy_types(data)
                data_str = json.dumps(converted_data)
            else:
                data_str = str(data)
        except (TypeError, ValueError) as e:
            # Fallback to string representation if JSON serialization fails
            data_str = str(data)
        data_size = len(data_str.encode('utf-8'))
        
        # Check size limits
        if data_size > self.config["max_data_export_size"]:
            self.log_event(agent, "DATA_EXPORT_BLOCKED", "HIGH",
                          f"Data export blocked - size limit exceeded: {data_size} bytes",
                          {"destination": destination, "limit": self.config["max_data_export_size"]})
            return False
        
        # Check for PII in data
        if self._contains_pii(data_str):
            self.log_event(agent, "PII_EXPORT_DETECTED", "CRITICAL",
                          f"Potential PII detected in export to {destination}")
            return False
        
        # Check destination
        if self._is_blocked_destination(destination):
            self.log_event(agent, "BLOCKED_DESTINATION", "HIGH",
                          f"Export to blocked destination: {destination}")
            return False
        
        self.log_event(agent, "DATA_EXPORT_APPROVED", "MEDIUM",
                      f"Data export approved to {destination}",
                      {"size_bytes": data_size})
        return True
    
    def monitor_agent_communication(self, from_agent: str, to_agent: str, 
                                  message: Dict[str, Any]) -> bool:
        """
        Monitor inter-agent communications.
        
        Returns:
            bool: True if communication is allowed
        """
        # Check for command injection
        if self._contains_malicious_commands(message):
            self.log_event(from_agent, "MALICIOUS_COMMAND_BLOCKED", "CRITICAL",
                          f"Blocked malicious command in communication to {to_agent}")
            return False
        
        # Log communication
        self.log_event(from_agent, "AGENT_COMMUNICATION", "LOW",
                      f"Communication to {to_agent}",
                      {"message_type": type(message).__name__})
        return True
    
    def _detect_suspicious_api_pattern(self, agent: str, endpoint: str) -> bool:
        """Detect suspicious API call patterns."""
        # Check for rapid successive calls to same endpoint
        recent_calls = []
        cutoff_time = datetime.now() - timedelta(seconds=10)
        
        for minute_key, calls in self.api_calls.items():
            for call in calls:
                call_time = datetime.fromisoformat(call['timestamp'])
                if (call_time > cutoff_time and 
                    call['agent'] == agent and 
                    call['endpoint'] == endpoint):
                    recent_calls.append(call)
        
        if len(recent_calls) > 5:  # More than 5 calls in 10 seconds
            self.log_event(agent, "SUSPICIOUS_API_PATTERN", "MEDIUM",
                          f"Rapid API calls detected: {len(recent_calls)} calls to {endpoint}")
            return True
        
        return False
    
    def _contains_pii(self, data_str: str) -> bool:
        """Check if data contains potential PII."""
        pii_patterns = [
            r'\b\d{3}-\d{2}-\d{4}\b',  # SSN
            r'\b\d{16}\b',  # Credit card
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',  # Email
        ]
        
        import re
        for pattern in pii_patterns:
            if re.search(pattern, data_str):
                return True
        return False
    
    def _contains_malicious_commands(self, message: Dict[str, Any]) -> bool:
        """Check for malicious commands in messages."""
        malicious_keywords = [
            'rm -rf', 'del /f', 'format c:', 'DROP TABLE',
            'eval(', 'exec(', 'system(', '__import__'
        ]
        
        message_str = json.dumps(message).lower()
        return any(keyword.lower() in message_str for keyword in malicious_keywords)
    
    def _is_blocked_destination(self, destination: str) -> bool:
        """Check if destination is blocked."""
        for blocked_domain in self.config["blocked_domains"]:
            if blocked_domain in destination.lower():
                return True
        return False
    
    def _check_alert_thresholds(self):
        """Check if alert thresholds are exceeded."""
        recent_events = [e for e in self.events 
                        if datetime.fromisoformat(e.timestamp) > 
                        datetime.now() - timedelta(hours=1)]
        
        for severity, threshold in self.config["alert_thresholds"].items():
            count = len([e for e in recent_events if e.severity == severity])
            if count >= threshold:
                self._trigger_alert(severity, count, threshold)
    
    def _trigger_alert(self, severity: str, count: int, threshold: int):
        """Trigger security alert."""
        alert_message = f"SECURITY ALERT: {count} {severity} events in last hour (threshold: {threshold})"
        self.logger.critical(alert_message)
        
        # In production, this could send emails, Slack notifications, etc.
        print(f"🚨 {alert_message}")
    
    def get_security_report(self) -> Dict[str, Any]:
        """Generate comprehensive security report."""
        current_time = datetime.now()
        session_duration = (current_time - self.start_time).total_seconds()
        
        # Count events by severity
        event_counts = {}
        for event in self.events:
            severity = event.severity
            event_counts[severity] = event_counts.get(severity, 0) + 1
        
        # Recent high-severity events
        recent_critical = [e for e in self.events 
                          if e.severity in ['HIGH', 'CRITICAL'] and
                          datetime.fromisoformat(e.timestamp) > 
                          current_time - timedelta(hours=24)]
        
        return {
            'session_id': self.session_id,
            'session_duration_seconds': session_duration,
            'total_events': len(self.events),
            'events_by_severity': event_counts,
            'recent_critical_events': len(recent_critical),
            'api_calls_tracked': sum(len(calls) for calls in self.api_calls.values()),
            'file_accesses': len(self.file_access_log),
            'security_status': 'SECURE' if len(recent_critical) == 0 else 'ALERT',
            'recommendations': self._generate_recommendations()
        }
    
    def _generate_recommendations(self) -> List[str]:
        """Generate security recommendations."""
        recommendations = []
        
        # Check for high API usage
        total_api_calls = sum(len(calls) for calls in self.api_calls.values())
        if total_api_calls > 100:
            recommendations.append("Consider implementing API call caching to reduce external requests")
        
        # Check for file access patterns
        if len(self.file_access_log) > 50:
            recommendations.append("High file access detected - review file access patterns")
        
        # Check event severity distribution
        high_severity_events = len([e for e in self.events if e.severity in ['HIGH', 'CRITICAL']])
        if high_severity_events > 5:
            recommendations.append("Multiple high-severity events detected - review security policies")
        
        if not recommendations:
            recommendations.append("Security posture looks good - continue monitoring")
        
        return recommendations
    
    def cleanup_old_events(self):
        """Clean up old events based on retention policy."""
        cutoff_date = datetime.now() - timedelta(days=self.config["audit_retention_days"])
        
        original_count = len(self.events)
        self.events = [e for e in self.events 
                      if datetime.fromisoformat(e.timestamp) > cutoff_date]
        
        cleaned_count = original_count - len(self.events)
        if cleaned_count > 0:
            self.log_event("SYSTEM", "CLEANUP", "LOW",
                          f"Cleaned up {cleaned_count} old events")
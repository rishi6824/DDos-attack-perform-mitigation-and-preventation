import time
import smtplib
from email.mime.text import MIMEText
from src.utils.logger import get_logger

logger = get_logger(__name__)

class AlertSystem:
    def __init__(self, config=None):
        self.config = config or {}
        self.alerts_sent = 0
        self.alert_history = []
        
    def send_alert(self, alert_type, severity, message, details=None):
        """Send an alert"""
        alert = {
            'timestamp': time.time(),
            'type': alert_type,
            'severity': severity,
            'message': message,
            'details': details or {}
        }
        
        self.alert_history.append(alert)
        self.alerts_sent += 1
        
        # Log alert
        log_level = 'WARNING' if severity in ['MEDIUM', 'HIGH'] else 'INFO'
        logger_method = getattr(logger, log_level.lower())
        logger_method(f"ALERT [{severity}] {alert_type}: {message}")
        
        # Send email alert if configured (simulated)
        if self.config.get('email_alerts') and severity in ['HIGH', 'CRITICAL']:
            self._send_email_alert(alert)
        
        return alert
    
    def _send_email_alert(self, alert):
        """Send email alert (simulated)"""
        # This is a simulation - real implementation would use SMTP
        logger.info(f"SIMULATION: Would send email alert for {alert['type']}")
    
    def get_recent_alerts(self, hours=24):
        """Get recent alerts"""
        cutoff = time.time() - (hours * 3600)
        return [alert for alert in self.alert_history if alert['timestamp'] > cutoff]
    
    def get_alert_stats(self):
        """Get alert statistics"""
        current_time = time.time()
        recent_alerts_1h = self.get_recent_alerts(1)
        recent_alerts_24h = self.get_recent_alerts(24)
        
        severity_counts = {}
        for alert in recent_alerts_24h:
            severity = alert['severity']
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
        
        return {
            'total_alerts_sent': self.alerts_sent,
            'alerts_1h': len(recent_alerts_1h),
            'alerts_24h': len(recent_alerts_24h),
            'severity_breakdown': severity_counts
        }

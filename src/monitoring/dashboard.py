import time
import threading
from collections import deque
from src.utils.logger import get_logger

logger = get_logger(__name__)

class MonitoringDashboard:
    def __init__(self, update_interval=2):
        self.update_interval = update_interval
        self.is_running = False
        self.metrics_history = {
            'packet_rates': deque(maxlen=100),
            'attack_detections': deque(maxlen=50),
            'mitigation_actions': deque(maxlen=50)
        }
        self.current_stats = {}
        
    def start(self):
        """Start the monitoring dashboard"""
        if self.is_running:
            return
            
        self.is_running = True
        logger.info("Monitoring dashboard started")
        
        def display_loop():
            while self.is_running:
                self._display_stats()
                time.sleep(self.update_interval)
        
        display_thread = threading.Thread(target=display_loop)
        display_thread.daemon = True
        display_thread.start()
    
    def stop(self):
        """Stop the dashboard"""
        self.is_running = False
        logger.info("Monitoring dashboard stopped")
    
    def update_metrics(self, metrics):
        """Update dashboard metrics"""
        self.current_stats.update(metrics)
        
        # Store historical data
        if 'packet_rate' in metrics:
            self.metrics_history['packet_rates'].append({
                'timestamp': time.time(),
                'rate': metrics['packet_rate']
            })
    
    def add_attack_detection(self, attack_type, severity, source_ip=None):
        """Add attack detection to dashboard"""
        detection = {
            'timestamp': time.time(),
            'type': attack_type,
            'severity': severity,
            'source_ip': source_ip
        }
        
        self.metrics_history['attack_detections'].append(detection)
        logger.warning(f"Attack detected on dashboard: {attack_type} from {source_ip}")
    
    def add_mitigation_action(self, action_type, target, reason):
        """Add mitigation action to dashboard"""
        action = {
            'timestamp': time.time(),
            'action': action_type,
            'target': target,
            'reason': reason
        }
        
        self.metrics_history['mitigation_actions'].append(action)
        logger.info(f"Mitigation action: {action_type} on {target}")
    
    def _display_stats(self):
        """Display current statistics (simulated dashboard)"""
        if not self.current_stats:
            return
            
        print("\n" + "="*60)
        print("DDoS MONITORING DASHBOARD")
        print("="*60)
        
        # Display packet rates
        if 'traffic_summary' in self.current_stats:
            summary = self.current_stats['traffic_summary']
            print("\nTRAFFIC RATES (packets/second):")
            for proto, stats in summary.items():
                print(f"  {proto.upper():6}: {stats['rate_1s']:6.1f} (1s) | {stats['rate_10s']:6.1f} (10s) | {stats['rate_60s']:6.1f} (60s)")
        
        # Display recent attacks
        recent_attacks = [
            d for d in self.metrics_history['attack_detections']
            if time.time() - d['timestamp'] < 300  # Last 5 minutes
        ]
        
        if recent_attacks:
            print(f"\nRECENT ATTACKS ({len(recent_attacks)} in last 5 minutes):")
            for attack in recent_attacks[-5:]:  # Last 5 attacks
                time_str = time.strftime('%H:%M:%S', time.localtime(attack['timestamp']))
                print(f"  {time_str} - {attack['type']} ({attack['severity']})")
        
        # Display mitigation actions
        recent_actions = [
            a for a in self.metrics_history['mitigation_actions']
            if time.time() - a['timestamp'] < 300
        ]
        
        if recent_actions:
            print(f"\nRECENT MITIGATIONS ({len(recent_actions)}):")
            for action in recent_actions[-5:]:
                time_str = time.strftime('%H:%M:%S', time.localtime(action['timestamp']))
                print(f"  {time_str} - {action['action']}: {action['target']}")
        
        print("="*60)
#!/usr/bin/env python3
"""
Basic DDoS Lab Demo
WARNING: For educational purposes only
"""

import time
import threading
from src.attack_simulation import SYNFlood, HTTPFlood
from src.detection import TrafficAnalyzer, RateLimiter
from src.mitigation import FirewallManager, IPBlacklist
from src.monitoring import MonitoringDashboard, AlertSystem
from src.utils.logger import get_logger

logger = get_logger(__name__)

def basic_attack_demo():
    """Demonstrate basic attack simulation"""
    print("🚀 Starting Basic DDoS Lab Demo")
    print("⚠️  LEGAL WARNING: FOR EDUCATIONAL PURPOSES ONLY")
    print()
    
    # Initialize components
    traffic_analyzer = TrafficAnalyzer()
    firewall = FirewallManager()
    blacklist = IPBlacklist()
    dashboard = MonitoringDashboard()
    alerts = AlertSystem()
    
    # Start monitoring
    traffic_analyzer.start_monitoring()
    dashboard.start()
    
    # Simulate normal traffic first
    print("Simulating normal traffic for 10 seconds...")
    for i in range(10):
        traffic_analyzer.log_packet('syn', '192.168.1.100')
        traffic_analyzer.log_packet('http', '192.168.1.101')
        time.sleep(1)
    
    # Simulate attack
    print("\n🚨 Simulating SYN Flood Attack...")
    syn_attack = SYNFlood("192.168.1.1", 80, duration=15)
    
    def run_attack():
        # Simulate attack traffic
        for i in range(1000):
            if not syn_attack.is_attacking:
                break
            traffic_analyzer.log_packet('syn', f"10.0.0.{i % 255}")
            time.sleep(0.01)
    
    attack_thread = threading.Thread(target=run_attack)
    attack_thread.daemon = True
    attack_thread.start()
    
    # Let attack run for a bit
    time.sleep(10)
    
    # Detect and mitigate
    print("\n🔍 Analyzing traffic for anomalies...")
    anomalies = traffic_analyzer.detect_anomalies()
    
    for anomaly in anomalies:
        print(f"Detected: {anomaly['type']} - Rate: {anomaly['rate']:.1f} pps")
        alerts.send_alert(
            anomaly['type'], 
            anomaly['severity'],
            f"Attack detected with rate {anomaly['rate']:.1f} pps"
        )
    
    # Demonstrate mitigation
    print("\n🛡️  Applying mitigation measures...")
    blacklist.add_ip("10.0.0.1", "Suspicious activity", duration=60)
    firewall.add_rule("Block SYN flood", "syn", "drop", threshold=100)
    
    # Show stats
    print("\n📊 Demonstration Summary:")
    print(f"Firewall rules: {len(firewall.rules)}")
    print(f"IPs in blacklist: {len(blacklist.blacklist)}")
    print(f"Alerts sent: {alerts.alerts_sent}")
    
    # Cleanup
    syn_attack.stop()
    traffic_analyzer.stop_monitoring()
    dashboard.stop()
    
    print("\n✅ Demo completed!")

def start_monitoring_demo():
    """Start monitoring dashboard demo"""
    dashboard = MonitoringDashboard()
    traffic_analyzer = TrafficAnalyzer()
    
    dashboard.start()
    traffic_analyzer.start_monitoring()
    
    # Simulate some traffic
    try:
        while True:
            # Simulate normal traffic with occasional spikes
            for i in range(10):
                traffic_analyzer.log_packet('syn', f"192.168.1.{i}")
                traffic_analyzer.log_packet('http', f"192.168.1.{i}")
            
            # Update dashboard
            summary = traffic_analyzer.get_traffic_summary()
            dashboard.update_metrics({'traffic_summary': summary})
            
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nStopping monitoring demo...")
        dashboard.stop()
        traffic_analyzer.stop_monitoring()

if __name__ == "__main__":
    basic_attack_demo()
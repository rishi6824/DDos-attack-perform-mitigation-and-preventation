#!/usr/bin/env python3
"""
Fixed Basic DDoS Lab Demo
"""

import sys
import os
import time
import threading

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.attack_simulation.syn_flood import SYNFlood
    from src.detection.traffic_analyzer import TrafficAnalyzer
    from src.mitigation.firewall_rules import FirewallManager
    from src.mitigation.ip_blacklist import IPBlacklist
    from src.monitoring.dashboard import MonitoringDashboard
    from src.monitoring.alert_system import AlertSystem
    from src.utils.logger import get_logger
    print("✅ All imports successful!")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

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
    print("Simulating normal traffic for 5 seconds...")
    for i in range(5):
        traffic_analyzer.log_packet('syn', '192.168.1.100')
        traffic_analyzer.log_packet('http', '192.168.1.101')
        print(f"  Normal traffic batch {i+1}/5")
        time.sleep(1)
    
    # Simulate attack
    print("\n🚨 Simulating SYN Flood Attack...")
    syn_attack = SYNFlood("192.168.1.1", 80, duration=10)
    
    def run_attack():
        # Simulate attack traffic
        for i in range(100):
            if not syn_attack.is_attacking:
                break
            traffic_analyzer.log_packet('syn', f"10.0.0.{i % 255}")
            time.sleep(0.1)
    
    attack_thread = threading.Thread(target=run_attack)
    attack_thread.daemon = True
    attack_thread.start()
    
    # Let attack run for a bit
    time.sleep(5)
    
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

if __name__ == "__main__":
    basic_attack_demo()

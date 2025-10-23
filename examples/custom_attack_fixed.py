#!/usr/bin/env python3
"""
Custom Attack Configuration Example - Fixed Version
WARNING: For educational purposes only
"""

import sys
import os
import time
import threading

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.attack_simulation.syn_flood import SYNFlood
    from src.attack_simulation.http_flood import HTTPFlood
    from src.detection.traffic_analyzer import TrafficAnalyzer
    from src.mitigation.ip_blacklist import IPBlacklist
    from src.monitoring.dashboard import MonitoringDashboard
    from src.utils.config_loader import ConfigLoader
    from src.utils.logger import get_logger
    print("✅ All imports successful!")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

logger = get_logger(__name__)

def custom_attack_example():
    """Demonstrate custom attack configuration"""
    print("🔧 Custom Attack Configuration Example")
    print("⚠️  LEGAL WARNING: FOR EDUCATIONAL PURPOSES ONLY")
    print()
    
    # Load custom configuration
    config_loader = ConfigLoader()
    attack_profiles = config_loader.load_config("attack_profiles.yaml")
    
    # Initialize components
    traffic_analyzer = TrafficAnalyzer()
    blacklist = IPBlacklist()
    dashboard = MonitoringDashboard()
    
    # Start monitoring
    traffic_analyzer.start_monitoring()
    dashboard.start()
    
    # Create custom attacks based on configuration
    if 'attack_profiles' in attack_profiles:
        syn_profile = attack_profiles['attack_profiles']['syn_flood']
        http_profile = attack_profiles['attack_profiles']['http_flood']
        
        print("Creating custom attacks from configuration:")
        print(f"SYN Flood: {syn_profile['default_threads']} threads, {syn_profile['packets_per_thread']} packets/thread")
        print(f"HTTP Flood: {http_profile['default_threads']} threads, {http_profile['requests_per_thread']} requests/thread")
        print()
        
        # Create and run custom attacks
        syn_attack = SYNFlood(
            target_ip="192.168.1.1",
            target_port=80,
            duration=syn_profile['duration']
        )
        
        http_attack = HTTPFlood(
            target_url="http://192.168.1.1",
            duration=http_profile['duration']
        )
        
        # Run attacks sequentially
        print("Running custom SYN Flood...")
        syn_thread = threading.Thread(
            target=syn_attack.start,
            args=(syn_profile['default_threads'], syn_profile['packets_per_thread'])
        )
        syn_thread.daemon = True
        syn_thread.start()
        
        # Monitor during SYN flood
        time.sleep(8)
        
        print("Running custom HTTP Flood...")
        http_thread = threading.Thread(
            target=http_attack.start,
            args=(http_profile['default_threads'], http_profile['requests_per_thread'])
        )
        http_thread.daemon = True
        http_thread.start()
        
        # Monitor for a bit
        time.sleep(10)
        
        # Show results
        stats = traffic_analyzer.get_traffic_summary()
        print("\nCustom Attack Results:")
        print(f"SYN packets detected: {stats['syn']['total_packets']}")
        print(f"HTTP requests detected: {stats['http']['total_packets']}")
        
        # Cleanup
        syn_attack.stop()
        http_attack.stop()
        
    else:
        print("❌ Error: Could not load attack profiles from configuration")
    
    traffic_analyzer.stop_monitoring()
    dashboard.stop()
    
    print("\n✅ Custom attack example completed!")

if __name__ == "__main__":
    custom_attack_example()

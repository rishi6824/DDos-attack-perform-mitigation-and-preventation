#!/usr/bin/env python3
"""
Test all fixes and verify the project works
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("🧪 Testing all fixed components...")

def test_component(name, test_code):
    """Test a specific component"""
    try:
        exec(test_code)
        print(f"✅ {name}")
        return True
    except Exception as e:
        print(f"❌ {name}: {e}")
        return False

tests = [
    ("Email imports", "from email.mime.text import MIMEText"),
    ("Alert System", "from src.monitoring.alert_system import AlertSystem; alerts = AlertSystem()"),
    ("Traffic Analyzer", "from src.detection.traffic_analyzer import TrafficAnalyzer; analyzer = TrafficAnalyzer()"),
    ("SYN Flood", "from src.attack_simulation.syn_flood import SYNFlood; attack = SYNFlood('192.168.1.1', 80, 5)"),
    ("Firewall", "from src.mitigation.firewall_rules import FirewallManager; firewall = FirewallManager()"),
    ("Monitoring Dashboard", "from src.monitoring.dashboard import MonitoringDashboard; dashboard = MonitoringDashboard()"),
    ("Logger", "from src.utils.logger import get_logger; logger = get_logger('test')"),
]

all_passed = True
for name, test_code in tests:
    if not test_component(name, test_code):
        all_passed = False

print(f"\n{'🎉 ALL TESTS PASSED!' if all_passed else '❌ SOME TESTS FAILED'}")

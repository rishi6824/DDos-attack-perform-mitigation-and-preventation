#!/usr/bin/env python3
"""
Minimal DDoS Lab Demo - Guaranteed to work
"""

import time
import threading
from collections import defaultdict, deque

print("🚀 Starting Minimal DDoS Lab Demo")
print("⚠️  LEGAL WARNING: FOR EDUCATIONAL PURPOSES ONLY")
print()

class TrafficMonitor:
    def __init__(self):
        self.syn_packets = deque(maxlen=1000)
        self.http_requests = deque(maxlen=1000)
        self.alerts = []
    
    def log_syn(self, source_ip):
        self.syn_packets.append((time.time(), source_ip))
    
    def log_http(self, source_ip):
        self.http_requests.append((time.time(), source_ip))
    
    def analyze_traffic(self):
        current_time = time.time()
        
        # Check SYN flood (last 10 seconds)
        syn_cutoff = current_time - 10
        recent_syn = [ts for ts, ip in self.syn_packets if ts > syn_cutoff]
        syn_rate = len(recent_syn) / 10
        
        if syn_rate > 50:  # Threshold
            return f"SYN Flood detected: {syn_rate:.1f} pps"
        
        # Check HTTP flood
        http_cutoff = current_time - 10
        recent_http = [ts for ts, ip in self.http_requests if ts > http_cutoff]
        http_rate = len(recent_http) / 10
        
        if http_rate > 30:  # Threshold
            return f"HTTP Flood detected: {http_rate:.1f} rps"
        
        return "Normal traffic"

def simulate_normal_traffic(monitor, duration=5):
    print("📈 Simulating normal traffic...")
    for i in range(duration):
        for ip in ["192.168.1.100", "192.168.1.101", "192.168.1.102"]:
            monitor.log_syn(ip)
            monitor.log_http(ip)
        time.sleep(1)
        print(f"  Normal traffic {i+1}/{duration}")

def simulate_syn_flood(monitor, duration=8):
    print("🚨 Simulating SYN Flood...")
    start_time = time.time()
    
    def flood():
        while time.time() - start_time < duration:
            for i in range(20):
                monitor.log_syn(f"10.0.1.{i}")
            time.sleep(0.1)
    
    thread = threading.Thread(target=flood)
    thread.daemon = True
    thread.start()
    
    # Monitor during attack
    for i in range(duration):
        result = monitor.analyze_traffic()
        if "detected" in result:
            print(f"🔍 {result}")
        time.sleep(1)
    
    thread.join()

def main():
    monitor = TrafficMonitor()
    
    # Phase 1: Normal traffic
    simulate_normal_traffic(monitor, 5)
    
    # Phase 2: SYN Flood
    simulate_syn_flood(monitor, 8)
    
    # Results
    print(f"\n📊 Results:")
    print(f"Total SYN packets: {len(monitor.syn_packets)}")
    print(f"Total HTTP requests: {len(monitor.http_requests)}")
    print(f"Alerts generated: {len([a for a in monitor.alerts if 'detected' in a])}")
    
    print("\n✅ Demo completed!")

if __name__ == "__main__":
    main()

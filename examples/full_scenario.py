#!/usr/bin/env python3
"""
Full DDoS Attack Scenario Demonstration
WARNING: For educational purposes only
"""

import time
import threading
from src.attack_simulation import SYNFlood, UDPFlood, HTTPFlood, Slowloris
from src.detection import TrafficAnalyzer, RateLimiter, SignatureDetector
from src.mitigation import FirewallManager, IPBlacklist, LoadBalancer, ChallengeResponse
from src.monitoring import MonitoringDashboard, AlertSystem, MetricsCollector
from src.utils.logger import get_logger

logger = get_logger(__name__)

class FullDDoSScenario:
    def __init__(self):
        self.components = {}
        self.setup_components()
    
    def setup_components(self):
        """Initialize all system components"""
        # Detection components
        self.components['traffic_analyzer'] = TrafficAnalyzer()
        self.components['rate_limiter'] = RateLimiter()
        self.components['signature_detector'] = SignatureDetector()
        
        # Mitigation components  
        self.components['firewall'] = FirewallManager()
        self.components['blacklist'] = IPBlacklist()
        self.components['load_balancer'] = LoadBalancer()
        self.components['challenge_response'] = ChallengeResponse()
        
        # Monitoring components
        self.components['dashboard'] = MonitoringDashboard()
        self.components['alerts'] = AlertSystem()
        self.components['metrics'] = MetricsCollector()
        
        # Attack simulations
        self.components['attacks'] = {}
    
    def run_scenario(self):
        """Run full DDoS scenario"""
        print("🎭 Starting Full DDoS Scenario")
        print("⚠️  LEGAL WARNING: FOR EDUCATIONAL PURPOSES ONLY")
        print()
        
        # Start all monitoring
        self.components['traffic_analyzer'].start_monitoring()
        self.components['metrics'].start_collection()
        self.components['dashboard'].start()
        
        # Phase 1: Normal operation
        print("Phase 1: Normal Traffic (10 seconds)")
        self.simulate_normal_traffic(10)
        
        # Phase 2: SYN Flood
        print("\nPhase 2: SYN Flood Attack (15 seconds)")
        self.simulate_syn_flood(15)
        
        # Phase 3: HTTP Flood  
        print("\nPhase 3: HTTP Flood Attack (15 seconds)")
        self.simulate_http_flood(15)
        
        # Phase 4: Combined Attacks
        print("\nPhase 4: Combined Attacks (20 seconds)")
        self.simulate_combined_attacks(20)
        
        # Phase 5: Recovery
        print("\nPhase 5: Recovery and Analysis (10 seconds)")
        self.recovery_phase(10)
        
        # Final report
        self.generate_report()
        
        # Cleanup
        self.cleanup()
    
    def simulate_normal_traffic(self, duration):
        """Simulate normal network traffic"""
        end_time = time.time() + duration
        
        while time.time() < end_time:
            # Simulate various normal traffic patterns
            for i in range(5):
                source_ip = f"192.168.1.{100 + i}"
                self.components['traffic_analyzer'].log_packet('syn', source_ip)
                self.components['traffic_analyzer'].log_packet('http', source_ip)
            
            time.sleep(1)
    
    def simulate_syn_flood(self, duration):
        """Simulate SYN flood attack"""
        syn_attack = SYNFlood("192.168.1.1", 80, duration)
        self.components['attacks']['syn_flood'] = syn_attack
        
        # Start attack in background
        attack_thread = threading.Thread(target=syn_attack.start)
        attack_thread.daemon = True
        attack_thread.start()
        
        # Monitor and respond
        self.monitor_and_mitigate(duration)
    
    def simulate_http_flood(self, duration):
        """Simulate HTTP flood attack"""
        http_attack = HTTPFlood("http://192.168.1.1", duration)
        self.components['attacks']['http_flood'] = http_attack
        
        attack_thread = threading.Thread(target=http_attack.start)
        attack_thread.daemon = True
        attack_thread.start()
        
        self.monitor_and_mitigate(duration)
    
    def simulate_combined_attacks(self, duration):
        """Simulate multiple simultaneous attacks"""
        attacks = [
            SYNFlood("192.168.1.1", 80, duration),
            HTTPFlood("http://192.168.1.1", duration),
            UDPFlood("192.168.1.1", 53, duration)
        ]
        
        for i, attack in enumerate(attacks):
            self.components['attacks'][f'combined_{i}'] = attack
            thread = threading.Thread(target=attack.start)
            thread.daemon = True
            thread.start()
        
        self.monitor_and_mitigate(duration)
    
    def monitor_and_mitigate(self, duration):
        """Monitor traffic and apply mitigations"""
        end_time = time.time() + duration
        
        while time.time() < end_time:
            # Check for anomalies
            anomalies = self.components['traffic_analyzer'].detect_anomalies()
            
            for anomaly in anomalies:
                # Send alert
                self.components['alerts'].send_alert(
                    anomaly['type'],
                    anomaly['severity'],
                    f"Attack detected: {anomaly['rate']:.1f} pps"
                )
                
                # Apply mitigations
                self.apply_mitigations(anomaly)
            
            # Update dashboard
            summary = self.components['traffic_analyzer'].get_traffic_summary()
            self.components['dashboard'].update_metrics({
                'traffic_summary': summary
            })
            
            time.sleep(2)
    
    def apply_mitigations(self, anomaly):
        """Apply appropriate mitigations for detected anomaly"""
        if 'SYN Flood' in anomaly['type']:
            # Add firewall rule for SYN flood
            self.components['firewall'].add_rule(
                "Mitigate SYN flood", "syn", "drop", threshold=1000
            )
            
        elif 'HTTP Flood' in anomaly['type']:
            # Enable challenge-response for HTTP floods
            self.components['challenge_response'] = ChallengeResponse()
            
        # Log mitigation action
        self.components['dashboard'].add_mitigation_action(
            "auto_mitigation",
            anomaly['type'],
            f"Rate: {anomaly['rate']:.1f} pps"
        )
    
    def recovery_phase(self, duration):
        """Simulate recovery phase"""
        print("Applying recovery measures...")
        
        # Stop all attacks
        for attack in self.components['attacks'].values():
            if hasattr(attack, 'stop'):
                attack.stop()
        
        # Simulate normal traffic during recovery
        self.simulate_normal_traffic(duration)
        
        # Generate recovery report
        stats = self.components['traffic_analyzer'].get_traffic_summary()
        print("Recovery phase completed. Traffic returning to normal.")
    
    def generate_report(self):
        """Generate scenario report"""
        print("\n" + "="*50)
        print("📊 SCENARIO COMPLETION REPORT")
        print("="*50)
        
        # Traffic stats
        traffic_stats = self.components['traffic_analyzer'].get_traffic_summary()
        print(f"Total SYN packets: {traffic_stats['syn']['total_packets']}")
        print(f"Total HTTP requests: {traffic_stats['http']['total_packets']}")
        
        # Alert stats
        alert_stats = self.components['alerts'].get_alert_stats()
        print(f"Total alerts sent: {alert_stats['total_alerts_sent']}")
        
        # Mitigation stats
        firewall_stats = self.components['firewall'].get_rules_summary()
        print(f"Firewall rules created: {firewall_stats['total_rules']}")
        print(f"Firewall rule hits: {firewall_stats['total_hits']}")
        
        print("="*50)
    
    def cleanup(self):
        """Clean up all components"""
        for name, component in self.components.items():
            if hasattr(component, 'stop_monitoring'):
                component.stop_monitoring()
            elif hasattr(component, 'stop'):
                component.stop()
            elif hasattr(component, 'stop_collection'):
                component.stop_collection()
        
        # Stop any running attacks
        for attack in self.components['attacks'].values():
            if hasattr(attack, 'stop'):
                attack.stop()

if __name__ == "__main__":
    scenario = FullDDoSScenario()
    scenario.run_scenario()
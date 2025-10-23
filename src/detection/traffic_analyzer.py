import time
import threading
from collections import defaultdict, deque
from src.utils.logger import get_logger

logger = get_logger(__name__)

class TrafficAnalyzer:
    def __init__(self, window_size=60):
        self.window_size = window_size  # seconds
        self.traffic_data = defaultdict(lambda: deque(maxlen=1000))
        self.alert_thresholds = {
            'syn_flood': 1000,  # SYN packets per second
            'udp_flood': 500,   # UDP packets per second
            'http_flood': 100,  # HTTP requests per second
        }
        self.is_monitoring = False
        self.stats_lock = threading.Lock()
        
    def log_packet(self, packet_type, source_ip=None, size=0):
        """Log a packet for analysis"""
        timestamp = time.time()
        
        with self.stats_lock:
            self.traffic_data[packet_type].append((timestamp, source_ip, size))
    
    def calculate_rate(self, packet_type, window_seconds=10):
        """Calculate packets per second for a given type"""
        current_time = time.time()
        cutoff_time = current_time - window_seconds
        
        with self.stats_lock:
            packets = [ts for ts, _, _ in self.traffic_data[packet_type] if ts > cutoff_time]
        
        return len(packets) / window_seconds if window_seconds > 0 else 0
    
    def detect_anomalies(self):
        """Detect potential DDoS attacks"""
        anomalies = []
        
        # Check SYN flood
        syn_rate = self.calculate_rate('syn')
        if syn_rate > self.alert_thresholds['syn_flood']:
            anomalies.append({
                'type': 'SYN Flood',
                'rate': syn_rate,
                'threshold': self.alert_thresholds['syn_flood'],
                'severity': 'HIGH'
            })
        
        # Check UDP flood
        udp_rate = self.calculate_rate('udp')
        if udp_rate > self.alert_thresholds['udp_flood']:
            anomalies.append({
                'type': 'UDP Flood',
                'rate': udp_rate,
                'threshold': self.alert_thresholds['udp_flood'],
                'severity': 'HIGH'
            })
        
        # Check HTTP flood
        http_rate = self.calculate_rate('http')
        if http_rate > self.alert_thresholds['http_flood']:
            anomalies.append({
                'type': 'HTTP Flood',
                'rate': http_rate,
                'threshold': self.alert_thresholds['http_flood'],
                'severity': 'MEDIUM'
            })
        
        return anomalies
    
    def get_traffic_summary(self):
        """Get current traffic statistics"""
        summary = {}
        
        for packet_type in ['syn', 'udp', 'http', 'dns']:
            rate_1s = self.calculate_rate(packet_type, 1)
            rate_10s = self.calculate_rate(packet_type, 10)
            rate_60s = self.calculate_rate(packet_type, 60)
            
            summary[packet_type] = {
                'rate_1s': rate_1s,
                'rate_10s': rate_10s,
                'rate_60s': rate_60s,
                'total_packets': len(self.traffic_data[packet_type])
            }
        
        return summary
    
    def start_monitoring(self):
        """Start continuous monitoring"""
        self.is_monitoring = True
        logger.info("Traffic analyzer monitoring started")
        
        def monitor_loop():
            while self.is_monitoring:
                anomalies = self.detect_anomalies()
                
                if anomalies:
                    for anomaly in anomalies:
                        logger.warning(
                            f"DETECTED: {anomaly['type']} - "
                            f"Rate: {anomaly['rate']:.1f} pps "
                            f"(Threshold: {anomaly['threshold']})"
                        )
                
                time.sleep(5)  # Check every 5 seconds
        
        monitor_thread = threading.Thread(target=monitor_loop)
        monitor_thread.daemon = True
        monitor_thread.start()
    
    def stop_monitoring(self):
        """Stop monitoring"""
        self.is_monitoring = False
        logger.info("Traffic analyzer monitoring stopped")
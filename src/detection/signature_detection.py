import re
from src.utils.logger import get_logger

logger = get_logger(__name__)

class SignatureDetector:
    def __init__(self):
        self.signatures = {
            'syn_flood': {
                'pattern': r'high syn packet rate',
                'threshold': 1000
            },
            'udp_flood': {
                'pattern': r'high udp packet rate', 
                'threshold': 500
            },
            'http_flood': {
                'pattern': r'high http request rate',
                'threshold': 100
            },
            'slowloris': {
                'pattern': r'multiple incomplete http requests',
                'threshold': 50
            }
        }
        
        self.detection_rules = [
            self.detect_syn_flood,
            self.detect_udp_flood, 
            self.detect_http_flood,
            self.detect_slowloris
        ]
    
    def detect_syn_flood(self, traffic_data):
        """Detect SYN flood signature"""
        syn_count = traffic_data.get('syn_packets', 0)
        if syn_count > self.signatures['syn_flood']['threshold']:
            return {
                'attack_type': 'SYN Flood',
                'confidence': min(syn_count / self.signatures['syn_flood']['threshold'], 1.0),
                'evidence': f"High SYN packet count: {syn_count}"
            }
        return None
    
    def detect_udp_flood(self, traffic_data):
        """Detect UDP flood signature"""
        udp_count = traffic_data.get('udp_packets', 0)
        if udp_count > self.signatures['udp_flood']['threshold']:
            return {
                'attack_type': 'UDP Flood',
                'confidence': min(udp_count / self.signatures['udp_flood']['threshold'], 1.0),
                'evidence': f"High UDP packet count: {udp_count}"
            }
        return None
    
    def detect_http_flood(self, traffic_data):
        """Detect HTTP flood signature"""
        http_count = traffic_data.get('http_requests', 0)
        if http_count > self.signatures['http_flood']['threshold']:
            return {
                'attack_type': 'HTTP Flood',
                'confidence': min(http_count / self.signatures['http_flood']['threshold'], 1.0),
                'evidence': f"High HTTP request count: {http_count}"
            }
        return None
    
    def detect_slowloris(self, traffic_data):
        """Detect Slowloris attack signature"""
        incomplete_requests = traffic_data.get('incomplete_http', 0)
        if incomplete_requests > self.signatures['slowloris']['threshold']:
            return {
                'attack_type': 'Slowloris',
                'confidence': min(incomplete_requests / self.signatures['slowloris']['threshold'], 0.8),
                'evidence': f"Multiple incomplete HTTP requests: {incomplete_requests}"
            }
        return None
    
    def analyze_traffic(self, traffic_data):
        """Analyze traffic data for attack signatures"""
        detections = []
        
        for rule in self.detection_rules:
            detection = rule(traffic_data)
            if detection and detection['confidence'] > 0.5:
                detections.append(detection)
                logger.warning(
                    f"Signature detected: {detection['attack_type']} "
                    f"(confidence: {detection['confidence']:.2f})"
                )
        
        return detections
import numpy as np
from collections import deque
import time
from src.utils.logger import get_logger

logger = get_logger(__name__)

class AnomalyDetector:
    def __init__(self, baseline_window=300):  # 5 minutes baseline
        self.baseline_window = baseline_window
        self.traffic_history = deque(maxlen=baseline_window)
        self.baseline_stats = {}
        self.is_training = True
        self.training_start = time.time()
        
    def add_traffic_sample(self, packet_count, traffic_type='total'):
        """Add traffic sample for analysis"""
        timestamp = time.time()
        sample = {
            'timestamp': timestamp,
            'count': packet_count,
            'type': traffic_type
        }
        
        self.traffic_history.append(sample)
        
        # Auto-switch to detection mode after baseline period
        if self.is_training and (timestamp - self.training_start) > self.baseline_window:
            self.calculate_baseline()
    
    def calculate_baseline(self):
        """Calculate baseline traffic statistics"""
        if len(self.traffic_history) < 10:
            return
            
        counts = [sample['count'] for sample in self.traffic_history]
        
        self.baseline_stats = {
            'mean': np.mean(counts),
            'std': np.std(counts),
            'max': np.max(counts),
            'min': np.min(counts)
        }
        
        self.is_training = False
        logger.info(f"Baseline calculated: mean={self.baseline_stats['mean']:.2f}, std={self.baseline_stats['std']:.2f}")
    
    def detect_anomaly(self, current_count, sensitivity=2.0):
        """Detect if current traffic is anomalous"""
        if self.is_training:
            return False, "Still in training mode"
        
        if self.baseline_stats['std'] == 0:
            # Handle zero standard deviation
            is_anomalous = current_count > self.baseline_stats['mean'] * 2
        else:
            z_score = (current_count - self.baseline_stats['mean']) / self.baseline_stats['std']
            is_anomalous = z_score > sensitivity
        
        if is_anomalous:
            deviation = ((current_count - self.baseline_stats['mean']) / self.baseline_stats['mean']) * 100
            return True, f"Traffic spike detected: {deviation:.1f}% above baseline"
        
        return False, "Normal traffic"
    
    def get_traffic_trend(self, window=60):
        """Analyze traffic trend over time window"""
        current_time = time.time()
        cutoff = current_time - window
        
        recent_samples = [
            sample for sample in self.traffic_history 
            if sample['timestamp'] > cutoff
        ]
        
        if len(recent_samples) < 2:
            return "insufficient_data"
        
        counts = [sample['count'] for sample in recent_samples]
        trend = np.polyfit(range(len(counts)), counts, 1)[0]
        
        if trend > 10:
            return "sharp_increase"
        elif trend > 1:
            return "increasing"
        elif trend < -10:
            return "sharp_decrease"
        elif trend < -1:
            return "decreasing"
        else:
            return "stable"
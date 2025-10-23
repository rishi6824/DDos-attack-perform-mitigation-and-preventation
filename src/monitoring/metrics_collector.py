import time
import psutil
import threading
from collections import defaultdict, deque
from src.utils.logger import get_logger

logger = get_logger(__name__)

class MetricsCollector:
    def __init__(self):
        self.metrics = {
            'network': deque(maxlen=300),
            'system': deque(maxlen=300),
            'application': deque(maxlen=300)
        }
        self.is_collecting = False
        
    def start_collection(self):
        """Start metrics collection"""
        if self.is_collecting:
            return
            
        self.is_collecting = True
        logger.info("Metrics collection started")
        
        def collect_loop():
            while self.is_collecting:
                self._collect_metrics()
                time.sleep(1)  # Collect every second
        
        collect_thread = threading.Thread(target=collect_loop)
        collect_thread.daemon = True
        collect_thread.start()
    
    def stop_collection(self):
        """Stop metrics collection"""
        self.is_collecting = False
        logger.info("Metrics collection stopped")
    
    def _collect_metrics(self):
        """Collect system and network metrics"""
        timestamp = time.time()
        
        # System metrics
        system_metrics = {
            'timestamp': timestamp,
            'cpu_percent': psutil.cpu_percent(),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_usage': psutil.disk_usage('/').percent
        }
        
        # Network metrics (simulated - in real implementation would use psutil.net_io_counters)
        network_metrics = {
            'timestamp': timestamp,
            'packets_sent': 0,
            'packets_received': 0,
            'bytes_sent': 0,
            'bytes_received': 0
        }
        
        self.metrics['system'].append(system_metrics)
        self.metrics['network'].append(network_metrics)
    
    def get_recent_metrics(self, seconds=60):
        """Get metrics from the last N seconds"""
        cutoff = time.time() - seconds
        
        recent_metrics = {}
        
        for category, data in self.metrics.items():
            recent_data = [m for m in data if m['timestamp'] > cutoff]
            recent_metrics[category] = recent_data
        
        return recent_metrics
    
    def get_metric_stats(self, seconds=60):
        """Get statistical summary of recent metrics"""
        recent_metrics = self.get_recent_metrics(seconds)
        
        stats = {}
        
        for category, metrics in recent_metrics.items():
            if not metrics:
                continue
                
            # Calculate averages
            numeric_fields = {}
            for metric in metrics:
                for key, value in metric.items():
                    if isinstance(value, (int, float)) and key != 'timestamp':
                        if key not in numeric_fields:
                            numeric_fields[key] = []
                        numeric_fields[key].append(value)
            
            category_stats = {}
            for field, values in numeric_fields.items():
                if values:
                    category_stats[field] = {
                        'avg': sum(values) / len(values),
                        'min': min(values),
                        'max': max(values),
                        'current': values[-1] if values else 0
                    }
            
            stats[category] = category_stats
        
        return stats
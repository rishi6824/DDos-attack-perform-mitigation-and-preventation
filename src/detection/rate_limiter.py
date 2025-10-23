import time
from collections import defaultdict, deque
from src.utils.logger import get_logger

logger = get_logger(__name__)

class RateLimiter:
    def __init__(self, limits=None):
        self.limits = limits or {
            'syn': 100,      # SYN packets per second per IP
            'udp': 50,       # UDP packets per second per IP
            'http': 10,      # HTTP requests per second per IP
            'dns': 20,       # DNS queries per second per IP
        }
        
        self.request_history = defaultdict(lambda: defaultdict(deque))
        self.blocked_ips = set()
    
    def check_rate_limit(self, request_type, source_ip, window_seconds=1):
        """Check if request exceeds rate limit"""
        if source_ip in self.blocked_ips:
            return False, "IP is blocked"
        
        current_time = time.time()
        cutoff_time = current_time - window_seconds
        
        # Clean old entries
        history = self.request_history[request_type][source_ip]
        while history and history[0] < cutoff_time:
            history.popleft()
        
        # Check limit
        limit = self.limits.get(request_type, 10)
        if len(history) >= limit:
            logger.warning(f"Rate limit exceeded: {source_ip} - {request_type}")
            return False, f"Rate limit exceeded: {len(history)}/{limit}"
        
        # Record request
        history.append(current_time)
        return True, "Within limit"
    
    def block_ip(self, source_ip, duration=300):
        """Block an IP address temporarily"""
        self.blocked_ips.add(source_ip)
        logger.warning(f"IP blocked: {source_ip} for {duration} seconds")
        
        # Schedule unblock
        def unblock():
            time.sleep(duration)
            if source_ip in self.blocked_ips:
                self.blocked_ips.remove(source_ip)
                logger.info(f"IP unblocked: {source_ip}")
        
        import threading
        thread = threading.Thread(target=unblock)
        thread.daemon = True
        thread.start()
    
    def get_ip_stats(self, source_ip):
        """Get statistics for an IP address"""
        stats = {}
        
        for request_type in self.limits.keys():
            history = self.request_history[request_type][source_ip]
            current_time = time.time()
            cutoff_time = current_time - 1  # 1 second window
            
            recent_requests = [ts for ts in history if ts > cutoff_time]
            stats[request_type] = {
                'current_rate': len(recent_requests),
                'limit': self.limits[request_type],
                'is_blocked': source_ip in self.blocked_ips
            }
        
        return stats
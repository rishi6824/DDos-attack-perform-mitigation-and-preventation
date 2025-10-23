import time
import threading
from collections import defaultdict
from src.utils.logger import get_logger

logger = get_logger(__name__)

class IPBlacklist:
    def __init__(self, auto_block_threshold=100, block_duration=300):
        self.blacklist = {}
        self.suspicious_activity = defaultdict(int)
        self.auto_block_threshold = auto_block_threshold
        self.block_duration = block_duration
        self.lock = threading.Lock()
        
    def add_ip(self, ip_address, reason="Manual block", duration=None):
        """Add an IP to blacklist"""
        if duration is None:
            duration = self.block_duration
            
        with self.lock:
            self.blacklist[ip_address] = {
                'blocked_at': time.time(),
                'duration': duration,
                'reason': reason,
                'expires_at': time.time() + duration
            }
            
        logger.warning(f"IP blacklisted: {ip_address} - {reason}")
    
    def remove_ip(self, ip_address):
        """Remove an IP from blacklist"""
        with self.lock:
            if ip_address in self.blacklist:
                del self.blacklist[ip_address]
                logger.info(f"IP removed from blacklist: {ip_address}")
    
    def is_blocked(self, ip_address):
        """Check if IP is blocked"""
        with self.lock:
            if ip_address not in self.blacklist:
                return False
                
            entry = self.blacklist[ip_address]
            if time.time() > entry['expires_at']:
                # Auto-expire
                del self.blacklist[ip_address]
                return False
                
            return True
    
    def report_suspicious_activity(self, ip_address, severity=1):
        """Report suspicious activity from an IP"""
        with self.lock:
            self.suspicious_activity[ip_address] += severity
            
            if self.suspicious_activity[ip_address] >= self.auto_block_threshold:
                self.add_ip(
                    ip_address, 
                    f"Auto-block: suspicious activity score {self.suspicious_activity[ip_address]}"
                )
                # Reset counter after blocking
                self.suspicious_activity[ip_address] = 0
    
    def cleanup_expired(self):
        """Clean up expired blacklist entries"""
        current_time = time.time()
        expired_ips = []
        
        with self.lock:
            for ip, entry in self.blacklist.items():
                if current_time > entry['expires_at']:
                    expired_ips.append(ip)
            
            for ip in expired_ips:
                del self.blacklist[ip]
        
        if expired_ips:
            logger.info(f"Cleaned up {len(expired_ips)} expired blacklist entries")
    
    def get_blacklist_stats(self):
        """Get blacklist statistics"""
        with self.lock:
            current_time = time.time()
            active_entries = {
                ip: entry for ip, entry in self.blacklist.items()
                if current_time <= entry['expires_at']
            }
            
            return {
                'total_blocked': len(active_entries),
                'suspicious_ips': len(self.suspicious_activity),
                'recently_expired': len(self.blacklist) - len(active_entries)
            }
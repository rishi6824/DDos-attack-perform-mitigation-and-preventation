import random
import time
from src.utils.logger import get_logger

logger = get_logger(__name__)

class LoadBalancer:
    def __init__(self, backend_servers=None):
        self.backend_servers = backend_servers or [
            'http://backend1.example.com',
            'http://backend2.example.com', 
            'http://backend3.example.com'
        ]
        
        self.server_health = {server: True for server in self.backend_servers}
        self.server_load = {server: 0 for server in self.backend_servers}
        self.request_count = {server: 0 for server in self.backend_servers}
        
    def get_backend_server(self, strategy='round-robin'):
        """Get a backend server based on strategy"""
        healthy_servers = [s for s in self.backend_servers if self.server_health[s]]
        
        if not healthy_servers:
            logger.error("No healthy backend servers available")
            return None
        
        if strategy == 'round-robin':
            return self._round_robin(healthy_servers)
        elif strategy == 'random':
            return self._random_select(healthy_servers)
        elif strategy == 'least-connections':
            return self._least_connections(healthy_servers)
        else:
            return self._round_robin(healthy_servers)
    
    def _round_robin(self, servers):
        """Round-robin selection"""
        if not hasattr(self, '_rr_index'):
            self._rr_index = 0
        
        server = servers[self._rr_index % len(servers)]
        self._rr_index += 1
        self.request_count[server] += 1
        
        return server
    
    def _random_select(self, servers):
        """Random selection"""
        server = random.choice(servers)
        self.request_count[server] += 1
        return server
    
    def _least_connections(self, servers):
        """Least connections selection"""
        server = min(servers, key=lambda s: self.server_load[s])
        self.request_count[server] += 1
        return server
    
    def report_server_health(self, server, is_healthy):
        """Report server health status"""
        if server in self.server_health:
            old_status = self.server_health[server]
            self.server_health[server] = is_healthy
            
            if old_status != is_healthy:
                status = "healthy" if is_healthy else "unhealthy"
                logger.warning(f"Server health changed: {server} is now {status}")
    
    def update_server_load(self, server, load):
        """Update server load information"""
        if server in self.server_load:
            self.server_load[server] = load
    
    def get_load_stats(self):
        """Get load balancing statistics"""
        healthy_count = sum(1 for health in self.server_health.values() if health)
        total_requests = sum(self.request_count.values())
        
        return {
            'total_servers': len(self.backend_servers),
            'healthy_servers': healthy_count,
            'total_requests': total_requests,
            'requests_per_server': self.request_count.copy(),
            'server_health': self.server_health.copy()
        }
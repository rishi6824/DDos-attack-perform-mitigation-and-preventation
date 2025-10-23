import threading
import time
import time
import random
from src.utils.logger import get_logger

logger = get_logger(__name__)

class HTTPFlood:
    def __init__(self, target_url, duration=30):
        self.target_url = target_url
        self.duration = duration
        self.is_attacking = False
        self.requests_sent = 0
        
    def generate_user_agent(self):
        """Generate random user agent"""
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
        ]
        return random.choice(user_agents)
    
    def send_http_requests(self, request_count=200):
        """Simulate sending HTTP requests"""
        logger.warning(f"Simulating HTTP flood to {self.target_url}")
        
        methods = ['GET', 'POST', 'HEAD']
        paths = ['/', '/api/v1/data', '/images/logo.png', '/css/style.css']
        
        for i in range(request_count):
            if not self.is_attacking:
                break
                
            method = random.choice(methods)
            path = random.choice(paths)
            
            # Simulate HTTP request
            self.requests_sent += 1
            
            time.sleep(0.01)  # Simulate network delay
            
            if self.requests_sent % 20 == 0:
                logger.info(f"Sent {self.requests_sent} HTTP requests")
    
    def start(self, threads=10, requests_per_thread=200):
        """Start HTTP flood attack"""
        if self.is_attacking:
            logger.warning("Attack already in progress")
            return
            
        logger.warning(f"Starting HTTP flood attack on {self.target_url}")
        self.is_attacking = True
        self.requests_sent = 0
        
        thread_list = []
        
        for i in range(threads):
            thread = threading.Thread(
                target=self.send_http_requests,
                args=(requests_per_thread,)
            )
            thread.daemon = True
            thread_list.append(thread)
            thread.start()
        
        end_time = time.time() + self.duration
        while time.time() < end_time and self.is_attacking:
            time.sleep(1)
        
        self.stop()
        logger.info(f"HTTP flood completed. Total requests: {self.requests_sent}")
    
    def stop(self):
        """Stop the attack"""
        self.is_attacking = False
        logger.info("HTTP flood attack stopped")
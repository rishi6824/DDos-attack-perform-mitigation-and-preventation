import threading
import time
import time
import random
from src.utils.logger import get_logger

logger = get_logger(__name__)

class Slowloris:
    def __init__(self, target_url, duration=60):
        self.target_url = target_url
        self.duration = duration
        self.is_attacking = False
        self.connections_opened = 0
        
    def create_slow_connection(self, connection_id):
        """Simulate a slowloris connection"""
        logger.info(f"Opening slow connection #{connection_id}")
        
        # Simulate keeping connection open with partial headers
        start_time = time.time()
        while self.is_attacking and (time.time() - start_time) < self.duration:
            # Send partial headers periodically
            time.sleep(random.uniform(5, 15))
            
            if not self.is_attacking:
                break
                
        logger.info(f"Closing slow connection #{connection_id}")
    
    def start(self, max_connections=150):
        """Start Slowloris attack"""
        if self.is_attacking:
            logger.warning("Attack already in progress")
            return
            
        logger.warning(f"Starting Slowloris attack on {self.target_url}")
        self.is_attacking = True
        self.connections_opened = 0
        
        connection_threads = []
        
        # Open connections gradually
        for i in range(max_connections):
            if not self.is_attacking:
                break
                
            thread = threading.Thread(
                target=self.create_slow_connection,
                args=(i + 1,)
            )
            thread.daemon = True
            connection_threads.append(thread)
            thread.start()
            
            self.connections_opened += 1
            
            # Stagger connection openings
            time.sleep(0.1)
        
        # Maintain attack for duration
        end_time = time.time() + self.duration
        while time.time() < end_time and self.is_attacking:
            time.sleep(1)
        
        self.stop()
        logger.info(f"Slowloris completed. Max connections: {self.connections_opened}")
    
    def stop(self):
        """Stop the attack"""
        self.is_attacking = False
        logger.info("Slowloris attack stopped")
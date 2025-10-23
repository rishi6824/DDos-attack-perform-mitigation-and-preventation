import threading
import time
import time
import random
from src.utils.logger import get_logger

logger = get_logger(__name__)

class DNSAmplification:
    def __init__(self, target_ip, duration=30):
        self.target_ip = target_ip
        self.duration = duration
        self.is_attacking = False
        self.queries_sent = 0
        self.amplification_factor = 50  # Simulated amplification
        
    def generate_dns_query(self):
        """Generate DNS query data"""
        query_types = ['ANY', 'TXT', 'A', 'AAAA']
        domains = [
            'example.com', 'google.com', 'cloudflare.com',
            'isc.org', 'ripe.net'
        ]
        
        return {
            'type': random.choice(query_types),
            'domain': random.choice(domains),
            'source_ip': self.target_ip  # Spoofed source IP
        }
    
    def simulate_dns_amplification(self, query_count=100):
        """Simulate DNS amplification attack"""
        logger.warning(f"Simulating DNS amplification attack targeting {self.target_ip}")
        
        for i in range(query_count):
            if not self.is_attacking:
                break
                
            query = self.generate_dns_query()
            self.queries_sent += 1
            
            # Simulate amplified response
            amplified_traffic = self.amplification_factor
            time.sleep(0.005)
            
            if self.queries_sent % 10 == 0:
                logger.info(f"Sent {self.queries_sent} queries, amplified to ~{self.queries_sent * self.amplification_factor} responses")
    
    def start(self, threads=5, queries_per_thread=100):
        """Start DNS amplification attack"""
        if self.is_attacking:
            logger.warning("Attack already in progress")
            return
            
        logger.warning(f"Starting DNS amplification attack targeting {self.target_ip}")
        self.is_attacking = True
        self.queries_sent = 0
        
        thread_list = []
        
        for i in range(threads):
            thread = threading.Thread(
                target=self.simulate_dns_amplification,
                args=(queries_per_thread,)
            )
            thread.daemon = True
            thread_list.append(thread)
            thread.start()
        
        end_time = time.time() + self.duration
        while time.time() < end_time and self.is_attacking:
            time.sleep(1)
        
        self.stop()
        total_amplified = self.queries_sent * self.amplification_factor
        logger.info(f"DNS amplification completed. Amplified traffic: {total_amplified} units")
    
    def stop(self):
        """Stop the attack"""
        self.is_attacking = False
        logger.info("DNS amplification attack stopped")
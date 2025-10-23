import socket
import random
import threading
import time
import time
from src.utils.logger import get_logger

logger = get_logger(__name__)

class SYNFlood:
    def __init__(self, target_ip, target_port, duration=30):
        self.target_ip = target_ip
        self.target_port = target_port
        self.duration = duration
        self.is_attacking = False
        self.packets_sent = 0
        
    def create_syn_packet(self, source_ip=None):
        """Create a SYN packet with random source IP"""
        if source_ip is None:
            source_ip = f"192.168.{random.randint(1, 254)}.{random.randint(1, 254)}"
        
        # This would use raw sockets in a real implementation
        # For educational purposes, we'll simulate the behavior
        return {
            'source_ip': source_ip,
            'target_ip': self.target_ip,
            'target_port': self.target_port,
            'flags': 'SYN'
        }
    
    def send_syn_packets(self, packet_count=1000):
        """Simulate sending SYN packets"""
        logger.warning(f"Simulating SYN flood attack to {self.target_ip}:{self.target_port}")
        
        for i in range(packet_count):
            if not self.is_attacking:
                break
                
            packet = self.create_syn_packet()
            self.packets_sent += 1
            
            # Simulate network delay
            time.sleep(0.001)
            
            if self.packets_sent % 100 == 0:
                logger.info(f"Sent {self.packets_sent} SYN packets")
    
    def start(self, threads=5, packets_per_thread=1000):
        """Start the SYN flood attack"""
        if self.is_attacking:
            logger.warning("Attack already in progress")
            return
            
        logger.warning(f"Starting SYN flood attack on {self.target_ip}:{self.target_port}")
        self.is_attacking = True
        self.packets_sent = 0
        
        thread_list = []
        
        for i in range(threads):
            thread = threading.Thread(
                target=self.send_syn_packets,
                args=(packets_per_thread,)
            )
            thread.daemon = True
            thread_list.append(thread)
            thread.start()
        
        # Run for specified duration
        end_time = time.time() + self.duration
        while time.time() < end_time and self.is_attacking:
            time.sleep(1)
        
        self.stop()
        
        logger.info(f"SYN flood completed. Total packets sent: {self.packets_sent}")
    
    def stop(self):
        """Stop the attack"""
        self.is_attacking = False
        logger.info("SYN flood attack stopped")
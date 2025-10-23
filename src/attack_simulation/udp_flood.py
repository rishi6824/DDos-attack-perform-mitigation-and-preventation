import random
import threading
import time
import time
from src.utils.logger import get_logger

logger = get_logger(__name__)

class UDPFlood:
    def __init__(self, target_ip, target_port, duration=30):
        self.target_ip = target_ip
        self.target_port = target_port
        self.duration = duration
        self.is_attacking = False
        self.packets_sent = 0
        
    def create_udp_packet(self):
        """Create a UDP packet with random data"""
        packet_size = random.randint(64, 1024)
        data = bytes(random.getrandbits(8) for _ in range(packet_size))
        
        return {
            'target_ip': self.target_ip,
            'target_port': self.target_port,
            'data': data,
            'size': packet_size
        }
    
    def send_udp_packets(self, packet_count=500):
        """Simulate sending UDP packets"""
        logger.warning(f"Simulating UDP flood attack to {self.target_ip}:{self.target_port}")
        
        for i in range(packet_count):
            if not self.is_attacking:
                break
                
            packet = self.create_udp_packet()
            self.packets_sent += 1
            
            # Simulate network operations
            time.sleep(0.002)
            
            if self.packets_sent % 50 == 0:
                logger.info(f"Sent {self.packets_sent} UDP packets")
    
    def start(self, threads=3, packets_per_thread=500):
        """Start UDP flood attack"""
        if self.is_attacking:
            logger.warning("Attack already in progress")
            return
            
        logger.warning(f"Starting UDP flood attack on {self.target_ip}:{self.target_port}")
        self.is_attacking = True
        self.packets_sent = 0
        
        thread_list = []
        
        for i in range(threads):
            thread = threading.Thread(
                target=self.send_udp_packets,
                args=(packets_per_thread,)
            )
            thread.daemon = True
            thread_list.append(thread)
            thread.start()
        
        end_time = time.time() + self.duration
        while time.time() < end_time and self.is_attacking:
            time.sleep(1)
        
        self.stop()
        logger.info(f"UDP flood completed. Total packets: {self.packets_sent}")
    
    def stop(self):
        """Stop the attack"""
        self.is_attacking = False
        logger.info("UDP flood attack stopped")
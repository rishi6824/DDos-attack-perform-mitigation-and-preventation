import socket
import random
from src.utils.logger import get_logger

logger = get_logger(__name__)

class NetworkUtils:
    @staticmethod
    def is_valid_ip(ip_address):
        """Check if IP address is valid"""
        try:
            socket.inet_pton(socket.AF_INET, ip_address)
            return True
        except socket.error:
            try:
                socket.inet_pton(socket.AF_INET6, ip_address)
                return True
            except socket.error:
                return False
    
    @staticmethod
    def generate_random_ip():
        """Generate a random IP address"""
        return f"192.168.{random.randint(1, 254)}.{random.randint(1, 254)}"
    
    @staticmethod
    def get_local_ip():
        """Get local IP address"""
        try:
            # Connect to a remote address to determine local IP
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.connect(("8.8.8.8", 80))
                return s.getsockname()[0]
        except Exception:
            return "127.0.0.1"
    
    @staticmethod
    def is_port_open(ip, port, timeout=1):
        """Check if a port is open"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                result = s.connect_ex((ip, port))
                return result == 0
        except Exception:
            return False
    
    @staticmethod
    def calculate_bandwidth(packet_size, packet_count, duration):
        """Calculate bandwidth usage"""
        if duration == 0:
            return 0
        total_bytes = packet_size * packet_count
        bits_per_second = (total_bytes * 8) / duration
        return bits_per_second
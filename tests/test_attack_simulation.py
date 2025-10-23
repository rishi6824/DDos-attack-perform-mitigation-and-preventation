import unittest
import time
from src.attack_simulation import SYNFlood, UDPFlood, HTTPFlood

class TestAttackSimulation(unittest.TestCase):
    
    def test_syn_flood_initialization(self):
        """Test SYNFlood class initialization"""
        attack = SYNFlood("192.168.1.1", 80, duration=5)
        self.assertEqual(attack.target_ip, "192.168.1.1")
        self.assertEqual(attack.target_port, 80)
        self.assertEqual(attack.duration, 5)
        self.assertFalse(attack.is_attacking)
    
    def test_udp_flood_initialization(self):
        """Test UDPFlood class initialization"""
        attack = UDPFlood("192.168.1.1", 53, duration=5)
        self.assertEqual(attack.target_ip, "192.168.1.1")
        self.assertEqual(attack.target_port, 53)
        self.assertEqual(attack.duration, 5)
    
    def test_http_flood_initialization(self):
        """Test HTTPFlood class initialization"""
        attack = HTTPFlood("http://example.com", duration=5)
        self.assertEqual(attack.target_url, "http://example.com")
        self.assertEqual(attack.duration, 5)
    
    def test_attack_stop_functionality(self):
        """Test attack stop functionality"""
        attack = SYNFlood("192.168.1.1", 80, duration=10)
        attack.is_attacking = True
        attack.stop()
        self.assertFalse(attack.is_attacking)

if __name__ == '__main__':
    unittest.main()
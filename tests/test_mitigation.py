import unittest
from src.mitigation import FirewallManager, IPBlacklist

class TestMitigation(unittest.TestCase):
    
    def test_firewall_manager_initialization(self):
        """Test FirewallManager initialization"""
        firewall = FirewallManager()
        self.assertEqual(len(firewall.rules), 2)  # Default rules
        self.assertEqual(firewall.rule_id_counter, 2)
    
    def test_add_firewall_rule(self):
        """Test adding firewall rules"""
        firewall = FirewallManager()
        rule_id = firewall.add_rule("Test rule", "tcp", "drop")
        self.assertEqual(len(firewall.rules), 3)
        self.assertEqual(firewall.rules[-1]['id'], rule_id)
    
    def test_ip_blacklist_initialization(self):
        """Test IPBlacklist initialization"""
        blacklist = IPBlacklist(auto_block_threshold=50)
        self.assertEqual(blacklist.auto_block_threshold, 50)
        self.assertEqual(len(blacklist.blacklist), 0)

if __name__ == '__main__':
    unittest.main()
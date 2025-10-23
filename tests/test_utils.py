import unittest
from src.utils import NetworkUtils, ConfigLoader

class TestUtils(unittest.TestCase):
    
    def test_network_utils_ip_validation(self):
        """Test IP address validation"""
        self.assertTrue(NetworkUtils.is_valid_ip("192.168.1.1"))
        self.assertTrue(NetworkUtils.is_valid_ip("::1"))
        self.assertFalse(NetworkUtils.is_valid_ip("invalid_ip"))
    
    def test_config_loader_initialization(self):
        """Test ConfigLoader initialization"""
        loader = ConfigLoader(config_dir="test_config")
        self.assertEqual(loader.config_dir, "test_config")
        self.assertEqual(len(loader.configs), 0)

if __name__ == '__main__':
    unittest.main()
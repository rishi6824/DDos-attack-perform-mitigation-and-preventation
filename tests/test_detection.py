import unittest
import time
from src.detection import TrafficAnalyzer, RateLimiter

class TestDetection(unittest.TestCase):
    
    def test_traffic_analyzer_initialization(self):
        """Test TrafficAnalyzer initialization"""
        analyzer = TrafficAnalyzer(window_size=30)
        self.assertEqual(analyzer.window_size, 30)
        self.assertFalse(analyzer.is_monitoring)
    
    def test_rate_limiter_initialization(self):
        """Test RateLimiter initialization"""
        limiter = RateLimiter(limits={'http': 10})
        self.assertEqual(limiter.limits['http'], 10)
        self.assertEqual(len(limiter.blocked_ips), 0)
    
    def test_rate_limit_check(self):
        """Test rate limit checking"""
        limiter = RateLimiter(limits={'http': 2})
        
        # First request should pass
        allowed, message = limiter.check_rate_limit('http', '192.168.1.1')
        self.assertTrue(allowed)
        
        # Second request should pass
        allowed, message = limiter.check_rate_limit('http', '192.168.1.1')
        self.assertTrue(allowed)
        
        # Third request should be blocked
        allowed, message = limiter.check_rate_limit('http', '192.168.1.1')
        self.assertFalse(allowed)
        self.assertIn("Rate limit exceeded", message)

if __name__ == '__main__':
    unittest.main()
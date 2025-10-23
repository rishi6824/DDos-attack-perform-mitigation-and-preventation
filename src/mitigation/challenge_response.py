import random
import time
import hashlib
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ChallengeResponse:
    def __init__(self, difficulty=4, timeout=30):
        self.difficulty = difficulty
        self.timeout = timeout
        self.active_challenges = {}
        self.completed_challenges = set()
        
    def generate_challenge(self, client_ip):
        """Generate a proof-of-work challenge"""
        # Remove old challenges
        self._cleanup_challenges()
        
        # Generate random challenge
        challenge = hashlib.sha256(str(random.random()).encode()).hexdigest()[:16]
        prefix = '0' * self.difficulty
        
        self.active_challenges[client_ip] = {
            'challenge': challenge,
            'prefix': prefix,
            'timestamp': time.time(),
            'attempts': 0
        }
        
        logger.debug(f"Generated challenge for {client_ip}: {challenge}")
        return challenge, prefix
    
    def verify_solution(self, client_ip, solution):
        """Verify a challenge solution"""
        if client_ip not in self.active_challenges:
            return False, "No active challenge"
        
        challenge_data = self.active_challenges[client_ip]
        
        # Check timeout
        if time.time() - challenge_data['timestamp'] > self.timeout:
            del self.active_challenges[client_ip]
            return False, "Challenge expired"
        
        # Verify solution
        expected_hash = hashlib.sha256(
            (challenge_data['challenge'] + solution).encode()
        ).hexdigest()
        
        challenge_data['attempts'] += 1
        
        if expected_hash.startswith(challenge_data['prefix']):
            # Valid solution
            del self.active_challenges[client_ip]
            self.completed_challenges.add(client_ip)
            logger.info(f"Challenge completed by {client_ip} in {challenge_data['attempts']} attempts")
            return True, "Challenge completed"
        else:
            return False, "Invalid solution"
    
    def is_verified(self, client_ip):
        """Check if client has completed challenge"""
        if client_ip in self.completed_challenges:
            # Remove from completed after some time
            if time.time() - self.active_challenges.get(client_ip, {}).get('timestamp', 0) > 3600:
                self.completed_challenges.remove(client_ip)
                return False
            return True
        return False
    
    def _cleanup_challenges(self):
        """Clean up expired challenges"""
        current_time = time.time()
        expired_ips = []
        
        for ip, data in self.active_challenges.items():
            if current_time - data['timestamp'] > self.timeout:
                expired_ips.append(ip)
        
        for ip in expired_ips:
            del self.active_challenges[ip]
    
    def get_challenge_stats(self):
        """Get challenge statistics"""
        return {
            'active_challenges': len(self.active_challenges),
            'completed_challenges': len(self.completed_challenges),
            'difficulty': self.difficulty,
            'timeout': self.timeout
        }
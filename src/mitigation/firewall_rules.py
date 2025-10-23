import threading
import time
from src.utils.logger import get_logger

logger = get_logger(__name__)

class FirewallManager:
    def __init__(self):
        self.rules = []
        self.rule_id_counter = 0
        self.rules_lock = threading.Lock()
        
        # Default rules
        self.add_rule("DROP high syn packets", "syn", "drop", threshold=1000)
        self.add_rule("DROP high udp packets", "udp", "drop", threshold=500)
    
    def add_rule(self, description, protocol, action, source_ip=None, threshold=None):
        """Add a firewall rule"""
        with self.rules_lock:
            rule_id = self.rule_id_counter
            self.rule_id_counter += 1
            
            rule = {
                'id': rule_id,
                'description': description,
                'protocol': protocol,
                'action': action,
                'source_ip': source_ip,
                'threshold': threshold,
                'created_at': time.time(),
                'hit_count': 0
            }
            
            self.rules.append(rule)
            logger.info(f"Firewall rule added: {description}")
            
            return rule_id
    
    def remove_rule(self, rule_id):
        """Remove a firewall rule"""
        with self.rules_lock:
            self.rules = [rule for rule in self.rules if rule['id'] != rule_id]
            logger.info(f"Firewall rule removed: {rule_id}")
    
    def evaluate_packet(self, packet_type, source_ip=None, packet_count=0):
        """Evaluate a packet against firewall rules"""
        with self.rules_lock:
            for rule in self.rules:
                if self._matches_rule(rule, packet_type, source_ip, packet_count):
                    rule['hit_count'] += 1
                    logger.debug(f"Firewall rule triggered: {rule['description']}")
                    return rule['action']
            
            return 'allow'
    
    def _matches_rule(self, rule, packet_type, source_ip, packet_count):
        """Check if packet matches a rule"""
        # Protocol match
        if rule['protocol'] != packet_type:
            return False
        
        # Source IP match
        if rule['source_ip'] and rule['source_ip'] != source_ip:
            return False
        
        # Threshold check
        if rule['threshold'] and packet_count < rule['threshold']:
            return False
        
        return True
    
    def get_rules_summary(self):
        """Get summary of firewall rules"""
        with self.rules_lock:
            return {
                'total_rules': len(self.rules),
                'rules': self.rules.copy(),
                'total_hits': sum(rule['hit_count'] for rule in self.rules)
            }
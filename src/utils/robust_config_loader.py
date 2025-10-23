"""
Robust configuration loader with fallbacks
"""

import yaml
import os
from .logger import get_logger

logger = get_logger(__name__)

class RobustConfigLoader:
    def __init__(self, config_dir="config"):
        self.config_dir = config_dir
        self.configs = {}
        self.default_configs = self._get_default_configs()
        
    def _get_default_configs(self):
        """Provide default configurations as fallback"""
        return {
            "attack_profiles.yaml": {
                "attack_profiles": {
                    "syn_flood": {
                        "name": "SYN Flood",
                        "description": "TCP SYN packet flood",
                        "default_threads": 5,
                        "packets_per_thread": 1000,
                        "duration": 30
                    },
                    "http_flood": {
                        "name": "HTTP Flood",
                        "description": "HTTP request flood", 
                        "default_threads": 10,
                        "requests_per_thread": 200,
                        "duration": 30
                    }
                }
            },
            "default.yaml": {
                "project": {
                    "name": "DDoS Lab Project",
                    "version": "1.0.0"
                },
                "detection": {
                    "thresholds": {
                        "syn_flood": 1000,
                        "http_flood": 100
                    }
                }
            }
        }
    
    def load_config(self, config_name, required=True):
        """Load configuration with fallback to defaults"""
        config_path = os.path.join(self.config_dir, config_name)
        
        # Try to load from file first
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r') as file:
                    config = yaml.safe_load(file)
                    self.configs[config_name] = config
                    logger.info(f"Loaded config from file: {config_name}")
                    return config
            except Exception as e:
                logger.warning(f"Error loading {config_name} from file: {e}")
        
        # Fallback to defaults
        if config_name in self.default_configs:
            logger.info(f"Using default configuration for: {config_name}")
            self.configs[config_name] = self.default_configs[config_name]
            return self.default_configs[config_name]
        
        # No config found
        if required:
            raise FileNotFoundError(f"Config not found and no default: {config_name}")
        else:
            logger.warning(f"Config not found and no default: {config_name}")
            return {}
    
    def get_config(self, config_name):
        """Get loaded configuration"""
        return self.configs.get(config_name, {})

import yaml
import os
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ConfigLoader:
    def __init__(self, config_dir="config"):
        self.config_dir = config_dir
        self.configs = {}
        
    def load_config(self, config_name, required=True):
        """Load a YAML configuration file"""
        config_path = os.path.join(self.config_dir, config_name)
        
        if not os.path.exists(config_path):
            if required:
                raise FileNotFoundError(f"Config file not found: {config_path}")
            else:
                logger.warning(f"Config file not found, using defaults: {config_path}")
                return {}
        
        try:
            with open(config_path, 'r') as file:
                config = yaml.safe_load(file)
                self.configs[config_name] = config
                logger.info(f"Loaded config: {config_name}")
                return config
        except Exception as e:
            logger.error(f"Error loading config {config_name}: {e}")
            if required:
                raise
            return {}
    
    def get_config(self, config_name):
        """Get loaded configuration"""
        return self.configs.get(config_name, {})
    
    def save_config(self, config_name, config_data):
        """Save configuration to file"""
        config_path = os.path.join(self.config_dir, config_name)
        
        try:
            with open(config_path, 'w') as file:
                yaml.dump(config_data, file, default_flow_style=False)
            logger.info(f"Saved config: {config_name}")
        except Exception as e:
            logger.error(f"Error saving config {config_name}: {e}")
            raise
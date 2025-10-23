#!/usr/bin/env python3
"""
Test configuration loading and structure
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.utils.config_loader import ConfigLoader
    import yaml
    
    print("🧪 Testing configuration files...")
    
    config_loader = ConfigLoader()
    
    # Test loading each config file
    configs = [
        "default.yaml",
        "attack_profiles.yaml", 
        "mitigation_rules.yaml"
    ]
    
    for config_name in configs:
        try:
            config = config_loader.load_config(config_name)
            print(f"✅ {config_name}: Loaded successfully")
            print(f"   Structure: {list(config.keys()) if config else 'Empty'}")
            
            # Show specific structure for attack_profiles
            if config_name == "attack_profiles.yaml" and 'attack_profiles' in config:
                print(f"   Attack types: {list(config['attack_profiles'].keys())}")
                
        except Exception as e:
            print(f"❌ {config_name}: {e}")
    
    # Test accessing specific values
    print("\n🔍 Testing value access...")
    attack_profiles = config_loader.load_config("attack_profiles.yaml")
    if 'attack_profiles' in attack_profiles:
        syn_profile = attack_profiles['attack_profiles']['syn_flood']
        print(f"✅ SYN Flood config:")
        print(f"   - Threads: {syn_profile.get('default_threads', 'N/A')}")
        print(f"   - Packets per thread: {syn_profile.get('packets_per_thread', 'N/A')}")
        print(f"   - Duration: {syn_profile.get('duration', 'N/A')}")
    
except Exception as e:
    print(f"❌ Configuration test failed: {e}")
    import traceback
    traceback.print_exc()

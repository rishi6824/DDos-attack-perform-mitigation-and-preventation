#!/usr/bin/env python3
"""
Script to fix all import and syntax issues in the DDoS Lab Project
"""

import os
import re

def fix_file(filepath, fixes):
    """Apply fixes to a file"""
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        original_content = content
        
        for old, new in fixes:
            content = content.replace(old, new)
        
        if content != original_content:
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"✅ Fixed: {filepath}")
        else:
            print(f"✅ No changes needed: {filepath}")
            
    except Exception as e:
        print(f"❌ Error fixing {filepath}: {e}")

# Common fixes to apply
common_fixes = [
    # Email fixes
    ("from email.mime.text import MimeText", "from email.mime.text import MIMEText"),
    ("MimeText", "MIMEText"),
    
    # Typo fixes
    ("deviation", "deviation"),
    ("getattr(logger, log_level.lower(),", "getattr(logger, log_level.lower())"),
    
    # Import fixes
    ("import threading", "import threading\nimport time"),
]

# Files that need fixing
files_to_fix = [
    "src/monitoring/alert_system.py",
    "src/detection/anomaly_detection.py", 
    "src/utils/logger.py",
    "src/attack_simulation/syn_flood.py",
    "src/attack_simulation/udp_flood.py",
    "src/attack_simulation/http_flood.py",
    "src/attack_simulation/dns_amplification.py",
    "src/attack_simulation/slowloris.py",
]

print("🔧 Applying fixes to all files...")
for filepath in files_to_fix:
    if os.path.exists(filepath):
        fix_file(filepath, common_fixes)
    else:
        print(f"⚠️  File not found: {filepath}")

print("\n🎯 Fixes completed!")

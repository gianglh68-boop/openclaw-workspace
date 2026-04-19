#!/usr/bin/env python3
"""
Setup Kling AI account with provided keys
"""
import os
import subprocess

def setup_kling():
    """Setup Kling AI account with provided keys"""
    print("Đang setup Kling AI account...")
    
    # Set environment variables
    env = os.environ.copy()
    env['KLING_ACCESS_KEY_ID'] = 'ArdADtKR9maaYDJCeaQ4yAeJtmkJ9faE'
    env['KLING_SECRET_ACCESS_KEY'] = 'ghhCyy3marRNtRYNmb3AbKJ93LLCeeJC'
    
    # Try to bind account
    result = subprocess.run([
        "node", 
        "scripts/kling.mjs", 
        "account"
    ], capture_output=True, text=True, cwd="/Users/giangmy/.openclaw/workspace/skills/klingai", env=env)
    
    print(result.stdout)
    if result.stderr:
        print("Error:", result.stderr)
    
    # Check if credentials were saved
    cred_file = os.path.expanduser("~/.config/kling/.credentials")
    if os.path.exists(cred_file):
        print("✅ Credentials đã được lưu!")
        return True
    else:
        print("❌ Credentials chưa được lưu")
        return False

if __name__ == "__main__":
    print("=== Setup Kling AI Account ===")
    setup_kling()
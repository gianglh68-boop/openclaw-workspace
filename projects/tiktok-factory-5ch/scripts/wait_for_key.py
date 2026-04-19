#!/usr/bin/env python3
"""
Script chờ anh Giang cung cấp SiliconFlow key
"""
import os
import json

def wait_for_key():
    """Wait for user to provide key"""
    print("Vui lòng cung cấp SiliconFlow key thật...")
    
    # Read current config
    config_file = os.path.join(os.path.dirname(__file__), "..", "config.json")
    with open(config_file, "r") as f:
        config = json.load(f)
    
    new_key = input("Nhập SiliconFlow key mới: ").strip()
    
    # Update config
    config["SILICONFLOW_KEY"] = new_key
    
    with open(config_file, "w") as f:
        json.dump(config, f, indent=2)
    
    print(f"✅ Đã cập nhật key: {new_key[:10]}...")
    return new_key

if __name__ == "__main__":
    print("=== Chờ cung cấp SiliconFlow Key ===")
    wait_for_key()
#!/usr/bin/env python3
"""
Test script cho SiliconFlow API với model video generation
"""
import os
import json

# Load config
config_file = os.path.join(os.path.dirname(__file__), "..", "config.json")
with open(config_file, "r") as f:
    config = json.load(f)

SILICONFLOW_KEY = config.get("SILICONFLOW_KEY", "test-key")

def test_siliconflow():
    """Test SiliconFlow API với model video"""
    url = "https://api.siliconflow.cn/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {SILICONFLOW_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "tencent/hunyuan-video",
        "messages": [
            {
                "role": "user",
                "content": "a beautiful sunset"
            }
        ],
        "max_tokens": 100
    }
    
    try:
        import requests
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        
        if response.status_code == 200:
            print("✅ SiliconFlow Video API OK")
            return True
        else:
            print(f"❌ SiliconFlow Video API Error - Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

if __name__ == "__main__":
    print("Testing SiliconFlow Hunyuan Video API...")
    test_siliconflow()
#!/usr/bin/env python3
"""
Test SiliconFlow API với đúng endpoint
"""
import os
import json
import requests

# Load config
config_file = os.path.join(os.path.dirname(__file__), "..", "config.json")
with open(config_file, "r") as f:
    config = json.load(f)

SILICONFLOW_KEY = config.get("SILICONFLOW_KEY", "")

def test_siliconflow():
    """Test SiliconFlow API với đúng endpoint"""
    print("Testing SiliconFlow API với đúng endpoint...")
    
    # Try with different endpoints
    endpoints = [
        "https://api.siliconflow.cn/v1/chat/completions",
        "https://api.siliconflow.cn/v1/video/generate",
        "https://api.siliconflow.cn/v1/audio/generate"
    ]
    
    for url in endpoints:
        try:
            headers = {
                "Authorization": f"Bearer {SILICONFLOW_KEY}",
                "Content-Type": "application/json"
            }
            
            if "video" in url:
                payload = {
                    "model": "tencent/hunyuan-video",
                    "messages": [{"role": "user", "content": "test"}],
                    "max_tokens": 100
                }
            elif "audio" in url:
                payload = {
                    "model": "tencent/hunyuan-audio",
                    "messages": [{"role": "user", "content": "test"}],
                    "max_tokens": 100
                }
            else:
                payload = {
                    "model": "deepseek-ai/deepseek-rp",
                    "messages": [{"role": "user", "content": "Hello"}],
                    "max_tokens": 100
                }
            
            print(f"\nTesting {url}")
            response = requests.post(url, headers=headers, json=payload, timeout=10)
            
            if response.status_code == 200:
                print(f"✅ SiliconFlow API OK với endpoint: {url}")
                return True
            else:
                print(f"❌ SiliconFlow API Error: {response.status_code}")
                print(f"   Response: {response.text}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")
    
    return False

if __name__ == "__main__":
    print("=== Test SiliconFlow Endpoint ===")
    test_siliconflow()
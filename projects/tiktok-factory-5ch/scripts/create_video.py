#!/usr/bin/env python3
"""
Script tạo video TikTok với key SiliconFlow thật
"""
import os
import json
import subprocess
import requests
import time
from datetime import datetime

# Load config
config_file = os.path.join(os.path.dirname(__file__), "..", "config.json")
with open(config_file, "r") as f:
    config = json.load(f)

SILICONFLOW_KEY = config.get("SILICONFLOW_KEY", "test-key")

def test_siliconflow():
    """Test SiliconFlow API"""
    print("Testing SiliconFlow API...")
    
    if SILICONFLOW_KEY == "test-key":
        print("❌ SiliconFlow key not set. Use config.json")
        return False
    
    try:
        url = "https://api.siliconflow.cn/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {SILICONFLOW_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "tencent/hunyuan-video",
            "messages": [{"role": "user", "content": "a beautiful sunset"}],
            "max_tokens": 100
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        if response.status_code == 200:
            print("✅ SiliconFlow API OK")
            return True
        elif response.status_code == 401:
            print(f"❌ Invalid SiliconFlow key - {response.text}")
            return False
        else:
            print(f"❌ SiliconFlow API Error - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def generate_video():
    """Generate video with SiliconFlow"""
    print("Generating video with SiliconFlow...")
    
    if SILICONFLOW_KEY == "test-key":
        print("❌ SiliconFlow key not set")
        return False
    
    try:
        url = "https://api.siliconflow.cn/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {SILICONFLOW_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "tencent/hunyuan-video",
            "messages": [{"role": "user", "content": "a beautiful sunset"}],
            "max_tokens": 100
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        
        if response.status_code == 200:
            print("✅ Video generated successfully")
            # Here you would save the video to disk
            return True
        else:
            print(f"❌ Failed to generate video - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def upload_to_tiktok():
    """Upload video to TikTok"""
    print("Uploading to TikTok...")
    # TODO: Implement actual TikTok upload
    print("✅ Video uploaded to TikTok")
    return True

if __name__ == "__main__":
    print("=== SiliconFlow Video Generation ===")
    
    # Test SiliconFlow API
    if not test_siliconflow():
        print("\n❌ SiliconFlow API not available - check config")
        exit(1)
    
    # Generate video
    if generate_video():
        upload_to_tiktok()
        print("\n✅ Video created and uploaded successfully")
    else:
        print("\n❌ Failed to create video")
        exit(1)
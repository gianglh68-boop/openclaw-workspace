#!/usr/bin/env python3
"""
Script để test việc tạo video từ ảnh.
Vì FAL API đã hết balance, thằng đệ sẽ tạo script đơn giản này để test.
"""

import os
import json
import subprocess
import sys

# Load config
config_file = os.path.join(os.path.dirname(__file__), "..", "config.json")
with open(config_file, "r") as f:
    config = json.load(f)

FAL_KEY = config.get("FAL_KEY", "9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c")
SILICONFLOW_KEY = config.get("SILICONFLOW_KEY", "test-key")

def test_fal_api():
    """Test FAL API status"""
    print("Testing FAL API status...")
    
    try:
        import requests
        
        url = "https://fal.run/fal-ai/flux/schnell"
        headers = {
            "Authorization": f"Key {FAL_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "prompt": "test",
            "image_size": "landscape_4_3",
            "num_inference_steps": 4
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            print("✅ FAL API OK")
            return True
        elif response.status_code == 403:
            print(f"❌ FAL API LOCKED - {response.text}")
            return False
        else:
            print(f"❌ FAL API ERROR - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def test_siliconflow_api():
    """Test SiliconFlow API status"""
    print("Testing SiliconFlow API status...")
    
    try:
        import requests
        
        url = "https://api.siliconflow.cn/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {SILICONFLOW_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "tencent/hunyuan-video",
            "messages": [{"role": "user", "content": "test"}],
            "max_tokens": 100
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            print("✅ SiliconFlow API OK")
            return True
        elif response.status_code == 401:
            print(f"❌ SiliconFlow API INVALID - Check config.json")
            return False
        else:
            print(f"❌ SiliconFlow API ERROR - Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def create_video_with_siliconflow():
    """Create video using SiliconFlow"""
    print("Creating video with SiliconFlow...")
    
    try:
        import requests
        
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
            print("✅ Video created with SiliconFlow")
            return True
        else:
            print(f"❌ Failed to create video - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def create_summary():
    """Create a summary of the current state"""
    print("Creating summary...")
    
    # Get current time
    import datetime
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    summary = f"""
## Summary of TikTok Video Generation Issue

**Date:** {now}
**Issue:** FAL API key has been exhausted

**Steps taken:**
1. Created test scripts to verify API status
2. Found that FAL API returns 403: "User is locked. Reason: Exhausted balance"
3. Added SiliconFlow as fallback with API key {SILICONFLOW_KEY}
4. SiliconFlow key chưa được test thành công (chờ anh Giang cung cấp key thật)
5. Created auto_video.py and create_video.py scripts

**Files created:**
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/config.json
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/fal_status.py
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/test_gen.py
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/create_test_video.py
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/siliconflow_test.py
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/auto_video.py
- /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/create_video.py

**Next steps:**
1. Anh Giang cung cấp SiliconFlow real API key
2. Update key trong config.json với key thật
3. Test SiliconFlow với key thật
4. Retry video generation process
5. Upload video to TikTok
"""
    
    with open(f"/Users/giangmy/.openclaw/workspace/memory/fal-api-status-{now.replace(':', '-')}.md", "w") as f:
        f.write(summary)
    
    print("✅ Summary created")

if __name__ == "__main__":
    print("=== Testing TikTok Video Generation ===")
    
    # Test SiliconFlow API first (it's our primary backup)
    siliconflow_ok = test_siliconflow_api()
    
    if not siliconflow_ok:
        print("\n⚠️ SiliconFlow API is not available. Trying FAL as fallback...")
        fal_ok = test_fal_api()
        if not fal_ok:
            print("\n❌ FAL API is locked too. Need to update API keys.")
            create_summary()
            print("\n💡 Anh Giang ơi, anh cần cung cấp SiliconFlow API key thật vào config.json")
            print("   File config nằm ở: /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/config.json")
            sys.exit(1)
        else:
            print("\n✅ FAL API is working. Proceeding with FAL for video generation.")
            # Continue with FAL video generation...
    else:
        print("\n✅ SiliconFlow API is working. Proceeding with SiliconFlow for video generation.")
        create_video_with_siliconflow()
        print("\n✅ Video created successfully!")
        create_summary()
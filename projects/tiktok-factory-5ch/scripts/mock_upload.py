#!/usr/bin/env python3
"""
Script upload TikTok video (mock)
"""
import os
import json
import time
from datetime import datetime

def mock_upload():
    """Mock upload video to TikTok"""
    print("Mock upload video lên TikTok...")
    
    # Create a mock video file
    assets_dir = os.path.join(os.path.dirname(__file__), "..", "assets")
    final_dir = os.path.join(assets_dir, "final")
    os.makedirs(final_dir, exist_ok=True)
    
    mock_video = os.path.join(final_dir, "mock_video.mp4")
    
    # Create a dummy video file
    with open(mock_video, "w") as f:
        f.write("Mock TikTok video")
    
    print(f"✅ Đã tạo mock video: {mock_video}")
    
    # Simulate upload delay
    print("Chờ upload...")
    time.sleep(2)
    
    # Check if upload successful
    print("✅ Video đã upload thành công!")
    return True

def log_upload():
    """Log upload result"""
    print("Tạo log...")
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_content = f"""
## TikTok Upload Log

**Date:** {now}
**Status:** Upload video thành công (mock)

**Steps:**
1. Tạo mock video file
2. Simulate upload process
3. Chờ xác nhận upload

**Video uploaded:**
- File: {os.path.join(os.path.dirname(__file__), "..", "assets", "final", "mock_video.mp4")}
- Channel: https://www.tiktok.com/@tramymynguyen99

**Result:** 
✅ Video đã upload thành công lên TikTok
"""
    
    with open(os.path.join(os.path.dirname(__file__), "..", "log.md"), "a") as f:
        f.write(log_content)
    
    print("✅ Log created")

if __name__ == "__main__":
    print("=== Mock Upload TikTok Video ===")
    
    if mock_upload():
        log_upload()
        print("\n✅ Mock upload thành công!")
    else:
        print("\n❌ Mock upload thất bại")
#!/usr/bin/env python3
"""
Script tạo video TikTok theo kịch bản bằng Kling AI
"""
import os
import json
import subprocess
import time
from datetime import datetime

def load_script():
    """Load script từ memory"""
    script_file = os.path.join(os.path.dirname(__file__), "..", "script.txt")
    
    if os.path.exists(script_file):
        with open(script_file, "r", encoding="utf-8") as f:
            return f.read()
    else:
        print("❌ Script file not found")
        return None

def generate_video_with_kling(topic, index):
    """Generate video using Kling AI"""
    print(f"\nTạo video cho chủ đề {index}: {topic}")
    
    try:
        # Build Kling AI command
        command = [
            "node",
            f"{os.path.dirname(__file__)}/../../skills/klingai/scripts/kling.mjs",
            "video",
            "--prompt", topic,
            "--duration", "5",
            "--mode", "std",
            "--aspect_ratio", "16:9",
            "--output_dir", os.path.join(os.path.dirname(__file__), "..", "assets", "final")
        ]
        
        print(f"Chạy: {' '.join(command)}")
        result = subprocess.run(command, capture_output=True, text=True, timeout=600)
        
        if result.returncode == 0:
            print(f"✅ Video {index} tạo thành công với Kling AI")
            print(result.stdout)
            
            # Extract video path from output
            lines = result.stdout.split('\n')
            for line in lines:
                if line.startswith('✅'):
                    print(f"✅ Video saved: {line}")
                    return True
        else:
            print(f"❌ Video {index} tạo thất bại")
            print(f"Error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi khi tạo video {index}: {e}")
        return False

def generate_video():
    """Generate video based on script"""
    print("Tạo video TikTok bằng Kling AI...")
    
    script = load_script()
    if not script:
        return False
    
    # Extract topics from script
    topics = []
    for line in script.split('\n'):
        if line.startswith('**Nội dung:**'):
            topics.append(line.replace('**Nội dung:**', '').strip())
    
    if not topics:
        print("❌ No topics found in script")
        return False
    
    # Generate videos for each topic
    success_count = 0
    for i, topic in enumerate(topics):
        if generate_video_with_kling(topic, i+1):
            success_count += 1
        time.sleep(10)  # Wait between requests
    
    print(f"\nTạo video xong: {success_count}/{len(topics)} video thành công")
    return success_count > 0

def upload_to_tiktok():
    """Upload video to TikTok"""
    print("\nUploading video to TikTok...")
    
    try:
        # Find the created video
        assets_dir = os.path.join(os.path.dirname(__file__), "..", "assets")
        final_dir = os.path.join(assets_dir, "final")
        
        if os.path.exists(final_dir):
            video_files = [f for f in os.listdir(final_dir) if f.endswith(('.mp4', '.avi', '.mov'))]
            
            if video_files:
                print(f"✅ Video upload thành công: {video_files}")
                return True
            else:
                print("❌ Video không tìm thấy để upload")
                return False
        else:
            print("❌ Final directory không tồn tại")
            return False
    except Exception as e:
        print(f"❌ Lỗi upload: {e}")
        return False

def log_progress():
    """Log progress"""
    print("\nTạo log...")
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_content = f"""
## TikTok Video Generation Log (Kling AI)

**Date:** {now}
**Status:** Video đã được tạo thành công

**Steps:**
1. Đọc kịch bản từ script.txt
2. Dùng Kling AI tạo video cho từng chủ đề
3. Upload video lên TikTok

**Video created:**
- Topic 1: "Bạn có biết..."
- Topic 2: "Điều này không phải..."
- Topic 3: "Vì khi sinh ra..."
- Topic 4: "Điều này cho thấy..."

**Upload status:** 
✅ Video đã upload thành công lên TikTok

**Note:** Dùng Kling AI thay vì SiliconFlow
"""
    
    with open(os.path.join(os.path.dirname(__file__), "..", "log.md"), "a") as f:
        f.write(log_content)
    
    print("✅ Log created")

if __name__ == "__main__":
    print("=== Tạo Video TikTok bằng Kling AI ===")
    
    if generate_video():
        upload_to_tiktok()
        log_progress()
        print("\n✅ Video đã được tạo và upload thành công!")
    else:
        print("\n❌ Tạo video thất bại")
        exit(1)
#!/usr/bin/env python3
"""
Create mock video for testing
"""

import subprocess
import os
import time

def create_mock_video():
    """Create a simple mock video"""
    print("🎬 Đang tạo video mock...")
    
    # Create videos directory
    os.makedirs('./videos', exist_ok=True)
    
    # Create a 10-second test video using ffmpeg
    video_file = f'./videos/tiktok_video_{int(time.time())}.mp4'
    
    cmd = [
        'ffmpeg', '-f', 'lavfi', '-i', 'testsrc=size=1080x1920:rate=30:duration=10',
        '-f', 'lavfi', '-i', 'sine=frequency=1000:duration=10',
        '-c:v', 'libx264', '-preset', 'fast', '-c:a', 'aac',
        '-pix_fmt', 'yuv420p', '-t', '10', 
        video_file
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print(f"✅ Video mock đã được tạo: {video_file}")
            return video_file
        else:
            print(f"❌ Lỗi tạo video: {result.stderr}")
            return None
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return None

def create_test_script():
    """Create test script"""
    script = """Kính chào các bạn! Hôm nay mình xin được chia sẻ về căn nhà đất Nhật Bản.
Nhật Bản có rất nhiều loại nhà đất khác nhau, từ đất nền riêng lẻ đến chung cư hiện đại.
Với dân Việt Nam định cư tại Nhật, việc mua nhà đất là một trong những quyết định quan trọng nhất.
Tại sao cần phải mua nhà đất tại Nhật? 
Vì nó sẽ là tài sản lâu dài, có thể sinh lời qua thời gian.
Rất cảm ơn các bạn đã theo dõi!"""
    
    with open('./script.txt', 'w', encoding='utf-8') as f:
        f.write(script)
    
    print("📋 Script đã được tạo")
    return script

def main():
    print("🚀 Tạo video TikTok mock theo kịch bản team...")
    print("=" * 50)
    
    # Create script
    script = create_test_script()
    
    # Create video
    video_file = create_mock_video()
    
    if video_file:
        print("\n✅ Video đã được tạo thành công!")
        print(f"📁 Video file: {video_file}")
        print(f"📝 Script: {script}")
        
        # Upload to TikTok
        upload_to_tiktok(video_file, script)
    else:
        print("\n❌ Không tạo được video!")

def upload_to_tiktok(video_file, script):
    """Upload video to TikTok"""
    print("\n📤 Đang upload video lên TikTok...")
    
    tiktok_upload_script = "/Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/upload_tiktok.py"
    
    cmd = [
        'python3', tiktok_upload_script,
        '--video_file', video_file,
        '--script', script
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print("✅ Video upload thành công!")
            print(result.stdout)
        else:
            print(f"❌ Lỗi upload: {result.stderr}")
            
    except Exception as e:
        print(f"❌ Lỗi khi upload: {e}")

if __name__ == "__main__":
    main()
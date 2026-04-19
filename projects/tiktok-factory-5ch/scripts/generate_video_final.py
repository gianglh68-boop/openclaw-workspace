#!/usr/bin/env python3
"""
Tạo video TikTok bằng Kling AI
"""

import os
import json
import requests
import time
import subprocess
import sys

def load_credentials():
    """Load Kling AI credentials"""
    cred_file = os.path.expanduser('~/.config/kling/.credentials')
    if not os.path.exists(cred_file):
        print("❌ Credentials file not found!")
        return None
    
    with open(cred_file, 'r') as f:
        return json.load(f)

def create_script():
    """Tạo kịch bản video"""
    script = """Kính chào các bạn! Hôm nay mình xin được chia sẻ về căn nhà đất Nhật Bản.
Nhật Bản có rất nhiều loại nhà đất khác nhau, từ đất nền riêng lẻ đến chung cư hiện đại.
Với dân Việt Nam định cư tại Nhật, việc mua nhà đất là một trong những quyết định quan trọng nhất.
Tại sao cần phải mua nhà đất tại Nhật? 
Vì nó sẽ là tài sản lâu dài, có thể sinh lời qua thời gian.
Rất cảm ơn các bạn đã theo dõi!"""
    return script

def generate_video_with_fal(script):
    """Tạo video với FAL API"""
    print("🎬 Đang tạo video với FAL API...")
    
    fal_key = "9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c"
    
    headers = {
        "Authorization": f"Bearer {fal_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "prompt": f"Tạo một video ngắn hấp dẫn về: {script}",
        "model": "kling",
        "num_inference_steps": 30
    }
    
    try:
        response = requests.post(
            "https://api.nvcf.nvidia.com/v2/fal/generate/kling",
            headers=headers,
            json=payload,
            verify=False,
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            video_url = result.get('video_url', '')
            print(f"✅ Video tạo thành công!")
            print(f"Video URL: {video_url}")
            
            if video_url:
                # Download video
                video_response = requests.get(video_url, verify=False)
                video_filename = f"video_{int(time.time())}.mp4"
                with open(video_filename, 'wb') as f:
                    f.write(video_response.content)
                print(f"✅ Video đã được download: {video_filename}")
                return video_filename
        else:
            print(f"❌ Lỗi FAL API: {response.text}")
            
    except Exception as e:
        print(f"❌ Lỗi khi tạo video với FAL: {e}")
    
    return None

def generate_video_with_kling(script):
    """Tạo video với Kling AI (local)"""
    print("🎬 Đang tạo video với Kling AI...")
    
    credentials = load_credentials()
    if not credentials:
        print("❌ Không có credentials!")
        return None
    
    # Test credentials
    kling_access_key = credentials.get('KLING_ACCESS_KEY_ID')
    kling_secret_key = credentials.get('KLING_SECRET_ACCESS_KEY')
    
    # Create video command
    cmd = [
        'node', 'scripts/kling.mjs', 'video',
        '--prompt', script,
        '--output_dir', './videos',
        '--name', f'video_{int(time.time())}'
    ]
    
    env = os.environ.copy()
    env['KLING_ACCESS_KEY_ID'] = kling_access_key
    env['KLING_SECRET_ACCESS_KEY'] = kling_secret_key
    env['KLING_BASE_URL'] = 'https://kling.ai'
    
    try:
        result = subprocess.run(
            cmd,
            env=env,
            cwd='/Users/giangmy/.openclaw/workspace/skills/klingai',
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            print("✅ Kling AI video tạo thành công!")
            print(result.stdout)
            
            # Find created video
            videos_dir = './videos'
            if os.path.exists(videos_dir):
                video_files = [f for f in os.listdir(videos_dir) if f.endswith('.mp4')]
                if video_files:
                    video_filename = os.path.join(videos_dir, video_files[0])
                    print(f"✅ Video đã được tạo: {video_filename}")
                    return video_filename
        else:
            print(f"❌ Lỗi Kling AI: {result.stderr}")
            
    except Exception as e:
        print(f"❌ Lỗi khi tạo video với Kling AI: {e}")
    
    return None

def main():
    print("🚀 Bắt đầu tạo video TikTok...")
    print("=" * 50)
    
    # Create output directory
    os.makedirs('./videos', exist_ok=True)
    
    # Create script
    script = create_script()
    print(f"📋 Script: {script[:100]}...")
    
    # Try Kling AI first (better quality)
    video_file = generate_video_with_kling(script)
    
    # If Kling AI fails, try FAL
    if not video_file:
        print("\n🔄 Thử FAL API...")
        video_file = generate_video_with_fal(script)
    
    if video_file:
        print("\n✅ Video đã được tạo thành công!")
        print(f"📁 Video file: {video_file}")
        
        # Upload to TikTok
        upload_to_tiktok(video_file)
    else:
        print("\n❌ Không tạo được video!")
        print("Vui lòng kiểm tra API keys và thử lại.")

def upload_to_tiktok(video_file):
    """Upload video to TikTok"""
    print("\n📤 Đang upload video lên TikTok...")
    
    tiktok_upload_script = "/Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/upload_tiktok.py"
    
    cmd = [
        'python3', tiktok_upload_script,
        '--video_file', video_file,
        '--script', create_script()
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
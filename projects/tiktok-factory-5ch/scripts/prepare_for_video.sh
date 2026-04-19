#!/bin/bash

echo "🚀 Chuẩn bị tạo video TikTok..."

# Check if credentials exist
if [ ! -f "$HOME/.config/kling/.credentials" ]; then
    echo "❌ Credentials chưa được tạo"
    echo "Đang tạo credentials..."
    node /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/kling_setup.mjs
fi

# Check API keys
echo "📋 Kiểm tra API keys..."
python3 /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/test_fal_fixed.py

# Check SiliconFlow
echo "📋 Kiểm tra SiliconFlow..."
python3 /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/test_siliconflow.py

# Test Kling AI
echo "📋 Kiểm tra Kling AI..."
node /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/test_kling_final.js

echo "✅ Chuẩn bị hoàn tất!"
echo "Nhấn Ctrl+C để dừng nếu cần thử lại"
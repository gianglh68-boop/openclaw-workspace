#!/usr/bin/env python3
"""Create script for TikTok video"""

# Generate a simple script
script = """Kính chào các bạn! Hôm nay mình xin được chia sẻ về căn nhà đất Nhật Bản.
Nhật Bản có rất nhiều loại nhà đất khác nhau, từ đất nền riêng lẻ đến chung cư hiện đại.
Với dân Việt Nam định cư tại Nhật, việc mua nhà đất là một trong những quyết định quan trọng nhất.
Tại sao cần phải mua nhà đất tại Nhật? 
Vì nó sẽ là tài sản lâu dài, có thể sinh lời qua thời gian.
Rất cảm ơn các bạn đã theo dõi!"""

with open("script.txt", "w", encoding='utf-8') as f:
    f.write(script)

print("✅ Script đã được tạo: script.txt")
print(f"📋 Script: {script}")
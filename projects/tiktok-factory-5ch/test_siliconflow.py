#!/usr/bin/env python3
import requests
import json

# Test SiliconFlow API
SILICONFLOW_KEY = "sk-zcfgxkizlhtjhcvjlceumqfjicopyybactzzfjkozdoxsodn"

headers = {
    "Authorization": f"Bearer {SILICONFLOW_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": "tencent/hunyuan-video",
    "prompt": "Tạo một video ngắn về nhà đất Nhật Bản",
    "max_tokens": 200
}

print("Đang test SiliconFlow API...")
response = requests.post(
    "https://api.siliconflow.cn/v1/chat/completions",
    headers=headers,
    json=payload,
    timeout=60
)

print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("✅ SiliconFlow API hoạt động!")
    result = response.json()
    print(f"Response: {result}")
else:
    print(f"❌ Lỗi: {response.text}")
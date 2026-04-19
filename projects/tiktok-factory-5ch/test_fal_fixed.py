#!/usr/bin/env python3
import requests
import json

# Test FAL API với đúng endpoint
FAL_KEY = "9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c"

headers = {
    "Authorization": f"Bearer {FAL_KEY}",
    "Content-Type": "application/json"
}

# Correct endpoint for FAL
payload = {
    "prompt": "Tạo một video ngắn về nhà đất Nhật Bản",
    "model": "kling",
    "num_inference_steps": 30
}

print("Đang test FAL API với đúng endpoint...")
response = requests.post(
    "https://api.nvcf.nvidia.com/v2/fal/generate/kling",
    headers=headers,
    json=payload,
    verify=False,  # Ignore SSL for testing
    timeout=60
)

print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("✅ FAL API hoạt động!")
    result = response.json()
    print(f"Result: {json.dumps(result, indent=2)}")
else:
    print(f"❌ Lỗi: {response.text}")
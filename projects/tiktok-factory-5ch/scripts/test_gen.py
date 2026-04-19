import requests
import json

print("Testing FAL API...")

url = "https://fal.run/fal-ai/flux/schnell"
headers = {
    "Authorization": f"Key 9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c",
    "Content-Type": "application/json"
}
payload = {
    "prompt": "a beautiful sunset",
    "image_size": "landscape_4_3",
    "num_inference_steps": 4
}

try:
    response = requests.post(url, headers=headers, json=payload, timeout=30)
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
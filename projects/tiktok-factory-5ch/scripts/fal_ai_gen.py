import os
import requests
import json
import sys

FAL_KEY = "9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c"

def generate_image(prompt):
    url = "https://fal.run/fal-ai/flux/schnell"
    headers = {
        "Authorization": f"Key {FAL_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "prompt": prompt,
        "image_size": "landscape_4_3",
        "num_inference_steps": 4
    }
    response = requests.post(url, headers=headers, json=payload)
    return response.json()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        result = generate_image(sys.argv[1])
        print(json.dumps(result))

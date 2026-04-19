import os
import requests
import json
import time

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

def extract_image_url(response_json):
    if 'images' in response_json and len(response_json['images']) > 0:
        return response_json['images'][0]['url']
    elif 'data' in response_json and len(response_json['data']) > 0:
        return response_json['data'][0]['url']
    return None

def call_fal_api(prompt, max_retries=3, delay=5):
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
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 429:
                print(f"API limit exceeded. Waiting {delay} seconds before retry {attempt+1}/{max_retries}")
                time.sleep(delay)
                continue
            else:
                print(f"Error {response.status_code}: {response.text}")
                time.sleep(delay)
        except requests.Timeout:
            print(f"Timeout on attempt {attempt+1}, retrying...")
            time.sleep(delay)
        except Exception as e:
            print(f"Exception: {e}")
            time.sleep(delay)
    
    return None

if __name__ == "__main__":
    if len(sys.argv) > 1:
        prompt = ' '.join(sys.argv[1:])
        print(f"Generating image with prompt: {prompt}")
        
        response = call_fal_api(prompt)
        
        if response:
            image_url = extract_image_url(response)
            if image_url:
                print(json.dumps({"success": True, "image_url": image_url}))
            else:
                print(json.dumps({"success": False, "error": "No image URL found in response"}))
        else:
            print(json.dumps({"success": False, "error": "Failed to generate image"}))
    else:
        print("Usage: python video_gen.py \"prompt for image generation\"")
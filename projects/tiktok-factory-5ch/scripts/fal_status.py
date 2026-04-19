import requests
import json
import os

FAL_KEY = os.getenv("FAL_KEY", "9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c")

def check_fal_status():
    url = "https://fal.run/fal-ai/flux/schnell"
    headers = {
        "Authorization": f"Key {FAL_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "prompt": "test",
        "image_size": "landscape_4_3",
        "num_inference_steps": 1
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        status_code = response.status_code
        response_text = response.text
        
        if status_code == 200:
            print(f"FAL API OK - Status: {status_code}")
            return True
        elif status_code == 403:
            if "Exhausted balance" in response_text:
                print(f"FAL API LOCKED - Status: {status_code}, Reason: {response_text}")
                return False
            elif "User is locked" in response_text:
                print(f"FAL API LOCKED - Status: {status_code}, Reason: {response_text}")
                return False
            else:
                print(f"FAL API ERROR - Status: {status_code}, Reason: {response_text}")
                return False
        else:
            print(f"FAL API ERROR - Status: {status_code}, Reason: {response_text}")
            return False
    except Exception as e:
        print(f"Exception when testing FAL API: {e}")
        return False

if __name__ == "__main__":
    check_fal_status()
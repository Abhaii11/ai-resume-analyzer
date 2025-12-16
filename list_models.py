#!/usr/bin/env python3
"""
List available Gemini models
"""

import requests
import os
from dotenv import load_dotenv
import json

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# List models endpoint
list_models_url = f"https://generativelanguage.googleapis.com/v1/models?key={GEMINI_API_KEY}"

print("Fetching available models...")
print(f"URL: {list_models_url}\n")

try:
    response = requests.get(list_models_url, timeout=10)
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Available Models:\n")
        
        if 'models' in data:
            for model in data['models']:
                print(f"Model Name: {model.get('name')}")
                print(f"Display Name: {model.get('displayName')}")
                print(f"Description: {model.get('description')}")
                print(f"Input Token Limit: {model.get('inputTokenLimit')}")
                print(f"Output Token Limit: {model.get('outputTokenLimit')}")
                print(f"Supported Methods: {model.get('supportedGenerationMethods')}")
                print("-" * 70)
        else:
            print("No models found in response")
            print(json.dumps(data, indent=2))
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"❌ Error: {str(e)}")

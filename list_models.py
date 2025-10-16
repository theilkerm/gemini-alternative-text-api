"""
Script to list all available Gemini models for your API key.
This helps identify which models support vision/image understanding.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("ERROR: GEMINI_API_KEY not found in .env file")
    exit(1)

# Configure the API
genai.configure(api_key=GEMINI_API_KEY)

print("=" * 80)
print("AVAILABLE GEMINI MODELS")
print("=" * 80)
print()

try:
    models = genai.list_models()
    
    vision_models = []
    text_models = []
    
    for model in models:
        model_name = model.name
        supported_methods = model.supported_generation_methods
        
        # Check if the model supports generateContent (required for our use case)
        if 'generateContent' in supported_methods:
            # Check if it's a vision model (supports image input)
            if hasattr(model, 'input_token_limit') or 'vision' in model_name.lower() or 'gemini-1.5' in model_name or 'gemini-pro' in model_name:
                vision_models.append({
                    'name': model_name,
                    'display_name': model.display_name if hasattr(model, 'display_name') else model_name,
                    'methods': supported_methods
                })
            else:
                text_models.append({
                    'name': model_name,
                    'display_name': model.display_name if hasattr(model, 'display_name') else model_name,
                    'methods': supported_methods
                })
    
    print("VISION MODELS (Support images):")
    print("-" * 80)
    if vision_models:
        for model in vision_models:
            print(f"[+] {model['name']}")
            print(f"    Display Name: {model['display_name']}")
            print(f"    Methods: {', '.join(model['methods'])}")
            print()
    else:
        print("No vision models found with generateContent support.")
        print()
    
    print("TEXT-ONLY MODELS:")
    print("-" * 80)
    if text_models:
        for model in text_models:
            print(f"[-] {model['name']}")
            print(f"  Display Name: {model['display_name']}")
            print(f"  Methods: {', '.join(model['methods'])}")
            print()
    
    print("=" * 80)
    print("RECOMMENDED MODEL FOR ALT TEXT GENERATION:")
    print("-" * 80)
    if vision_models:
        recommended = vision_models[0]['name']
        # Remove 'models/' prefix if present for use in code
        clean_name = recommended.replace('models/', '')
        print(f"Use: {clean_name}")
        print(f"\nUpdate your main.py line 108 to:")
        print(f"model = genai.GenerativeModel('{clean_name}')")
    else:
        print("ERROR: No suitable vision models found!")
    print("=" * 80)
    
except Exception as e:
    print(f"ERROR: Failed to list models: {e}")
    print()
    print("Possible issues:")
    print("1. Invalid GEMINI_API_KEY")
    print("2. API key doesn't have proper permissions")
    print("3. Network connectivity issues")


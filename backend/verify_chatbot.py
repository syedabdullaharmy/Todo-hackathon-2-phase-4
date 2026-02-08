import asyncio
import os
import sys
sys.path.append(os.getcwd())

from app.core.config import settings
import google.generativeai as genai

async def list_models():
    print(f"Checking models with API Key: {settings.GEMINI_API_KEY[:5]}...")
    genai.configure(api_key=settings.GEMINI_API_KEY)
    
    try:
        print("Listing available models:")
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"- {m.name}")
                
        # Try generation with gemini-2.0-flash as fallback test
        print("\nTesting with gemini-2.0-flash:")
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content("Hi")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"\nError: {str(e)}")

if __name__ == "__main__":
    asyncio.run(list_models())

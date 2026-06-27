import os
from dotenv import load_dotenv, find_dotenv
from google import genai

# This will find the .env file even if it's in a slightly different place
load_dotenv(find_dotenv())

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("CRITICAL ERROR: API Key is still empty!")
else:
    print("API Key loaded successfully!")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.0-flash", 
        contents="Give me a one-sentence tip for healthy skin."
    )
    print(f"Gemini says: {response.text}")


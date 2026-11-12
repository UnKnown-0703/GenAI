from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

# Step 1: Load API key from .env
load_dotenv()

# Step 2: Read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Step 3: Initialize Gemini client
client = genai.Client(api_key=api_key)

# Step 4: Make first LLM call
# As documented in the lab guide, if the primary model is busy/unavailable, fall back to an active flash model
model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
try:
    response = client.models.generate_content(
        model=model,
        contents="What is Artificial Intelligence? Explain in simple words.",
        config=types.GenerateContentConfig(
            http_options=types.HttpOptions(timeout=7000)
        )
    )
except Exception:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="What is Artificial Intelligence? Explain in simple words."
    )

# Step 5: Display response
print("\nLLM Response:")
print(response.text)

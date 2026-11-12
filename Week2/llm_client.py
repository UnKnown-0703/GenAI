import os
from abc import ABC, abstractmethod

import requests
from google import genai
from google.genai import types


# Common interface
class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt):
        pass


# Gemini cloud provider
class GeminiProvider(LLMProvider):
    def __init__(self, api_key, model="gemini-3.8-flash"):
        self.api_key = api_key
        self.model = os.getenv("GEMINI_MODEL", model)
        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt):
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    http_options=types.HttpOptions(timeout=7000)
                ),
            )
            return response.text
        except Exception:
            # Fallback to an available flash model if primary model is unavailable
            response = self.client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )
            return response.text


# Ollama local provider
class OllamaProvider(LLMProvider):
    def __init__(self, model="llama3.2"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def generate(self, prompt):
        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
            },
            timeout=120,
        )
        response.raise_for_status()
        return response.json()["response"]


# Common client
class LLMClient:
    def __init__(self, provider):
        self.provider = provider

    def generate(self, prompt):
        return self.provider.generate(prompt)

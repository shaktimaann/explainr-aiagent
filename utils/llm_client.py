import os
import requests
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

GROQ_API_BASE = "https://api.groq.com/openai/v1"

class GroqClient:
    """Minimal Groq HTTP client for completions.

    Usage: set environment variable `GROQ_API_KEY` and optionally `GROQ_MODEL`.
    Default model used is `mixtral-8x7b` (Mixtral 8x7B). Adjust as needed.
    """
    def __init__(self, api_key: str = None, model: str = None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise RuntimeError("GROQ_API_KEY not set in environment")
        self.model = model or os.getenv("GROQ_MODEL") or "llama-3.1-8b-instant"
        self.base = f"{GROQ_API_BASE}/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def completion(self, prompt: str, max_tokens: int = 256, temperature: float = 0.2) -> str:
        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        resp = requests.post(self.base, json=payload, headers=self.headers, timeout=30)
        try:
            resp.raise_for_status()
        except Exception as e:
            raise RuntimeError(f"Groq API request failed: {e} {resp.text}")
        data = resp.json()
        # Extract message content from OpenAI-compatible response
        if "choices" in data and len(data["choices"]) > 0:
            choice = data["choices"][0]
            if "message" in choice:
                return choice["message"].get("content", "")
            return choice.get("text", "")
        return ""

# Lightweight wrapper to allow easy mocking/testing later
_default_client: GroqClient | None = None

def get_client() -> GroqClient:
    global _default_client
    if _default_client is None:
        _default_client = GroqClient()
    return _default_client

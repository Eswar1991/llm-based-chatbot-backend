import requests
from app.config import OLLAMA_BASE_URL, OLLAMA_MODEL

def generate_with_ollama(messages: list):
    url = f"{OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": False
    }

    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()

    data = response.json()
    return data["message"]["content"]
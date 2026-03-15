import requests

try:
    from config import OLLAMA_API, MAX_TOKENS, TEMPERATURE
except ImportError:
    from ai_workstation.config import OLLAMA_API, MAX_TOKENS, TEMPERATURE

SYSTEM_PROMPT = """You are Local AI Workstation.
You help with coding, reasoning, writing, and local workflows.
Keep answers clear and practical.
"""

def generate_chat(model: str, user_message: str) -> str:
    prompt = f"{SYSTEM_PROMPT}\nUser: {user_message}\nAssistant:"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": TEMPERATURE,
            "num_predict": MAX_TOKENS,
        },
    }

    r = requests.post(OLLAMA_API, json=payload, timeout=600)
    r.raise_for_status()
    data = r.json()
    return data.get("response", "").strip()

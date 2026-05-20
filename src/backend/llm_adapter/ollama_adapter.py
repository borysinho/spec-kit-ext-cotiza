import os
import json
import requests
from models import SpecModel, QuoteDraft
from llm_adapter.prompt_builder import build_prompt, parse_response


def generate(request: str, spec: SpecModel) -> QuoteDraft:
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    model = os.environ.get("OLLAMA_MODEL", "llama3")
    messages = build_prompt(request, spec)

    response = requests.post(
        f"{base_url}/api/chat",
        json={"model": model, "messages": messages, "stream": False},
        timeout=60,
    )
    response.raise_for_status()
    raw = response.json()["message"]["content"]
    return parse_response(raw)

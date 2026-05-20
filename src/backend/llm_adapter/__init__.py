import os
from models import SpecModel, QuoteDraft


def generate(request: str, spec: SpecModel) -> QuoteDraft:
    provider = os.environ.get("LLM_PROVIDER", "openai").lower()
    if provider == "ollama":
        from llm_adapter.ollama_adapter import generate as _generate
    else:
        from llm_adapter.openai_adapter import generate as _generate
    return _generate(request, spec)

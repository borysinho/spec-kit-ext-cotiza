import os
from openai import OpenAI
from models import SpecModel, QuoteDraft
from llm_adapter.prompt_builder import build_prompt, parse_response


def _make_client() -> OpenAI:
    """
    Crea el cliente OpenAI apuntando al endpoint configurado.

    Variables de entorno requeridas:
      OPENAI_BASE_URL  — URL base del endpoint (p.ej. https://<resource>.openai.azure.com/openai/v1)
      OPENAI_API_KEY   — clave de API
    Variable opcional:
      OPENAI_DEPLOYMENT — nombre del modelo/deployment (default: gpt-4.1-mini)
    """
    base_url = os.environ["OPENAI_BASE_URL"]
    api_key = os.environ["OPENAI_API_KEY"]

    # Azure OpenAI requiere la clave en el header 'api-key'.
    # El SDK estándar envía 'Authorization: Bearer', por eso se sobreescribe con default_headers.
    return OpenAI(
        base_url=base_url,
        api_key=api_key,
        default_headers={"api-key": api_key},
    )


def generate(request: str, spec: SpecModel) -> QuoteDraft:
    client = _make_client()
    deployment = os.environ.get("OPENAI_DEPLOYMENT", "gpt-4.1-mini")
    messages = build_prompt(request, spec)
    response = client.chat.completions.create(
        model=deployment,
        messages=messages,
        temperature=0.1,
        response_format={"type": "json_object"},
    )
    raw = response.choices[0].message.content
    return parse_response(raw)

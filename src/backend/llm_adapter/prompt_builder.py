import json
import os
from models import SpecModel, QuoteDraft, QuoteDraftItem


SAFE_FIELDS = ("catalog", "price_rules", "discount_policy", "delivery_capacity", "payment_terms")


def _build_safe_context(spec: SpecModel) -> dict:
    """Build the context dict to send to the LLM, excluding sensitive fiscal data."""
    return {
        "catalog": [
            {"id": i.id, "name": i.name, "unit": i.unit} for i in spec.catalog
        ],
        "price_rules": [
            {
                "catalog_id": r.catalog_id,
                "unit_price": r.unit_price,
                "includes_vat": r.includes_vat,
            }
            for r in spec.price_rules
        ],
        "discount_policy": {
            "max_percentage": spec.discount_policy.max_percentage,
        },
        "delivery_capacity": spec.delivery_capacity,
        "payment_terms": spec.payment_terms,
    }


SYSTEM_PROMPT = """Eres un asistente de cotizaciones para una pequeña empresa boliviana.
Tu única función es mapear la solicitud del vendedor a ítems del catálogo proporcionado
y devolver un JSON estructurado con el borrador de cotización.

REGLAS ESTRICTAS:
- Solo puedes usar ítems que existan en el catálogo proporcionado.
- No inventes precios. Usa exactamente los precios de la lista.
- No apliques descuentos a menos que el vendedor lo solicite explícitamente.
- El campo delivery_days debe ser un entero razonable en días hábiles.
- Responde ÚNICAMENTE con el JSON, sin texto adicional.

ESQUEMA DE RESPUESTA:
{
  "items": [
    {"catalog_id": "...", "qty": 0, "unit_price": 0.00, "discount_pct": 0}
  ],
  "delivery_days": 0,
  "validity_days": 15,
  "notes": ""
}
"""


def build_prompt(request: str, spec: SpecModel) -> list[dict]:
    safe_context = _build_safe_context(spec)
    user_message = (
        f"CATÁLOGO Y PRECIOS DEL NEGOCIO:\n{json.dumps(safe_context, ensure_ascii=False, indent=2)}\n\n"
        f"SOLICITUD DEL VENDEDOR:\n{request}"
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]


def parse_response(raw: str) -> QuoteDraft:
    data = json.loads(raw)
    items = [
        QuoteDraftItem(
            catalog_id=i["catalog_id"],
            qty=float(i["qty"]),
            unit_price=float(i["unit_price"]),
            discount_pct=float(i.get("discount_pct", 0)),
        )
        for i in data["items"]
    ]
    return QuoteDraft(
        items=items,
        delivery_days=int(data.get("delivery_days", 3)),
        validity_days=int(data.get("validity_days", 15)),
        notes=data.get("notes", ""),
    )

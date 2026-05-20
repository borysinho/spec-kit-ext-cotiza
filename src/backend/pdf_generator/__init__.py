import os
from datetime import date, timedelta
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

from models import SpecModel, QuoteDraft

_TEMPLATES_DIR = Path(__file__).parent / "templates"
_jinja_env = Environment(loader=FileSystemLoader(str(_TEMPLATES_DIR)), autoescape=False)


def _build_context(draft: QuoteDraft, spec: SpecModel, number: str) -> dict:
    """Compute derived totals and build the template context."""
    catalog_map = {item.id: item for item in spec.catalog}
    price_map = {r.catalog_id: r.unit_price for r in spec.price_rules}

    items_ctx = []
    subtotal_before_tax = 0.0
    total_discount = 0.0

    for di in draft.items:
        cat = catalog_map.get(di.catalog_id)
        unit_price = price_map.get(di.catalog_id, di.unit_price)
        raw_subtotal = unit_price * di.qty
        discount_amount = raw_subtotal * (di.discount_pct / 100)
        subtotal = raw_subtotal - discount_amount
        total_discount += discount_amount
        subtotal_before_tax += subtotal / 1.13  # remove VAT
        items_ctx.append(
            {
                "catalog_id": di.catalog_id,
                "name": cat.name if cat else di.catalog_id,
                "unit": cat.unit if cat else "—",
                "qty": di.qty,
                "unit_price": unit_price,
                "discount_pct": di.discount_pct,
                "subtotal": subtotal,
            }
        )

    tax_amount = subtotal_before_tax * 0.13
    total = subtotal_before_tax + tax_amount - total_discount

    today = date.today()
    valid_until = today + timedelta(days=draft.validity_days)

    advance_amount = 0.0
    if total >= spec.discount_policy.requires_advance_from:
        advance_amount = total * spec.discount_policy.advance_pct / 100

    return {
        "spec": spec,
        "quote": {
            "number": number,
            "date": today.strftime("%d/%m/%Y"),
            "valid_until": valid_until.strftime("%d/%m/%Y"),
            "validity_days": draft.validity_days,
            "client_name": draft.client_name,
            "client_nit": draft.client_nit,
            "client_contact": draft.client_contact,
            "line_items": items_ctx,
            "subtotal_before_tax": subtotal_before_tax,
            "tax_amount": tax_amount,
            "total_discount": total_discount,
            "total": total,
            "delivery_days": draft.delivery_days,
            "notes": draft.notes,
            "advance_amount": advance_amount,
        },
    }


def _render_pdf(template_name: str, context: dict) -> bytes:
    template = _jinja_env.get_template(template_name)
    html_content = template.render(**context)
    return HTML(string=html_content).write_pdf()


def render_quote_pdf(draft: QuoteDraft, spec: SpecModel, number: str) -> bytes:
    ctx = _build_context(draft, spec, number)
    return _render_pdf("cotizacion.html.j2", ctx)


def render_proforma_pdf(draft: QuoteDraft, spec: SpecModel, number: str) -> bytes:
    ctx = _build_context(draft, spec, number)
    return _render_pdf("proforma.html.j2", ctx)

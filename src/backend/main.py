"""
CotizaSpec — FastAPI backend
Run: uvicorn main:app --reload
"""

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

import llm_adapter
import spec_store
from models import QuoteDraft, QuoteDraftItem
from pdf_generator import render_quote_pdf, render_proforma_pdf
from validator import Validator

# ─────────────────────────────────────────────
app = FastAPI(title="CotizaSpec API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_validator = Validator()


def _data_dir() -> Path:
    return Path(os.environ.get("DATA_DIR", "./data"))


def _quotes_dir() -> Path:
    d = _data_dir() / "quotes"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _next_quote_number() -> str:
    quotes_dir = _quotes_dir()
    existing = list(quotes_dir.glob("*.json"))
    return f"COT-{len(existing) + 1:04d}"


# ─────────────────────────────────────────────
# Request / Response schemas
# ─────────────────────────────────────────────

class SpecPayload(BaseModel):
    content: str = Field(..., description="Raw Markdown content of the business spec")


class QuoteRequest(BaseModel):
    request: str = Field(..., min_length=10, max_length=2000)
    client_name: str = ""
    client_nit: str = ""
    client_contact: str = ""
    include_proforma: bool = False


class QuoteStatusUpdate(BaseModel):
    status: str = Field(..., pattern="^(borrador|enviada|aceptada|rechazada)$")


# ─────────────────────────────────────────────
# Spec endpoints
# ─────────────────────────────────────────────

@app.get("/api/spec")
def get_spec():
    if not spec_store.spec_exists():
        return {"content": "", "parsed": None}
    try:
        raw = spec_store.load_spec_raw()
        parsed = spec_store.load_spec()
        return {
            "content": raw,
            "parsed": {
                "business_name": parsed.business_name,
                "nit": parsed.nit,
                "address": parsed.address,
                "phone": parsed.phone,
                "email": parsed.email,
                "catalog_count": len(parsed.catalog),
                "price_rules_count": len(parsed.price_rules),
            },
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.put("/api/spec")
def update_spec(payload: SpecPayload):
    try:
        model = spec_store.save_spec(payload.content)
        return {
            "ok": True,
            "business_name": model.business_name,
            "catalog_count": len(model.catalog),
        }
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/api/spec/history")
def get_spec_history():
    return {"versions": spec_store.list_history()}


# ─────────────────────────────────────────────
# Quote endpoints
# ─────────────────────────────────────────────

@app.post("/api/quote")
def create_quote(req: QuoteRequest):
    # Load spec
    try:
        current_spec = spec_store.load_spec()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    # Generate draft via LLM
    try:
        draft = llm_adapter.generate(req.request, current_spec)
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Error al conectar con el servicio de IA: {exc}",
        )

    # Inject client info
    draft.client_name = req.client_name
    draft.client_nit = req.client_nit
    draft.client_contact = req.client_contact

    # Deterministic validation
    result = _validator.validate(draft, current_spec)
    if not result.passed:
        raise HTTPException(status_code=422, detail={"errors": result.errors})

    # Generate PDF
    quote_number = _next_quote_number()
    try:
        pdf_bytes = render_quote_pdf(draft, current_spec, quote_number)
        proforma_bytes = (
            render_proforma_pdf(draft, current_spec, quote_number)
            if req.include_proforma
            else None
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500, detail=f"Error al generar el PDF: {exc}"
        )

    # Persist
    quote_id = str(uuid.uuid4())
    quotes_dir = _quotes_dir()

    record = {
        "id": quote_id,
        "number": quote_number,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "borrador",
        "client_name": req.client_name,
        "client_nit": req.client_nit,
        "request": req.request,
        "delivery_days": draft.delivery_days,
        "validity_days": draft.validity_days,
        "notes": draft.notes,
        "items": [
            {
                "catalog_id": i.catalog_id,
                "qty": i.qty,
                "unit_price": i.unit_price,
                "discount_pct": i.discount_pct,
            }
            for i in draft.items
        ],
        "has_proforma": req.include_proforma,
    }
    (quotes_dir / f"{quote_id}.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (quotes_dir / f"{quote_id}.pdf").write_bytes(pdf_bytes)
    if proforma_bytes:
        (quotes_dir / f"{quote_id}-proforma.pdf").write_bytes(proforma_bytes)

    response = {
        "quote_id": quote_id,
        "number": quote_number,
        "download_url": f"/api/quotes/{quote_id}/pdf",
    }
    if req.include_proforma:
        response["proforma_url"] = f"/api/quotes/{quote_id}/proforma"
    return response


@app.get("/api/quotes")
def list_quotes(from_date: str = "", to_date: str = "", status: str = ""):
    quotes_dir = _quotes_dir()
    records = []
    for path in sorted(quotes_dir.glob("*.json"), reverse=True):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if status and data.get("status") != status:
            continue
        if from_date and data.get("created_at", "") < from_date:
            continue
        if to_date and data.get("created_at", "") > to_date + "Z":
            continue
        records.append(
            {
                "id": data["id"],
                "number": data["number"],
                "created_at": data["created_at"],
                "status": data["status"],
                "client_name": data.get("client_name", ""),
            }
        )
    return {"quotes": records}


@app.get("/api/quotes/{quote_id}/pdf")
def download_quote_pdf(quote_id: str):
    pdf_path = _quotes_dir() / f"{quote_id}.pdf"
    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="Cotización no encontrada.")
    return Response(
        content=pdf_path.read_bytes(),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="cotizacion-{quote_id}.pdf"'},
    )


@app.get("/api/quotes/{quote_id}/proforma")
def download_proforma_pdf(quote_id: str):
    pdf_path = _quotes_dir() / f"{quote_id}-proforma.pdf"
    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="Proforma no encontrada.")
    return Response(
        content=pdf_path.read_bytes(),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="proforma-{quote_id}.pdf"'},
    )


@app.patch("/api/quotes/{quote_id}/status")
def update_quote_status(quote_id: str, payload: QuoteStatusUpdate):
    json_path = _quotes_dir() / f"{quote_id}.json"
    if not json_path.exists():
        raise HTTPException(status_code=404, detail="Cotización no encontrada.")
    data = json.loads(json_path.read_text(encoding="utf-8"))
    data["status"] = payload.status
    json_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"ok": True, "status": payload.status}

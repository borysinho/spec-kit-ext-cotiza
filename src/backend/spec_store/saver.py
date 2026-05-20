import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

from spec_store.parser import parse
from models import SpecModel


def _data_dir() -> Path:
    return Path(os.environ.get("DATA_DIR", "./data"))


def save_spec(content: str) -> SpecModel:
    """Validate, version and persist the business spec. Returns the parsed model."""
    spec = parse(content)
    _validate_required_fields(spec)

    data_dir = _data_dir()
    data_dir.mkdir(parents=True, exist_ok=True)

    spec_path = data_dir / "business-spec.md"

    # Archive the previous version before overwriting
    if spec_path.exists():
        history_dir = data_dir / "spec-history"
        history_dir.mkdir(exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        shutil.copy2(spec_path, history_dir / f"business-spec-{ts}.md")

    spec_path.write_text(content, encoding="utf-8")
    return spec


def list_history() -> list[dict]:
    history_dir = _data_dir() / "spec-history"
    if not history_dir.exists():
        return []
    files = sorted(history_dir.glob("business-spec-*.md"), reverse=True)
    return [{"filename": f.name, "saved_at": f.stem.split("-", 2)[-1]} for f in files]


def _validate_required_fields(spec: SpecModel) -> None:
    errors: list[str] = []
    if not spec.business_name:
        errors.append("El nombre del negocio es obligatorio.")
    if not spec.catalog:
        errors.append("El catálogo debe tener al menos un ítem.")
    if not spec.price_rules:
        errors.append("Debe haber al menos una regla de precio.")
    if not spec.payment_terms:
        errors.append("Las condiciones de pago son obligatorias.")
    if errors:
        raise ValueError("\n".join(errors))

import os
from pathlib import Path

from spec_store.parser import parse
from models import SpecModel


def _spec_path() -> Path:
    data_dir = Path(os.environ.get("DATA_DIR", "./data"))
    return data_dir / "business-spec.md"


def load_spec() -> SpecModel:
    path = _spec_path()
    if not path.exists():
        raise FileNotFoundError(
            f"No se encontró la spec del negocio en {path}. "
            "Configura tu negocio antes de generar cotizaciones."
        )
    content = path.read_text(encoding="utf-8")
    return parse(content)


def load_spec_raw() -> str:
    path = _spec_path()
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def spec_exists() -> bool:
    return _spec_path().exists()

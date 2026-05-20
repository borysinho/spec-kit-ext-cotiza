import re
import yaml
from models import (
    SpecModel,
    CatalogItem,
    PriceRule,
    DiscountPolicy,
    BrandSettings,
)


def _extract_yaml_block(section_content: str) -> dict:
    """Extract and parse the first YAML fenced block found in section_content."""
    match = re.search(r"```yaml\n(.*?)```", section_content, re.DOTALL)
    if not match:
        return {}
    try:
        result = yaml.safe_load(match.group(1))
        return result if isinstance(result, dict) else {}
    except yaml.YAMLError:
        return {}


def _split_sections(content: str) -> dict[str, str]:
    """Return a dict mapping section heading text to section body text."""
    headings = re.findall(r"^## (.+)$", content, flags=re.MULTILINE)
    bodies = re.split(r"^## .+$", content, flags=re.MULTILINE)
    # bodies[0] is preamble before the first heading; zip with bodies[1:]
    return dict(zip(headings, bodies[1:]))


def parse(content: str) -> SpecModel:
    sections = _split_sections(content)

    datos = _extract_yaml_block(sections.get("Datos del negocio", ""))
    catalogo_data = _extract_yaml_block(
        sections.get("Catálogo de productos o servicios", "")
    )
    precios_data = _extract_yaml_block(
        sections.get("Lista de precios vigente", "")
    )
    descuentos_data = _extract_yaml_block(
        sections.get("Política de descuentos", "")
    )
    plazos_data = _extract_yaml_block(
        sections.get("Plazos de entrega por línea de producto", "")
    )
    condiciones_data = _extract_yaml_block(
        sections.get("Condiciones comerciales", "")
    )
    marca_data = _extract_yaml_block(sections.get("Diseño y marca", ""))

    catalog = [
        CatalogItem(
            id=str(item["id"]),
            name=str(item["nombre"]),
            description=str(item.get("descripcion", "")),
            unit=str(item["unidad"]),
        )
        for item in catalogo_data.get("catalogo", [])
    ]

    price_rules = [
        PriceRule(
            catalog_id=str(p["catalogo_id"]),
            unit_price=float(p["precio_unitario"]),
            includes_vat=bool(p.get("incluye_iva", True)),
            valid_from=str(p.get("vigencia_desde", "")),
            valid_until=str(p["vigencia_hasta"]) if p.get("vigencia_hasta") else None,
        )
        for p in precios_data.get("precios", [])
    ]

    desc = descuentos_data.get("descuentos", {})
    discount_policy = DiscountPolicy(
        max_percentage=float(desc.get("maximo_porcentaje", 0)),
        requires_advance_from=float(desc.get("requiere_anticipo_desde", 0)),
        advance_pct=float(desc.get("porcentaje_anticipo", 0)),
    )

    plazos = plazos_data.get("plazos_entrega", {})

    marca = marca_data.get("marca", {})
    brand = BrandSettings(
        logo_url=str(marca.get("logo_url", "")),
        primary_color=str(marca.get("color_primario", "#003087")),
        footer=str(marca.get("pie_de_pagina", "")),
    )

    return SpecModel(
        business_name=str(datos.get("nombre", "")),
        legal_name=str(datos.get("razon_social", "")),
        nit=str(datos.get("nit", "")),
        address=str(datos.get("direccion", "")),
        phone=str(datos.get("telefono", "")),
        email=str(datos.get("email", "")),
        website=str(datos.get("sitio_web", "")),
        catalog=catalog,
        price_rules=price_rules,
        discount_policy=discount_policy,
        delivery_capacity={str(k): int(v) for k, v in plazos.items()},
        payment_terms=str(condiciones_data.get("condiciones", "")),
        brand=brand,
    )

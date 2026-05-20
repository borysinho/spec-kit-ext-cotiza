"""
Tests automáticos del validador determinista.
Cubre los criterios de aceptación CA-02, CA-03 y CA-05.

Ejecutar: pytest tests/ -v
"""

import sys
import os

# Ensure src/backend is in the path when running from repo root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from models import (
    BrandSettings,
    CatalogItem,
    DiscountPolicy,
    PriceRule,
    QuoteDraft,
    QuoteDraftItem,
    SpecModel,
)
from validator import Validator


# ─────────────────────────────────────────────
# Fixtures
# ─────────────────────────────────────────────

@pytest.fixture
def spec() -> SpecModel:
    """Minimal spec for Ferretería Quiroga (fixture)."""
    return SpecModel(
        business_name="Ferretería Quiroga",
        legal_name="Ferretería y Materiales de Construcción Quiroga S.R.L.",
        nit="287654321",
        address="Av. Cañoto 850, Santa Cruz",
        phone="+591 73456789",
        email="ventas@ferreteriaquiroga.bo",
        catalog=[
            CatalogItem(id="FER-001", name="Caño PVC 2 pulgadas x 6 m", description="", unit="unidad"),
            CatalogItem(id="FER-002", name="Codo PVC 2 pulgadas 90°", description="", unit="unidad"),
            CatalogItem(id="FER-003", name="Cemento Fancesa 50 kg", description="", unit="bolsa"),
        ],
        price_rules=[
            PriceRule(catalog_id="FER-001", unit_price=45.00, includes_vat=True, valid_from="2026-01-01"),
            PriceRule(catalog_id="FER-002", unit_price=4.50, includes_vat=True, valid_from="2026-01-01"),
            PriceRule(catalog_id="FER-003", unit_price=78.00, includes_vat=True, valid_from="2026-01-01"),
        ],
        discount_policy=DiscountPolicy(
            max_percentage=8.0,
            requires_advance_from=1000.0,
            advance_pct=30.0,
        ),
        delivery_capacity={"unidad": 1, "bolsa": 1},
        payment_terms="Pago a la entrega.",
        brand=BrandSettings(logo_url="", primary_color="#B8241A", footer="Ferretería Quiroga"),
    )


@pytest.fixture
def valid_draft() -> QuoteDraft:
    return QuoteDraft(
        items=[
            QuoteDraftItem(catalog_id="FER-001", qty=10, unit_price=45.00, discount_pct=0),
            QuoteDraftItem(catalog_id="FER-002", qty=5, unit_price=4.50, discount_pct=0),
        ],
        delivery_days=1,
        validity_days=15,
    )


# ─────────────────────────────────────────────
# CA-02 — Validador bloquea ítem inexistente en catálogo
# ─────────────────────────────────────────────

def test_ca02_unknown_catalog_item_is_blocked(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="INEXISTENTE-999", qty=2, unit_price=100.0)],
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert not result.passed
    assert any("INEXISTENTE-999" in e for e in result.errors)


def test_ca02_known_item_passes(spec, valid_draft):
    result = Validator().validate(valid_draft, spec)
    assert result.passed
    assert result.errors == []


# ─────────────────────────────────────────────
# CA-03 — Validador bloquea precio inferior al definido en la spec
# ─────────────────────────────────────────────

def test_ca03_lower_price_is_blocked(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=5, unit_price=30.00)],  # should be 45.00
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert not result.passed
    assert any("FER-001" in e and "precio" in e.lower() for e in result.errors)


def test_ca03_higher_price_is_also_blocked(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=5, unit_price=50.00)],  # should be 45.00
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert not result.passed


def test_ca03_correct_price_passes(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=5, unit_price=45.00)],
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert result.passed


# ─────────────────────────────────────────────
# CA-05 — Al actualizar precio en la spec, cotización siguiente refleja precio nuevo
# ─────────────────────────────────────────────

def test_ca05_updated_price_is_enforced(spec):
    """Simulate a price update by building a new spec with updated prices."""
    import copy

    updated_spec = copy.deepcopy(spec)
    # Update FER-001 from 45.00 to 50.00
    for rule in updated_spec.price_rules:
        if rule.catalog_id == "FER-001":
            rule.unit_price = 50.00

    # Draft with old price 45.00 should now FAIL
    draft_old_price = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=5, unit_price=45.00)],
        delivery_days=1,
        validity_days=15,
    )
    result_old = Validator().validate(draft_old_price, updated_spec)
    assert not result_old.passed

    # Draft with new price 50.00 should PASS
    draft_new_price = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=5, unit_price=50.00)],
        delivery_days=1,
        validity_days=15,
    )
    result_new = Validator().validate(draft_new_price, updated_spec)
    assert result_new.passed


# ─────────────────────────────────────────────
# Additional: discount and delivery checks
# ─────────────────────────────────────────────

def test_discount_exceeding_max_is_blocked(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=10, unit_price=45.00, discount_pct=15.0)],
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert not result.passed
    assert any("descuento" in e.lower() for e in result.errors)


def test_discount_within_max_passes(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=10, unit_price=45.00, discount_pct=5.0)],
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert result.passed


def test_impossible_deadline_is_blocked(spec):
    draft = QuoteDraft(
        items=[QuoteDraftItem(catalog_id="FER-001", qty=2, unit_price=45.00)],
        delivery_days=0,  # min is 1 for "unidad"
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert not result.passed
    assert any("plazo" in e.lower() for e in result.errors)


def test_multiple_errors_reported_at_once(spec):
    draft = QuoteDraft(
        items=[
            QuoteDraftItem(catalog_id="UNKNOWN", qty=1, unit_price=10.0),
            QuoteDraftItem(catalog_id="FER-001", qty=5, unit_price=20.0),  # wrong price
        ],
        delivery_days=1,
        validity_days=15,
    )
    result = Validator().validate(draft, spec)
    assert not result.passed
    assert len(result.errors) >= 2

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class CatalogItem:
    id: str
    name: str
    description: str
    unit: str


@dataclass
class PriceRule:
    catalog_id: str
    unit_price: float
    includes_vat: bool
    valid_from: str
    valid_until: Optional[str] = None


@dataclass
class DiscountPolicy:
    max_percentage: float
    requires_advance_from: float
    advance_pct: float


@dataclass
class BrandSettings:
    logo_url: str
    primary_color: str
    footer: str


@dataclass
class SpecModel:
    business_name: str
    legal_name: str
    nit: str
    address: str
    phone: str
    email: str
    catalog: list[CatalogItem]
    price_rules: list[PriceRule]
    discount_policy: DiscountPolicy
    delivery_capacity: dict[str, int]
    payment_terms: str
    brand: BrandSettings
    website: str = ""


@dataclass
class QuoteDraftItem:
    catalog_id: str
    qty: float
    unit_price: float
    discount_pct: float = 0.0


@dataclass
class QuoteDraft:
    items: list[QuoteDraftItem]
    delivery_days: int
    validity_days: int
    notes: str = ""
    client_name: str = ""
    client_nit: str = ""
    client_contact: str = ""


@dataclass
class ValidationResult:
    passed: bool
    errors: list[str] = field(default_factory=list)

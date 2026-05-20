from models import SpecModel, QuoteDraft, ValidationResult


class Validator:
    def check_catalog_existence(
        self, draft: QuoteDraft, spec: SpecModel
    ) -> list[str]:
        catalog_ids = {item.id for item in spec.catalog}
        errors = []
        for item in draft.items:
            if item.catalog_id not in catalog_ids:
                errors.append(
                    f"Ítem '{item.catalog_id}' no encontrado en el catálogo del negocio."
                )
        return errors

    def check_prices(self, draft: QuoteDraft, spec: SpecModel) -> list[str]:
        price_map = {rule.catalog_id: rule.unit_price for rule in spec.price_rules}
        errors = []
        for item in draft.items:
            expected = price_map.get(item.catalog_id)
            if expected is None:
                continue  # already caught by check_catalog_existence
            if abs(item.unit_price - expected) > 0.001:
                errors.append(
                    f"Precio incorrecto en '{item.catalog_id}': "
                    f"esperado Bs. {expected:.2f}, recibido Bs. {item.unit_price:.2f}."
                )
        return errors

    def check_discounts(self, draft: QuoteDraft, spec: SpecModel) -> list[str]:
        max_pct = spec.discount_policy.max_percentage
        errors = []
        for item in draft.items:
            if item.discount_pct > max_pct:
                errors.append(
                    f"Descuento excedido en '{item.catalog_id}': "
                    f"{item.discount_pct}% supera el máximo autorizado de {max_pct}%."
                )
        return errors

    def check_delivery(self, draft: QuoteDraft, spec: SpecModel) -> list[str]:
        errors = []
        catalog_map = {item.id: item.unit for item in spec.catalog}
        for item in draft.items:
            unit = catalog_map.get(item.catalog_id)
            if unit is None:
                continue
            min_days = spec.delivery_capacity.get(unit, 0)
            if draft.delivery_days < min_days:
                errors.append(
                    f"Plazo imposible para '{item.catalog_id}' (unidad '{unit}'): "
                    f"mínimo {min_days} días hábiles, cotización indica {draft.delivery_days}."
                )
        return errors

    def validate(self, draft: QuoteDraft, spec: SpecModel) -> ValidationResult:
        errors: list[str] = []
        errors.extend(self.check_catalog_existence(draft, spec))
        errors.extend(self.check_prices(draft, spec))
        errors.extend(self.check_discounts(draft, spec))
        errors.extend(self.check_delivery(draft, spec))
        return ValidationResult(passed=len(errors) == 0, errors=errors)

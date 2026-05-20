# Plantilla de Proforma

> Plantilla Jinja2 para factura proforma. El sistema la rellena automáticamente.

---

## PROFORMA N° {{ quote.number }}-P

**Fecha:** {{ quote.date }}  
**Validez:** Esta proforma es referencial y no constituye factura oficial.

---

### Datos del vendedor

| | |
|---|---|
| **Empresa** | {{ spec.business_name }} |
| **NIT** | {{ spec.nit }} |
| **Dirección** | {{ spec.address }} |

---

### Datos del cliente

| | |
|---|---|
| **Nombre / Razón social** | {{ quote.client_name }} |
| **NIT / CI** | {{ quote.client_nit }} |

---

### Detalle de bienes o servicios

| Cód. | Descripción | Unidad | Cant. | P. Unit. (Bs.) | Importe (Bs.) |
|---|---|---|---|---|---|
{% for item in quote.items %}
| {{ item.catalog_id }} | {{ item.name }} | {{ item.unit }} | {{ item.qty }} | {{ "%.2f"|format(item.unit_price) }} | {{ "%.2f"|format(item.subtotal) }} |
{% endfor %}

---

### Totales

| | Bs. |
|---|---|
| Subtotal | {{ "%.2f"|format(quote.subtotal_before_tax) }} |
| IVA (13%) | {{ "%.2f"|format(quote.tax_amount) }} |
| **Total proforma** | **{{ "%.2f"|format(quote.total) }}** |

---

### Condiciones de pago

{{ spec.payment_terms }}

{% if quote.total >= spec.discount_policy.requires_advance_from %}
**Anticipo requerido ({{ spec.discount_policy.advance_pct }}%):** Bs. {{ "%.2f"|format(quote.advance_amount) }}
{% endif %}

---

*Esta proforma fue generada con CotizaSpec y no tiene valor fiscal. La factura oficial se emite al concretar la operación.*

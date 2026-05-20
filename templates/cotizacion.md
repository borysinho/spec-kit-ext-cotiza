# Plantilla de Cotización

> Este archivo es usado por el generador de PDFs.  
> No lo edites directamente; es una plantilla Jinja2 que el sistema rellena automáticamente.

---

## COTIZACIÓN N° {{ quote.number }}

**Fecha de emisión:** {{ quote.date }}  
**Válida hasta:** {{ quote.valid_until }}

---

### Datos del vendedor

| | |
|---|---|
| **Empresa** | {{ spec.business_name }} |
| **NIT** | {{ spec.nit }} |
| **Dirección** | {{ spec.address }} |
| **Teléfono** | {{ spec.phone }} |
| **Correo** | {{ spec.email }} |

---

### Datos del cliente

| | |
|---|---|
| **Nombre / Razón social** | {{ quote.client_name }} |
| **NIT / CI** | {{ quote.client_nit }} |
| **Contacto** | {{ quote.client_contact }} |

---

### Ítems cotizados

| # | Descripción | Unidad | Cantidad | Precio unit. (Bs.) | Descuento | Subtotal (Bs.) |
|---|---|---|---|---|---|---|
{% for item in quote.items %}
| {{ loop.index }} | {{ item.name }} | {{ item.unit }} | {{ item.qty }} | {{ "%.2f"|format(item.unit_price) }} | {{ item.discount_pct }}% | {{ "%.2f"|format(item.subtotal) }} |
{% endfor %}

---

### Resumen de totales

| | Bs. |
|---|---|
| **Subtotal sin IVA** | {{ "%.2f"|format(quote.subtotal_before_tax) }} |
| **IVA (13%)** | {{ "%.2f"|format(quote.tax_amount) }} |
| **Descuento aplicado** | -{{ "%.2f"|format(quote.total_discount) }} |
| **TOTAL** | **{{ "%.2f"|format(quote.total) }}** |

---

### Condiciones de la cotización

{{ spec.payment_terms }}

---

### Tiempo de entrega estimado

{{ quote.delivery_days }} días hábiles a partir de la confirmación del pedido.

---

*{{ spec.brand.footer }}*

---

*Documento generado automáticamente con CotizaSpec. Firma digital disponible a solicitud.*

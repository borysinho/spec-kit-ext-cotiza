# CotizaSpec — Diseño Técnico

> **Feature:** CotizaSpec MVP  
> **Versión:** 1.0  
> **Fecha:** 2026-04-28  
> **Estado:** Aprobado para implementación

---

## 1. Visión de la arquitectura

CotizaSpec sigue una arquitectura de tres capas alineada directamente con el modelo SDD:

```
┌─────────────────────────────────────────────────────────┐
│                      FRONTEND                           │
│   Next.js 14 · App Router · Tailwind CSS               │
│   - Spec Wizard (dueño define su negocio)               │
│   - Quote Form  (vendedor envía solicitud)              │
│   - History     (listado de cotizaciones)               │
└─────────────────────┬───────────────────────────────────┘
                      │ HTTP/REST
┌─────────────────────▼───────────────────────────────────┐
│                       BACKEND                           │
│   FastAPI (Python 3.11)                                 │
│                                                         │
│   ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │
│   │  Spec Store  │  │ LLM Adapter  │  │  Validator  │  │
│   │  (FS / Git)  │  │ (OpenAI API) │  │ (rule engine│  │
│   └──────────────┘  └──────────────┘  └─────────────┘  │
│                                                         │
│   ┌──────────────────────────────────────────────────┐  │
│   │              PDF Generator (WeasyPrint)          │  │
│   └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                      │ File system
┌─────────────────────▼───────────────────────────────────┐
│                    DATA LAYER                           │
│   business-spec.md   (the SDD Specification Layer)      │
│   quotes/            (generated quote JSONs + PDFs)     │
│   spec-history/      (versioned spec snapshots)         │
└─────────────────────────────────────────────────────────┘
```

---

## 2. Módulos del backend

### 2.1 `spec_store` — Gestión de la business spec

Responsabilidad: cargar, guardar y versionar el archivo `business-spec.md`.

```
spec_store/
  loader.py       ← lee y parsea business-spec.md en un objeto SpecModel
  saver.py        ← guarda nueva versión con timestamp en spec-history/
  parser.py       ← convierte secciones Markdown a entidades tipadas
  models.py       ← SpecModel, CatalogItem, PriceRule, CommercialPolicy
```

**`SpecModel`** (campos mínimos del MVP):

| Campo | Tipo | Descripción |
|---|---|---|
| `business_name` | str | Razón social |
| `nit` | str | NIT (se excluye del contexto LLM — RNF-03) |
| `catalog` | list[CatalogItem] | Ítems del catálogo |
| `price_rules` | list[PriceRule] | Precios, IVA, vigencia |
| `discount_policy` | DiscountPolicy | Margen máximo autorizado |
| `delivery_capacity` | dict[str, int] | Plazo por línea de producto (días) |
| `payment_terms` | str | Condiciones de pago (texto libre) |
| `brand` | BrandSettings | Logo, colores, pie de página |

### 2.2 `llm_adapter` — Generación con IA

Responsabilidad: construir el prompt con el contexto seguro de la spec y llamar al LLM.

```python
# Contexto que SÍ se envía al LLM
safe_context = {
    "catalog": spec.catalog,
    "price_rules": spec.price_rules,
    "discount_policy": spec.discount_policy,
    "delivery_capacity": spec.delivery_capacity,
    "payment_terms": spec.payment_terms,
}

# Contexto que NO se envía al LLM (RNF-03)
# spec.nit, spec.bank_account
```

El LLM devuelve un `QuoteDraft` (JSON estructurado):

```json
{
  "items": [
    { "catalog_id": "FER-001", "qty": 10, "unit_price": 45.00, "discount_pct": 0 }
  ],
  "delivery_days": 3,
  "validity_days": 15,
  "notes": "Incluye instalación"
}
```

### 2.3 `validator` — Validación determinista

Responsabilidad: verificar el `QuoteDraft` contra la spec activa. Devuelve `ValidationResult`.

```python
class Validator:
    def check_catalog_existence(draft, spec) -> list[str]: ...
    def check_prices(draft, spec) -> list[str]: ...
    def check_discounts(draft, spec) -> list[str]: ...
    def check_delivery(draft, spec) -> list[str]: ...
    def validate(draft, spec) -> ValidationResult: ...

@dataclass
class ValidationResult:
    passed: bool
    errors: list[str]   # vacío si passed == True
```

### 2.4 `pdf_generator` — Renderizado del PDF

Responsabilidad: tomar el `QuoteDraft` validado y la spec, combinarlos con la plantilla Jinja2 y producir el PDF con WeasyPrint.

```
templates/
  cotizacion.html.j2    ← plantilla HTML con variables del QuoteDraft
  proforma.html.j2
  contrato.html.j2
```

---

## 3. API REST (endpoints del MVP)

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/api/spec` | Obtener la spec activa (versión más reciente) |
| `PUT` | `/api/spec` | Guardar nueva versión de la spec |
| `POST` | `/api/quote` | Generar y validar cotización; devuelve PDF o errores |
| `GET` | `/api/quotes` | Listar historial de cotizaciones |
| `GET` | `/api/quotes/{id}/pdf` | Descargar PDF de cotización específica |

---

## 4. Flujo de datos — petición de cotización (RF-04, RF-05, RF-06)

```
Vendedor
  │  POST /api/quote { "request": "quiero 10 caños 2 pulgadas y 5 codos" }
  │
  ▼
llm_adapter.generate(request, safe_context)
  │  QuoteDraft (JSON)
  ▼
validator.validate(draft, spec)
  │  ValidationResult
  ├── passed == False → return HTTP 422 { "errors": [...] }
  │
  ▼  passed == True
pdf_generator.render(draft, spec, template="cotizacion")
  │  bytes (PDF)
  ▼
store quote record → quotes/{uuid}.json + quotes/{uuid}.pdf
  │
  ▼
HTTP 200 { "quote_id": uuid, "download_url": "/api/quotes/{uuid}/pdf" }
```

---

## 5. Stack tecnológico

| Capa | Tecnología | Justificación |
|---|---|---|
| Frontend | Next.js 14 + Tailwind CSS | SSR, App Router, amplio ecosistema Bolivia |
| Backend | FastAPI (Python 3.11) | Ecosistema IA nativo, tipado con Pydantic |
| LLM | OpenAI GPT-4o-mini (plan A) / Ollama local (plan B sin internet) | Plan B cubre RNF-02 |
| PDF | WeasyPrint | Renders HTML/CSS → PDF; sin dependencias pesadas |
| Spec storage | Sistema de archivos (MVP) → Git (producción) | Empezar simple |
| Plantillas | Jinja2 | Estándar Python, suficiente para el MVP |

---

## 6. Decisiones arquitectónicas

**DA-01 — Spec en Markdown, no en base de datos.**  
La *business spec* se almacena como un archivo `.md` con formato estructurado (secciones con encabezados predefinidos). Esto permite que el dueño la edite con cualquier editor de texto si necesita, y facilita el versionado con Git. La complejidad de una base de datos no está justificada para el MVP.

**DA-02 — Validación determinista separada del LLM.**  
El validador no usa el LLM; ejecuta reglas Python puras contra la spec. Esto garantiza que las restricciones comerciales del negocio (precios, descuentos, plazos) no pueden ser "convencidas" por el prompt del vendedor.

**DA-03 — Datos fiscales excluidos del contexto LLM (RNF-03).**  
El NIT y los datos bancarios se leen de la spec al momento de renderizar el PDF, pero nunca se incluyen en el prompt enviado al proveedor externo.

**DA-04 — Fallback local con Ollama.**  
Para la demostración sin internet (plan B), se configura Ollama con `llama3` corriendo localmente. La calidad de generación es inferior pero suficiente para mostrar el flujo completo.

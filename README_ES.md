# CotizaSpec

**Generación de cotizaciones para pequeñas empresas, impulsada por especificación.**

CotizaSpec aplica el modelo de Desarrollo Dirigido por Especificación (SDD) a un problema concreto de las MyPES en Bolivia: generar cotizaciones profesionales de forma rápida, consistente y sin errores de precio.

---

## El problema

En una ferretería, tienda de materiales o empresa de servicios, el proceso de cotizar es repetitivo y propenso a errores: precios desactualizados, descuentos no autorizados, plazos imposibles. Cada vendedor cotiza a su manera.

## La solución SDD

El dueño define **una sola vez** la especificación de su negocio: catálogo, precios, descuentos máximos y plazos de entrega. Esa especificación es la única fuente de verdad.

Cuando un vendedor necesita una cotización, describe en lenguaje natural lo que el cliente quiere. El sistema:

1. Interpreta la solicitud con IA.
2. Valida el borrador contra la spec (sin posibilidad de errores de precio ni descuentos no autorizados).
3. Genera el PDF con la marca del negocio.

---

## Inicio rápido

### Backend

```bash
cd src/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # completar OPENAI_API_KEY
uvicorn main:app --reload
```

### Frontend

```bash
cd src/frontend
npm install
npm run dev
```

Acceder en `http://localhost:3000`.

---

## Estructura del repositorio

```
cotiza-spec/
├── .specify/
│   └── specs/
│       └── cotiza-spec/
│           ├── requirements.md   ← Capa de especificación SDD
│           ├── design.md         ← Arquitectura técnica
│           └── tasks.md          ← Plan de implementación
├── docs/
│   ├── arquitectura.md           ← Registro de decisiones de arquitectura
│   ├── manual-dueno.md           ← Guía para el dueño del negocio
│   └── manual-vendedor.md        ← Guía para el vendedor
├── examples/
│   └── ferreteria-quiroga/
│       └── business-spec.md      ← Ejemplo completo para demostración
├── templates/
│   ├── business-spec.md          ← Plantilla vacía para el dueño
│   ├── cotizacion.md             ← Plantilla de cotización (Jinja2)
│   └── proforma.md               ← Plantilla de proforma (Jinja2)
├── src/
│   ├── backend/                  ← FastAPI (Python)
│   └── frontend/                 ← Next.js 14
├── README.md
├── README_ES.md
└── CHANGELOG.md
```

---

## Cumplimiento SDD

| Capa SDD       | Componente en CotizaSpec                          |
| -------------- | ------------------------------------------------- |
| Especificación | `business-spec.md` del negocio                    |
| Generación     | `llm_adapter` (GPT-4o-mini / Ollama)              |
| Artefactos     | PDF de cotización, proforma, borrador de contrato |
| Validación     | `validator` (reglas Python deterministas)         |
| Runtime        | FastAPI + Next.js                                 |

---

## Licencia

MIT

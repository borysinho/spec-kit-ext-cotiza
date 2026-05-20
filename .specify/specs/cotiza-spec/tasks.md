# CotizaSpec — Plan de Tareas

> **Feature:** CotizaSpec MVP  
> **Versión:** 1.0  
> **Fecha:** 2026-04-28  
> **Estado:** Listo para implementación

Cada tarea es atómica e independiente; puede ejecutarse por un agente de IA con la spec de diseño como contexto.

---

## Fase 1 — Infraestructura base

- [ ] **T-01** Inicializar proyecto Next.js 14 con App Router y Tailwind CSS en `src/frontend/`
- [ ] **T-02** Inicializar proyecto FastAPI en `src/backend/` con estructura de módulos (`spec_store`, `llm_adapter`, `validator`, `pdf_generator`)
- [ ] **T-03** Crear `src/backend/models.py` con los dataclasses `SpecModel`, `CatalogItem`, `PriceRule`, `DiscountPolicy`, `QuoteDraft`, `ValidationResult`
- [ ] **T-04** Crear `.env.example` con variables: `LLM_PROVIDER`, `OPENAI_API_KEY`, `OLLAMA_BASE_URL`, `DATA_DIR`

## Fase 2 — Spec Store

- [ ] **T-05** Implementar `spec_store/parser.py` — convertir secciones Markdown a `SpecModel`
- [ ] **T-06** Implementar `spec_store/loader.py` — cargar `business-spec.md` activo desde `DATA_DIR`
- [ ] **T-07** Implementar `spec_store/saver.py` — guardar nueva versión con timestamp en `spec-history/`
- [ ] **T-08** Implementar endpoints `GET /api/spec` y `PUT /api/spec`
- [ ] **T-09** Tests de parser con el fixture `examples/ferreteria-quiroga/business-spec.md`

## Fase 3 — Validador

- [ ] **T-10** Implementar `validator/rules.py` — `check_catalog_existence`, `check_prices`, `check_discounts`, `check_delivery`
- [ ] **T-11** Implementar `validator/__init__.py` — método `validate()` que agrega todos los errores
- [ ] **T-12** Tests automatizados de los criterios de aceptación CA-02, CA-03 y CA-05

## Fase 4 — LLM Adapter

- [ ] **T-13** Implementar `llm_adapter/prompt_builder.py` — construir prompt con `safe_context` (excluir NIT, datos bancarios)
- [ ] **T-14** Implementar `llm_adapter/openai_adapter.py` — llamar a GPT-4o-mini y parsear `QuoteDraft`
- [ ] **T-15** Implementar `llm_adapter/ollama_adapter.py` — fallback local con `llama3` vía Ollama
- [ ] **T-16** Implementar selección de adapter según variable `LLM_PROVIDER`

## Fase 5 — PDF Generator

- [ ] **T-17** Crear plantilla `templates/cotizacion.html.j2` con secciones: encabezado de marca, tabla de ítems, totales, condiciones, validez, firma
- [ ] **T-18** Crear plantilla `templates/proforma.html.j2`
- [ ] **T-19** Implementar `pdf_generator/__init__.py` — renderizar Jinja2 → HTML → PDF con WeasyPrint
- [ ] **T-20** Verificar criterio de aceptación CA-04 (datos fiscales correctos en PDF)

## Fase 6 — Endpoint principal de cotización

- [ ] **T-21** Implementar `POST /api/quote` — orquestar: load spec → build prompt → LLM → validate → render PDF → store → return URL
- [ ] **T-22** Implementar `GET /api/quotes` y `GET /api/quotes/{id}/pdf`
- [ ] **T-23** Test de integración del flujo completo con el fixture de ferretería (CA-01)

## Fase 7 — Frontend

- [ ] **T-24** Crear página `/spec` — Spec Wizard (formulario guiado para que el dueño defina o edite su negocio)
- [ ] **T-25** Crear página `/quote` — Quote Form (campo de texto libre + selector proforma/contrato + botón generar)
- [ ] **T-26** Crear componente `ValidationErrors` — mostrar errores de validación con el ítem problemático destacado
- [ ] **T-27** Crear página `/history` — tabla de cotizaciones con filtro por fecha y botón de descarga
- [ ] **T-28** Conectar frontend con backend mediante cliente API (`src/frontend/lib/api.ts`)

## Fase 8 — Demostración

- [ ] **T-29** Cargar `examples/ferreteria-quiroga/business-spec.md` como spec de demostración
- [ ] **T-30** Preparar guión del taller: 3 solicitudes de cotización de complejidad creciente
- [ ] **T-31** Preparar escenario de validación fallida (precio incorrecto, ítem inexistente)
- [ ] **T-32** Verificar que el flujo completo funciona con Ollama (plan B sin internet)

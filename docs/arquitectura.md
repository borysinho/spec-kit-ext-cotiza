# CotizaSpec — Registro de Decisiones de Arquitectura

> Este documento registra las decisiones técnicas significativas tomadas durante el diseño del MVP.

---

## ADR-001 — Spec en Markdown estructurado, no en base de datos

**Fecha:** 2026-04-28  
**Estado:** Aceptado

**Contexto:**  
El sistema necesita persistir la configuración del negocio de forma que sea editable tanto desde la interfaz web como directamente por el dueño en un editor de texto.

**Decisión:**  
La *business spec* se almacena como un archivo `business-spec.md` con secciones YAML embebidas en bloques de código. Cada guardado crea una snapshot en `spec-history/` con timestamp.

**Consecuencias:**
- Positivo: editable sin la interfaz, versionable con Git, legible por humanos.
- Positivo: un dueño sin conocimientos técnicos puede entender y editar su propio archivo.
- Negativo: no soporta consultas complejas (no requeridas en el MVP).
- Negativo: parseo más frágil que un esquema de base de datos tipado (mitigado con validación en RF-02).

---

## ADR-002 — Validador determinista separado del LLM

**Fecha:** 2026-04-28  
**Estado:** Aceptado

**Contexto:**  
El LLM puede "alucinar" precios, inventar productos o ignorar restricciones de descuento si el prompt no es perfecto.

**Decisión:**  
Toda verificación de restricciones de negocio (existencia en catálogo, precio exacto, margen de descuento, plazo de entrega) se implementa en código Python puro, sin intervención del LLM. El LLM solo genera el borrador; el validador lo aprueba o rechaza.

**Consecuencias:**
- Positivo: las reglas del negocio son incorruptibles por el prompt del vendedor.
- Positivo: los tests del validador son deterministas y rápidos.
- Negativo: requiere mantener dos componentes (LLM + validador) en lugar de uno.

---

## ADR-003 — Datos fiscales excluidos del contexto LLM

**Fecha:** 2026-04-28  
**Estado:** Aceptado

**Contexto:**  
La *business spec* incluye NIT y datos bancarios del negocio. Enviarlos al proveedor LLM externo expone información sensible.

**Decisión:**  
El módulo `llm_adapter/prompt_builder.py` construye el contexto excluyendo explícitamente `nit` y `bank_account`. Esos campos se leen de la spec únicamente al momento de renderizar el PDF, sin pasar por el LLM.

**Consecuencias:**
- Positivo: cumple con buenas prácticas de privacidad de datos.
- Negativo: el LLM no puede hacer cálculos que dependan del NIT (no requerido).

---

## ADR-004 — Fallback local con Ollama para plan sin internet

**Fecha:** 2026-04-28  
**Estado:** Aceptado

**Contexto:**  
La demostración del taller debe funcionar aunque no haya conexión a internet en el aula.

**Decisión:**  
Se implementa un segundo adapter (`ollama_adapter.py`) que llama a una instancia local de Ollama con `llama3`. La selección se hace mediante la variable de entorno `LLM_PROVIDER=ollama`.

**Consecuencias:**
- Positivo: el flujo completo es demostrable offline.
- Negativo: la calidad de generación de Ollama con modelos pequeños es inferior a GPT-4o-mini, especialmente para solicitudes ambiguas.
- Mitigación: para la demostración se usan solicitudes claras y bien especificadas.

---

## ADR-005 — WeasyPrint para generación de PDF

**Fecha:** 2026-04-28  
**Estado:** Aceptado

**Contexto:**  
Necesitamos generar PDFs con soporte de marca (logo, colores, tablas formateadas) desde el backend Python.

**Decisión:**  
Se usa WeasyPrint, que renderiza HTML/CSS a PDF. Las plantillas son archivos Jinja2 (`.html.j2`). No requiere una instalación de LibreOffice ni de un servicio externo de generación de PDF.

**Consecuencias:**
- Positivo: control total sobre el diseño mediante CSS estándar.
- Positivo: sin dependencias de servicios externos para el PDF.
- Negativo: WeasyPrint puede requerir librerías del sistema (`libcairo`, `pango`); documentado en `INSTALLATION.md`.

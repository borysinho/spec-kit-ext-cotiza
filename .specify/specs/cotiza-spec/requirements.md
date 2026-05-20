# CotizaSpec — Requerimientos

> **Feature:** CotizaSpec MVP — Generación asistida de cotizaciones para MyPES  
> **Versión:** 1.0  
> **Fecha:** 2026-04-28  
> **Estado:** Aprobado para diseño

---

## 1. Contexto del sistema

CotizaSpec es una aplicación web de un solo propósito: dado un **archivo de especificación del negocio** (la _business spec_) previamente definido por el dueño de una MyPE, el sistema recibe solicitudes de cotización en lenguaje natural y produce documentos comerciales (cotización, proforma, borrador de contrato) validados y listos para enviar al cliente.

El sistema opera bajo el principio SDD: la _business spec_ es la única fuente de verdad; los documentos generados son artefactos derivados y desechables.

---

## 2. Requerimientos funcionales (notación EARS)

### RF-01 — Carga y versioning de la spec del negocio

**WHEN** el dueño accede al panel de administración,  
**THE SYSTEM SHALL** permitir cargar o editar su _business spec_ en formato Markdown estructurado,  
guardando cada versión con marca de tiempo, de modo que sea posible revertir a cualquier versión anterior.

### RF-02 — Validación de la spec al guardar

**WHEN** el dueño intenta guardar su _business spec_,  
**THE SYSTEM SHALL** verificar que los campos obligatorios estén completos  
(nombre del negocio, al menos un ítem de catálogo con precio, condiciones de pago)  
**AND** mostrar errores específicos si faltan campos antes de permitir el guardado.

### RF-03 — Recepción de solicitudes de cotización

**WHEN** un vendedor pega o escribe una solicitud de cotización en el formulario de entrada,  
**THE SYSTEM SHALL** aceptar texto en lenguaje natural en español, de extensión entre 10 y 2 000 caracteres.

### RF-04 — Generación de cotización con IA

**WHEN** el vendedor envía una solicitud de cotización válida,  
**THE SYSTEM SHALL** interpretar la solicitud usando la _business spec_ vigente como contexto,  
mapear los ítems solicitados a entradas del catálogo  
**AND** producir un borrador de cotización en formato estructurado (JSON interno) antes de renderizar el PDF.

### RF-05 — Validación determinista antes de entregar

**WHEN** el agente LLM genera un borrador de cotización,  
**THE SYSTEM SHALL** ejecutar las siguientes verificaciones en orden:

1. Que cada ítem cotizado exista en el catálogo de la spec vigente.
2. Que el precio unitario de cada ítem coincida con la lista de precios de la spec (±0 %).
3. Que los descuentos aplicados no superen el margen autorizado definido en la spec.
4. Que los plazos prometidos no excedan la capacidad operativa declarada por línea de producto.  
   **AND** bloquear la entrega del PDF si alguna verificación falla,  
   mostrando al vendedor la observación concreta (ítem no encontrado / precio incorrecto / descuento excedido / plazo imposible).

### RF-06 — Generación del PDF de cotización

**WHEN** la cotización supera todas las validaciones,  
**THE SYSTEM SHALL** renderizar el PDF usando la plantilla de marca configurada en la spec  
(logo, colores, datos fiscales, condiciones comerciales, firma digital opcional)  
**AND** permitir al vendedor descargar el PDF o copiar un enlace de descarga.

### RF-07 — Generación de proforma y borrador de contrato

**WHEN** el vendedor así lo solicita mediante un selector antes de generar,  
**THE SYSTEM SHALL** producir, además de la cotización, una proforma de factura  
y/o un borrador de contrato de servicio, ambos derivados de la misma _business spec_.

### RF-08 — Historial de cotizaciones

**WHEN** el vendedor accede al historial,  
**THE SYSTEM SHALL** listar todas las cotizaciones generadas con fecha, cliente, monto total y estado (borrador / enviada / aceptada / rechazada),  
filtrable por rango de fechas.

### RF-09 — Actualización de la spec y propagación

**WHEN** el dueño actualiza la _business spec_ y la guarda,  
**THE SYSTEM SHALL** registrar la fecha de vigencia de la nueva versión  
**AND** aplicar la nueva spec únicamente a cotizaciones generadas a partir de ese momento,  
sin alterar el contenido de cotizaciones previamente emitidas.

---

## 3. Requerimientos no funcionales

### RNF-01 — Tiempo de respuesta

**WHILE** el sistema está bajo carga normal (≤ 20 solicitudes concurrentes),  
**THE SYSTEM SHALL** entregar el PDF generado y validado en menos de 30 segundos desde el envío de la solicitud.

### RNF-02 — Disponibilidad offline de la spec

**WHEN** la conexión al servicio LLM externo no está disponible,  
**THE SYSTEM SHALL** mostrar un mensaje claro al vendedor e impedir la generación,  
sin perder ni corromper la _business spec_ almacenada localmente.

### RNF-03 — Seguridad de datos

**THE SYSTEM SHALL** no enviar al proveedor LLM externo información fiscal sensible  
(NIT, número de cuenta bancaria) incluida en la _business spec_,  
transmitiendo únicamente el catálogo, precios y condiciones comerciales.

### RNF-04 — Usabilidad

**THE SYSTEM SHALL** ser operable por un usuario sin conocimientos de programación  
en un flujo de no más de 4 pasos desde el ingreso de la solicitud hasta la descarga del PDF.

---

## 4. Criterios de aceptación del MVP

| ID    | Criterio                                                                                          | Verificación                         |
| ----- | ------------------------------------------------------------------------------------------------- | ------------------------------------ |
| CA-01 | Una MyPE real puede cargar su spec y generar su primera cotización válida en menos de 10 minutos. | Test manual con usuario real.        |
| CA-02 | El validador bloquea un borrador que contiene un ítem inexistente en el catálogo.                 | Test automatizado con fixture.       |
| CA-03 | El validador bloquea un borrador con precio inferior al definido en la spec.                      | Test automatizado con fixture.       |
| CA-04 | El PDF generado contiene los datos fiscales correctos del negocio.                                | Inspección visual del PDF de prueba. |
| CA-05 | Al actualizar un precio en la spec, la cotización siguiente refleja el precio nuevo.              | Test de regresión.                   |

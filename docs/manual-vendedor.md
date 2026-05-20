# Manual del Vendedor — CotizaSpec

Guía para generar cotizaciones, proformas y borradores de contrato.

---

## Generar una cotización

### Paso 1 — Ingresar la solicitud del cliente

Ve al menú **Nueva cotización** y escribe en el campo de texto lo que el cliente necesita, tal como te lo dijo:

> *"Quiero 10 caños de 2 pulgadas, 20 codos y 5 bolsas de cemento Fancesa"*

No necesitas usar códigos ni formatos especiales. El sistema interpreta el texto en español.

**Límites:** entre 10 y 2 000 caracteres.

### Paso 2 — Seleccionar el tipo de documento

Antes de generar, elige qué documentos quieres producir:

- **Cotización** (siempre incluida)
- **Proforma** (opcional, para clientes que necesitan factura previa)
- **Borrador de contrato** (opcional, para servicios de mayor envergadura)

### Paso 3 — Generar

Haz clic en **Generar cotización**. El sistema:

1. Interpreta tu solicitud y la mapea al catálogo del negocio.
2. Aplica los precios y descuentos autorizados.
3. Verifica que todo sea correcto.
4. Produce el PDF.

El proceso tarda menos de 30 segundos.

---

## Si el sistema muestra errores de validación

El sistema puede rechazar un borrador si detecta alguno de estos problemas:

| Error | Qué significa |
|---|---|
| **Ítem no encontrado en catálogo** | El producto solicitado no existe en el catálogo del negocio. Consulta con el dueño si debe agregarse. |
| **Precio incorrecto** | El precio que el sistema calculó no coincide con el de la lista. Esto no ocurre normalmente; si aparece, avisar al administrador. |
| **Descuento excedido** | El descuento aplicado supera el margen autorizado. Ajusta la cantidad o consulta con el dueño para una excepción. |
| **Plazo imposible** | El tiempo de entrega solicitado es menor al plazo mínimo definido para ese tipo de producto. Informa al cliente el plazo real. |

En todos los casos, el error te dirá exactamente qué ítem tiene el problema.

---

## Descargar el PDF

Una vez generada la cotización, verás el botón **Descargar PDF** y una vista previa. También puedes copiar el **enlace de descarga** para enviárselo al cliente por WhatsApp o correo.

---

## Consultar cotizaciones anteriores

Ve al menú **Historial**. Puedes filtrar por fecha y ver el estado de cada cotización:

| Estado | Significado |
|---|---|
| Borrador | Generada pero no enviada al cliente |
| Enviada | Ya fue compartida con el cliente |
| Aceptada | El cliente confirmó el pedido |
| Rechazada | El cliente no aceptó |

Para cambiar el estado, haz clic en la cotización y selecciona el nuevo estado.

---

## Sin internet

Si no hay conexión a internet, el sistema mostrará un aviso y no podrá generar nuevas cotizaciones (porque necesita el servicio de inteligencia artificial). Las cotizaciones ya generadas siguen disponibles para descargar.

Si el administrador configuró el modo sin internet (Ollama local), el sistema funcionará igual con calidad de generación similar.

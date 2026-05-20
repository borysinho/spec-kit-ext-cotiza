# Manual del Dueño — CotizaSpec

Guía para configurar el sistema y mantener actualizada la especificación del negocio.

---

## Antes de empezar

CotizaSpec necesita que definas una vez los datos de tu negocio: qué vendes, a qué precio, qué descuentos autorizas y en cuántos días puedes entregar. Ese archivo se llama _business spec_ y es la base de todas las cotizaciones que el sistema genere.

Una vez configurada, no necesitas tocarla hasta que cambies precios, agregues productos o modifiques tus condiciones comerciales.

---

## Paso 1 — Abrir la spec de tu negocio

1. Ingresa al sistema y ve al menú **Configuración > Mi negocio**.
2. Verás el editor de la spec. Si es la primera vez, estará vacío o con la plantilla base.
3. También puedes editar el archivo `business-spec.md` directamente desde cualquier editor de texto.

---

## Paso 2 — Completar los datos del negocio

Completa los campos de la sección `Datos del negocio`:

- **nombre**: el nombre que aparecerá en tus cotizaciones.
- **nit**: tu NIT tal como aparece en tu registro de impuestos (este dato no se comparte con ningún servicio externo).
- **direccion**, **telefono**, **email**: datos de contacto visibles en el PDF.

---

## Paso 3 — Agregar tu catálogo

Por cada producto o servicio que ofreces, agrega un bloque en la sección `catálogo`:

```yaml
- id: "PROD-001" # código único, sin espacios
  nombre: "Caño PVC 2 pulgadas"
  descripcion: "Opcional"
  unidad: "unidad" # unidad, metro, kg, hora, servicio, etc.
```

El `id` es importante: el sistema lo usa para validar que cada ítem cotizado exista en tu catálogo.

---

## Paso 4 — Definir los precios

Por cada ítem del catálogo, agrega su precio en la sección `precios`:

```yaml
- catalogo_id: "PROD-001" # debe coincidir con el id del catálogo
  precio_unitario: 45.00 # en bolivianos (Bs.)
  incluye_iva: true
  vigencia_desde: "2026-01-01"
  vigencia_hasta: "" # dejar vacío si no expira
```

El sistema **nunca** generará una cotización con precio diferente al que definiste aquí.

---

## Paso 5 — Configurar descuentos y plazos

**Descuentos:**

```yaml
descuentos:
  maximo_porcentaje: 10 # tus vendedores no podrán dar más del 10%
```

**Plazos de entrega** (días hábiles por tipo de producto):

```yaml
plazos_entrega:
  "unidad": 2
  "servicio": 5
```

---

## Paso 6 — Guardar y activar

1. Haz clic en **Guardar spec**.
2. El sistema validará que todos los campos obligatorios estén completos.
3. Si hay errores, te indicará exactamente qué falta.
4. Una vez guardada, la spec nueva estará activa de inmediato para todas las cotizaciones futuras.

Las cotizaciones ya emitidas **no se modifican** aunque cambies la spec.

---

## Actualizar precios

1. Ve a **Configuración > Mi negocio**.
2. Modifica el `precio_unitario` del producto correspondiente.
3. Guarda. A partir de ese momento, las cotizaciones usarán el precio nuevo.

Si quieres mantener un historial, puedes indicar la `vigencia_hasta` del precio anterior y crear un nuevo bloque con `vigencia_desde` en la fecha del cambio.

---

## Ver el historial de versiones de la spec

En **Configuración > Mi negocio > Historial**, puedes ver todas las versiones guardadas con fecha y hora. Desde allí puedes restaurar una versión anterior si lo necesitas.

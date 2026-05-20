# Especificación del Negocio — Plantilla

> Completa este archivo con los datos de tu negocio.  
> Una vez guardado, el sistema lo usará como fuente única de verdad para generar todas tus cotizaciones.  
> **No necesitas saber programar.** Solo sigue las instrucciones de cada sección.

---

## Datos del negocio

```yaml
nombre: "Nombre de tu empresa o negocio"
razon_social: "Razón social exacta (como aparece en tu NIT)"
nit: "12345678"
direccion: "Calle, Barrio, Santa Cruz de la Sierra"
telefono: "+591 7XXXXXXXX"
email: "contacto@tunegocio.com"
sitio_web: ""   # opcional
```

---

## Catálogo de productos o servicios

> Agrega un bloque por cada producto o servicio que ofreces.  
> El campo `id` debe ser único y sin espacios (lo usa el sistema internamente).

```yaml
catalogo:
  - id: "PROD-001"
    nombre: "Nombre del producto o servicio"
    descripcion: "Descripción breve (opcional)"
    unidad: "unidad"   # unidad, metro, kg, hora, servicio, etc.

  - id: "PROD-002"
    nombre: "Otro producto"
    descripcion: ""
    unidad: "metro"

  # Agrega más ítems copiando el bloque de arriba
```

---

## Lista de precios vigente

> Asocia cada producto a su precio. Puedes tener varios precios por producto (ej. por cantidad).  
> La `vigencia_hasta` deja vacía si el precio no tiene fecha de vencimiento.

```yaml
precios:
  - catalogo_id: "PROD-001"
    precio_unitario: 0.00       # en bolivianos (Bs.)
    incluye_iva: true           # true o false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""          # dejar vacío si no expira

  - catalogo_id: "PROD-002"
    precio_unitario: 0.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""
```

---

## Política de descuentos

> Define el máximo descuento que el sistema puede autorizar automáticamente.  
> Un vendedor no podrá generar una cotización con descuento mayor al aquí indicado.

```yaml
descuentos:
  maximo_porcentaje: 10        # porcentaje máximo permitido (ej. 10 = 10%)
  requiere_anticipo_desde: 500 # monto a partir del cual se exige anticipo (Bs.)
  porcentaje_anticipo: 30      # porcentaje de anticipo exigido
```

---

## Plazos de entrega por línea de producto

> Indica cuántos días hábiles tarda cada tipo de producto en estar listo.  
> Usa el mismo valor que pusiste en `unidad` del catálogo o una categoría más amplia.

```yaml
plazos_entrega:
  "unidad": 2       # días hábiles
  "metro": 3
  "servicio": 5
  # Agrega más líneas si tienes otros tipos
```

---

## Condiciones comerciales

> Este texto aparecerá en todas tus cotizaciones, bajo los ítems.

```yaml
condiciones: |
  - Cotización válida por 15 días a partir de la fecha de emisión.
  - Precios sujetos a disponibilidad de stock.
  - El pago se realiza 50% al confirmar el pedido y 50% a la entrega.
  - No se aceptan devoluciones sin coordinación previa.
```

---

## Diseño y marca

> Personaliza el aspecto visual de tus cotizaciones.  
> Si no tienes logo, deja `logo_url` vacío.

```yaml
marca:
  logo_url: ""              # ruta al archivo o URL pública del logo
  color_primario: "#003087" # código hexadecimal del color principal
  pie_de_pagina: |
    Gracias por confiar en nosotros. Para consultas: contacto@tunegocio.com
```

# Especificación del Negocio — Ferretería Quiroga

> Archivo de ejemplo completamente rellenado.  
> Representa una ferretería mediana ficticia de Santa Cruz de la Sierra.  
> Úsalo como referencia para entender cómo llenar tu propia spec.

---

## Datos del negocio

```yaml
nombre: "Ferretería Quiroga"
razon_social: "Ferretería y Materiales de Construcción Quiroga S.R.L."
nit: "287654321"
direccion: "Av. Cañoto 850, Plan 3000, Santa Cruz de la Sierra"
telefono: "+591 73456789"
email: "ventas@ferreteriaquiroga.bo"
sitio_web: "www.ferreteriaquiroga.bo"
```

---

## Catálogo de productos o servicios

```yaml
catalogo:
  - id: "FER-001"
    nombre: "Caño PVC 2 pulgadas x 6 m"
    descripcion: "Caño de PVC rígido, presión nominal PN-10, largo 6 metros"
    unidad: "unidad"

  - id: "FER-002"
    nombre: "Codo PVC 2 pulgadas 90°"
    descripcion: "Codo de PVC para unión a presión, radio largo"
    unidad: "unidad"

  - id: "FER-003"
    nombre: "Cemento Fancesa 50 kg"
    descripcion: "Bolsa de cemento Portland tipo IP, 50 kilogramos"
    unidad: "bolsa"

  - id: "FER-004"
    nombre: "Varilla de hierro corrugado 12 mm x 12 m"
    descripcion: "Varilla de acero corrugado grado 40, 12 metros de largo"
    unidad: "unidad"

  - id: "FER-005"
    nombre: "Pintura látex interior 4 L"
    descripcion: "Pintura látex blanco marfil, rendimiento aprox. 10 m² por litro"
    unidad: "balde"

  - id: "FER-006"
    nombre: "Corte de varilla a medida"
    descripcion: "Servicio de corte de varilla de hierro a la medida solicitada (por unidad cortada)"
    unidad: "corte"

  - id: "FER-007"
    nombre: "Entrega a domicilio (zona urbana)"
    descripcion: "Flete dentro del área urbana de Santa Cruz de la Sierra, carga hasta 500 kg"
    unidad: "servicio"
```

---

## Lista de precios vigente

```yaml
precios:
  - catalogo_id: "FER-001"
    precio_unitario: 45.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-002"
    precio_unitario: 4.50
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-003"
    precio_unitario: 78.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-004"
    precio_unitario: 62.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-005"
    precio_unitario: 95.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-006"
    precio_unitario: 8.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-007"
    precio_unitario: 80.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""
```

---

## Política de descuentos

```yaml
descuentos:
  maximo_porcentaje: 8
  requiere_anticipo_desde: 1000
  porcentaje_anticipo: 30
```

---

## Plazos de entrega por línea de producto

```yaml
plazos_entrega:
  "unidad": 1
  "bolsa": 1
  "balde": 2
  "corte": 1
  "servicio": 2
```

---

## Condiciones comerciales

```yaml
condiciones: |
  - Cotización válida por 15 días a partir de la fecha de emisión.
  - Precios en bolivianos (Bs.) con IVA incluido donde se indica.
  - Para pedidos superiores a Bs. 1.000 se requiere anticipo del 30%.
  - El saldo se cancela a la entrega del material.
  - No se aceptan cambios ni devoluciones de materiales ya cortados.
  - El flete a domicilio no incluye descarga en obra.
```

---

## Diseño y marca

```yaml
marca:
  logo_url: "assets/logo-ferreteria-quiroga.png"
  color_primario: "#B8241A"
  pie_de_pagina: |
    Ferretería Quiroga — Av. Cañoto 850, Plan 3000, Santa Cruz · Tel. +591 73456789
    ventas@ferreteriaquiroga.bo · www.ferreteriaquiroga.bo
```

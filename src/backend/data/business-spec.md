# Especificación del Negocio — Ferretería Quiroga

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
    nombre: "Tee PVC 2 pulgadas"
    descripcion: "Tee de PVC para derivación a presión"
    unidad: "unidad"

  - id: "FER-004"
    nombre: "Cemento Fancesa 50 kg"
    descripcion: "Bolsa de cemento Portland tipo IP, 50 kilogramos"
    unidad: "bolsa"

  - id: "FER-005"
    nombre: "Cemento El Puente 50 kg"
    descripcion: "Bolsa de cemento Portland tipo IP, 50 kilogramos, marca El Puente"
    unidad: "bolsa"

  - id: "FER-006"
    nombre: "Varilla de hierro corrugado 12 mm x 12 m"
    descripcion: "Varilla de acero corrugado grado 40, diámetro 12 mm, largo 12 metros"
    unidad: "unidad"

  - id: "FER-007"
    nombre: "Varilla de hierro corrugado 10 mm x 12 m"
    descripcion: "Varilla de acero corrugado grado 40, diámetro 10 mm, largo 12 metros"
    unidad: "unidad"

  - id: "FER-008"
    nombre: "Varilla de hierro liso 8 mm x 12 m"
    descripcion: "Varilla de acero liso, diámetro 8 mm, largo 12 metros"
    unidad: "unidad"

  - id: "FER-009"
    nombre: "Pintura látex interior 4 L"
    descripcion: "Pintura látex blanco marfil, rendimiento aprox. 10 m² por litro"
    unidad: "balde"

  - id: "FER-010"
    nombre: "Pintura látex exterior 4 L"
    descripcion: "Pintura látex acrílica para exteriores, resistente a UV, 4 litros"
    unidad: "balde"

  - id: "FER-011"
    nombre: "Pintura anticorrosiva 1 L"
    descripcion: "Pintura anticorrosiva roja para estructuras metálicas, 1 litro"
    unidad: "litro"

  - id: "FER-012"
    nombre: "Ladrillo gambote 6 huecos"
    descripcion: "Ladrillo cerámico de 6 huecos, 18x12x6 cm"
    unidad: "unidad"

  - id: "FER-013"
    nombre: "Arena gruesa (carretilla)"
    descripcion: "Arena gruesa para construcción, medida por carretilla (~50 kg)"
    unidad: "carretilla"

  - id: "FER-014"
    nombre: "Grava 3/4 (carretilla)"
    descripcion: "Grava triturada 3/4 para hormigón, medida por carretilla (~60 kg)"
    unidad: "carretilla"

  - id: "FER-015"
    nombre: "Alambre de amarre N°16 (kg)"
    descripcion: "Alambre negro recocido N°16, vendido por kilogramo"
    unidad: "kg"

  - id: "FER-016"
    nombre: "Clavo con cabeza 3 pulgadas (kg)"
    descripcion: "Clavo de acero con cabeza 3 pulgadas, por kilogramo"
    unidad: "kg"

  - id: "FER-017"
    nombre: "Disco de corte 4 1/2 metal"
    descripcion: "Disco abrasivo para amoladora 4 1/2 pulgadas, corte de metal"
    unidad: "unidad"

  - id: "FER-018"
    nombre: "Corte de varilla a medida"
    descripcion: "Servicio de corte de varilla de hierro a la medida solicitada (por corte)"
    unidad: "corte"

  - id: "FER-019"
    nombre: "Doblado de varilla"
    descripcion: "Servicio de doblado de varilla de hierro en ángulos estándar (por doblado)"
    unidad: "doblado"

  - id: "FER-020"
    nombre: "Entrega a domicilio zona urbana"
    descripcion: "Flete dentro del área urbana de Santa Cruz, carga hasta 500 kg"
    unidad: "servicio"

  - id: "FER-021"
    nombre: "Entrega a domicilio zona periurbana"
    descripcion: "Flete a Plan 3000, Villa 1ro de Mayo, Pampa de la Isla, carga hasta 500 kg"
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
    precio_unitario: 5.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-004"
    precio_unitario: 78.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-005"
    precio_unitario: 75.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-006"
    precio_unitario: 62.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-007"
    precio_unitario: 48.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-008"
    precio_unitario: 35.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-009"
    precio_unitario: 95.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-010"
    precio_unitario: 115.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-011"
    precio_unitario: 42.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-012"
    precio_unitario: 1.20
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-013"
    precio_unitario: 12.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-014"
    precio_unitario: 15.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-015"
    precio_unitario: 18.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-016"
    precio_unitario: 16.00
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-017"
    precio_unitario: 12.50
    incluye_iva: true
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-018"
    precio_unitario: 8.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-019"
    precio_unitario: 6.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-020"
    precio_unitario: 80.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""

  - catalogo_id: "FER-021"
    precio_unitario: 130.00
    incluye_iva: false
    vigencia_desde: "2026-01-01"
    vigencia_hasta: ""
```

---

## Política de descuentos

```yaml
descuentos:
  maximo_porcentaje: 10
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
  "litro": 2
  "carretilla": 1
  "kg": 1
  "corte": 1
  "doblado": 1
  "servicio": 2
```

---

## Condiciones comerciales

```yaml
condiciones: |
  - Cotización válida por 15 días a partir de la fecha de emisión.
  - Precios en bolivianos (Bs.) con IVA incluido donde se indica.
  - Para pedidos superiores a Bs. 1.000 se requiere anticipo del 30%.
  - El saldo restante se cancela contra entrega del material.
  - No se aceptan cambios ni devoluciones de materiales ya cortados o procesados.
  - El flete a domicilio no incluye descarga en obra; el cliente provee personal.
  - Precios sujetos a variación sin previo aviso ante cambio de proveedor.
```

---

## Diseño y marca

```yaml
marca:
  logo_url: ""
  color_primario: "#B8241A"
  pie_de_pagina: |
    Ferretería Quiroga — Av. Cañoto 850, Plan 3000, Santa Cruz de la Sierra
    Tel. +591 73456789 · ventas@ferreteriaquiroga.bo · www.ferreteriaquiroga.bo
```

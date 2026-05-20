# Instalación — CotizaSpec

## Requisitos previos

- Python 3.11+
- Node.js 18+
- Dependencias del sistema para WeasyPrint (generación de PDF):
  ```bash
  # Ubuntu / Debian / WSL
  sudo apt install libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info
  ```

---

## Backend (FastAPI)

```bash
cd cotiza-spec/src/backend

# Crear entorno virtual
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp ../../.env.example .env
# Editar .env: completar OPENAI_API_KEY y DATA_DIR

# Cargar el ejemplo de demostración
mkdir -p data
cp ../../examples/ferreteria-quiroga/business-spec.md data/

# Iniciar el servidor
uvicorn main:app --reload
```

El backend queda disponible en `http://localhost:8000`.  
Documentación automática de la API: `http://localhost:8000/docs`

### Ejecutar los tests

```bash
cd cotiza-spec/src/backend
source .venv/bin/activate
pytest tests/ -v
```

---

## Frontend (Next.js)

```bash
cd cotiza-spec/src/frontend
npm install
npm run dev
```

La aplicación queda disponible en `http://localhost:3000`.

---

## Modo sin internet (Ollama)

```bash
# 1. Instalar Ollama: https://ollama.com
# 2. Descargar el modelo
ollama pull llama3

# 3. Cambiar LLM_PROVIDER en .env
# LLM_PROVIDER=ollama
# OLLAMA_BASE_URL=http://localhost:11434

# 4. Iniciar backend normalmente
uvicorn main:app --reload
```

---

## Verificación rápida

Con el backend activo y el ejemplo de ferretería cargado:

```bash
curl -X POST http://localhost:8000/api/quote \
  -H "Content-Type: application/json" \
  -d '{
    "request": "Quiero 10 caños PVC de 2 pulgadas y 20 codos",
    "client_name": "Constructora XYZ",
    "include_proforma": false
  }'
```

La respuesta incluirá la URL de descarga del PDF.

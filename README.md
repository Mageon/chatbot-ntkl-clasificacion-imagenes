# Clasificador de Placas Grundfos - Sistema Integrado

[![Python](https://img.shields.io/badge/python-3.x-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-2.x-green)](https://flask.palletsprojects.com/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.x-red)](https://streamlit.io/)

Sistema de clasificación de imágenes de placas de bombas que identifica si una placa corresponde a marca **Grundfos** u otros fabricantes, integrado con un chatbot inteligente.

## 🚀 Características

- 🤖 **Clasificación de imágenes** con IA (ResNet50)
- 💬 **Chatbot** con clasificación de intenciones (TF-IDF + LinearSVC)
- 📊 **Métricas en tiempo real** de uso
- 📁 **Múltiples formatos** de imagen soportados
- 🌐 **API REST** con Flask para integración externa

## 🏗️ Arquitectura

### Backend API (api.py)
- **Framework**: Flask REST API
- **Puerto**: 5000

#### Endpoints:
| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/` | GET | Información de la API |
| `/health` | GET | Estado del servidor y modelo |
| `/metrics` | GET | Métricas de rendimiento |
| `/chat` | POST | Chatbot inteligente |
| `/predict` | POST | Clasificar imagen |

### Frontend (app.py)
- **Framework**: Streamlit
- **Puerto**: 8501
- **Pestañas**: Chatbot | Clasificador

## 🛠️ Tecnologías

- Python 3.10+
- Flask (API REST)
- Streamlit (Frontend)
- TensorFlow/Keras (ResNet50)
- scikit-learn (TF-IDF, LinearSVC)
- NLTK (procesamiento español)

## 📥 Instalación

```bash
# Instalar dependencias
pip install -r requirements.txt

# Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate

# Primer ejecución
python api.py
```

## ▶️ Uso

### Opción 1: Streamlit (interfaz web)
```bash
# En terminales separadas:
python api.py                    # Terminal 1
streamlit run app.py --server.port 8501  # Terminal 2

# Abrir en navegador:
# http://localhost:8501
```

### Opción 2: Terminal interactiva
```bash
python chatbot_unificado.py
```

### Ejecutar tests
```bash
python tests/test_final.py
```

## 🎯 Uso Streamlit

### Chatbot
Escribe preguntas como:
- "hola"
- "mi bomba tiene garantia"
- "distribuidor en Monterrey"

### Clasificador
1. Ve a la pestaña "Clasificador"
2. Sube una imagen de placa de bomba
3. Obtén la clasificación

**Formatos soportados**: JPG, JPEG, PNG, BMP, TIFF, WEBP (máx. 5MB)

## 📊 Métricas de Clasificación

| Clase | Descripción |
|-------|-------------|
| Grundfos | Placas de bombas Grundfos |
| Otros fabricantes | Placas de otras marcas |

### Intenciones Chatbot

**Usuario Final**: saludo, consultar_horario, consultar_catalogo, consultar_devolucion, consultar_garantia, consultar_soporte, consultar_distribuidor, despedida

**Distribuidor**: consultar_manual, consultar_entregas, consultar_garantia

## 📁 Estructura del proyecto

```
├── api.py                  # Backend Flask
├── app.py                  # Frontend Streamlit
├── requirements.txt        # Dependencias
├── DOCUMENTACION.md        # Documentación completa
├── chatbot_unificado.py    # Lógica del chatbot
├── clasificador_visual.py  # Clasificador de imágenes
├── intenciones.py          # Definición de intenciones
├── api.log                 # Registros del servidor
├── modelos/
│   └── clasificador_grundfos.keras
├── imgs/                   # Dataset de entrenamiento
└── tests/
    └── test_final.py
```

## 🧪 Pruebas pasadas

Todas las pruebas verificadas:
- ✅ 8/8 intenciones básicas de usuario final
- ✅ 3/3 intenciones exclusivas de distribuidor
- ✅ Manejo de datecode en garantías
- ✅ Búsqueda de distribuidores por ciudad
- ✅ Clasificación de imágenes: Grundfos (84.52%)

```
├── chatbot_unificado.py      # Chatbot principal con flujo de imágenes
├── clasificador_visual.py    # ResNet50 para clasificación visual
├── intenciones.py            # Definición de intenciones y ejemplos
├── test_final.py             # Suite de tests completa
├── requirements.txt          # Dependencias
├── .gitignore               # Archivos ignorados por Git
├── modelos/
│   └── clasificador_grundfos.keras  # Modelo entrenado (no en repo)
├── imgs/                    # Dataset de entrenamiento (no en repo)
└── tests/                   # Tests unitarios e integración
```

## Flujo de trabajo con Git

### Revisar cambios antes de commit

```bash
git status           # Qué archivos cambiaron
git diff             # Qué líneas exactas (antes de add)
git diff --staged    # Qué líneas ya están en staging (tras add)
```

### Commit y push

```bash
# 1. Haces cambios en el código
# 2. Revisas
git status
git diff

# 3. Preparas y commiteas
git add .
git commit -m "Fix: validación de extensiones en upload de imágenes"

# 4. Subes (o esperas a tener varios commits)
git push
```

### Convención de mensajes de commit

Usa **imperativo** y prefijos claros:

| Prefijo | Uso |
|---------|-----|
| `Add:` | Nueva funcionalidad |
| `Fix:` | Corrección de bug |
| `Refactor:` | Reestructuración sin cambiar comportamiento |
| `Docs:` | Documentación |
| `Test:` | Tests |
| `Chore:` | Mantenimiento (deps, config, etc.) |

Ejemplos:
```
Add: clasificación visual con ResNet50
Fix: manejo de rutas con comillas en Windows
Refactor: separar lógica de intenciones en módulo
Docs: agregar README con instrucciones de Git
```

## Variables de entorno

Crea archivo `.env` (no se sube a Git):

```env
# Opcional: configuración adicional
MODEL_PATH=modelos/clasificador_grundfos.keras
```

## ☁️ Despliegue en la Nube

### Arquitectura de Despliegue

```
GitHub → Streamlit Community Cloud (Frontend)
              ↓
Cloudflare Tunnel (API_URL) → Flask API en servidor local
```

### Streamlit Community Cloud

1. Ve a https://share.streamlit.io/
2. Conecta tu repositorio de GitHub
3. Selecciona el repositorio: `Mageon/chatbot-ntkl-clasificacion-imagenes`
4. Especifica el archivo principal: `app.py`
5. En Settings → Secrets, agrega:
   - `API_URL`: `https://dried-intense-parenting-openings.trycloudflare.com`

> **IMPORTANTE:** El archivo `.streamlit/secrets.toml` local **NO se sube a GitHub/Streamlit Cloud** (está en `.gitignore` por seguridad). Debes configurar esta variable **manualmente en la UI de Streamlit Cloud** (Settings → Secrets) para que el frontend pueda conectarse al API de Flask desplegado vía Cloudflare Tunnel.

### Configuración de .streamlit

**.streamlit/secrets.example.toml** (plantilla - NO se sube credenciales reales):
```toml
[server]
headless = true
port = $PORT
enableCORS = false

# API URL para conectar con el backend Flask
# En Streamlit Cloud, configura esta variable en Settings → Secrets
API_URL = "https://TU_URL_CLOUDFLARE_TUNNEL.subdomain.trycloudflare.com"

[theme]
primaryColor = "#0066CC"
backgroundColor = "#FFFFFF"
```

**.streamlit/config.toml** (configuración del servidor):
```toml
[server]
headless = true
enableCORS = false
port = $PORT

[ui]
hideStreamlitFooter = true
hideDefaultSidebar = false
```

### Despliegue del API Flask con Cloudflare Tunnel

**Requisitos previos:**
- Modelo entrenado en `modelos/clasificador_grundfos.keras`
- cloudflared-windows-amd64.exe en el directorio del proyecto

**Método 1: Script automático (Windows)**
```cmd
deploy.bat
```
El script iniciará automáticamente el API y el túnel.

**Método 2: Manual**

1. Inicia el API con gunicorn:
   ```bash
   gunicorn -c gunicorn_config.py api:app
   ```

2. En otra terminal, inicia el túnel:
   ```bash
   cloudflared-windows-amd64.exe tunnel --url http://localhost:5000
   ```

3. Cuando cloudflared genere una URL (ej: `https://abc123.trycloudflare.com`):
   - Actualiza `.streamlit/secrets.toml` con: `API_URL = "https://abc123.trycloudflare.com"`
   - Sube los cambios a GitHub: `git add . && git commit -m "config: API_URL" && git push`

4. En Streamlit Cloud, ve a Settings → Secrets y actualiza la variable `API_URL` con la URL del túnel

**Nota:** Cloudflare Tunnel genera URLs efímeras que cambian cada vez que se reinicia. Para URLs persistentes, considera usar un servidor permanente.

### URL Pública de la Aplicación

La aplicación está desplegada y funcional.

**API Backend (Flask)**: `https://dried-intense-parenting-openings.trycloudflare.com`
- Endpoint principal: `/predict` (clasificación de imágenes)
- Endpoint chatbot: `/chat`
- Estado del servicio: `/health`

## Licencia

Proyecto académico - Maestría Módulo 2
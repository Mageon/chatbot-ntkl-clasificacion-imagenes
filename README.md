# Chatbot NTKL con Clasificación de Imágenes

Chatbot inteligente para soporte técnico de bombas Grundfos con clasificación visual de placas de identificación usando ResNet50.

## Características

- **Clasificación de intenciones** (TF-IDF + LinearSVC): Detecta qué quiere el usuario
- **Clasificación visual** (TensorFlow/Keras ResNet50): Identifica si una placa es Grundfos u otro fabricante
- **Flujo conversacional multi-paso**: Maneja estado (esperando localidad, esperando imagen)
- **Roles de usuario**: `final` (usuario final) y `distribuidor` (distribuidor autorizado)
- **Upload de imágenes**: Drag-and-drop en terminal, validación de formato y existencia

## Tecnologías

- Python 3.10+
- scikit-learn (TF-IDF, LinearSVC)
- TensorFlow/Keras (ResNet50)
- NLTK (procesamiento español: tokenización, stemming, stopwords)

## Instalación

```bash
# Clonar repositorio
git clone https://github.com/TU_USUARIO/chatbot-ntkl-clasificacion-imagenes.git
cd chatbot-ntkl-clasificacion-imagenes

# Crear entorno virtual
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt

# Descargar modelo NLTK (primera vez)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

## Uso

```bash
# Chatbot principal (interactivo)
python chatbot_unificado.py

# Ejecutar tests
python -m pytest tests/
```

### Flujo de clasificación de imagen

1. Usuario escribe: `"clasificar imagen"` o `"analizar foto de bomba"`
2. Chatbot pide: `"Arrastra la imagen aquí o escribe la ruta completa"`
3. Usuario arrastra archivo (Windows) o escribe ruta
4. Chatbot clasifica y muestra: `"Grundfos (92.34%)"` u `"Otros fabricantes (87.12%)"`

**Formatos soportados**: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.webp`

## Estructura del proyecto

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

## Licencia

Proyecto académico - Maestría Módulo 2
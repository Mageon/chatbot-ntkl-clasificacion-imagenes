# Clasificador de Placas Grundfos - Documentación

## Descripción
Sistema de clasificación de imágenes de placas de bombas que identifica si una placa corresponde a marca **Grundfos** u otros fabricantes, integrado con un chatbot inteligente para consultas de usuario.

## Arquitectura

### Backend API (api.py)
- **Framework**: Flask REST API
- **Puerto**: 5000
- **Modelo**: ResNet50 (entrenado personalizado)

#### Endpoints disponibles:
| Endpoint | Método | Descripción | Parámetros |
|----------|--------|-------------|------------|
| `/` | GET | Información de la API | - |
| `/health` | GET | Estado del servidor y modelo | - |
| `/metrics` | GET | Métricas de uso y rendimiento | - |
| `/chat` | POST | Chatbot con IA | `mensaje`, `usuario_tipo`, `datecode`, `localidad` |
| `/predict` | POST | Clasificación de imágenes | Archivo de imagen |

### Frontend (app.py)
- **Framework**: Streamlit
- **Puerto**: 8501
- **Características**: 2 pestañas principales

## Requisitos

### Instalación
```bash
pip install -r requirements.txt
```

### Formatos de imagen soportados
- JPG, JPEG, PNG, BMP, TIFF, WEBP
- Máximo tamaño: 5MB

## Clases del modelo
1. **Grundfos**: Placas de bombas Grundfos
2. **Otros fabricantes**: Placas de marcas diferentes

## Uso

### Iniciar API
```bash
python api.py
```

### Iniciar Frontend
```bash
streamlit run app.py --server.port 8501
```

### Acceso
- **Frontend**: http://localhost:8501
- **API**: http://localhost:5000

## Chatbot - Intenciones soportadas

### Usuario Final
| Intención | Ejemplo |
|-----------|---------|
| `saludo` | "hola" |
| `consultar_horario` | "cual es el horario" |
| `consultar_catalogo` | "quiero ver catalogo" |
| `consultar_devolucion` | "politicas de devolucion" |
| `consultar_garantia` | "mi bomba tiene garantia" |
| `consultar_soporte` | "problema con mi bomba" |
| `consultar_distribuidor` | "distribuidor en Monterrey" |
| `despedida` | "gracias" |

### Distribuidor
| Intención | Ejemplo |
|-----------|---------|
| `consultar_manual` | "documentacion tecnica" |
| `consultar_entregas` | "cuando llega mi pedido" |
| `consultar_garantia` | "mi bomba tiene garantia" |

## Pruebas
```bash
python tests/test_final.py
```

## Estructura de archivos
```
.
├── api.py                  # Backend Flask
├── app.py                  # Frontend Streamlit
├── requirements.txt        # Dependencias
├── DOCUMENTACION.md        # Este archivo
├── chatbot_unificado.py    # Lógica del chatbot
├── clasificador_visual.py  # Clasificador de imágenes
├── intenciones.py          # Definición de intenciones y estados
├── api.log                 # Registros del servidor
├── modelos/
│   └── clasificador_grundfos.keras
├── imgs/                   # Dataset de entrenamiento
└── tests/
    └── test_final.py
```

## Rendimiento
- Latencia típica: 800-1500ms (CPU)
- Sin GPU: Uso de CPU para inferencia
- Modelo: ResNet50 personalizado

## Notas
- El servidor Flask usa host 0.0.0.0 (accesible desde red local)
- Límite de archivos: 5MB
- API development server - no usar en producción

## Estados del chatbot

El chatbot soporta flujo multi-paso con los siguientes estados:

| Estado | Descripción |
|--------|-------------|
| `inicial` | Estado por defecto, esperando mensaje |
| `esperando_localidad` | Pide localidad al buscar distribuidor |
| `esperando_imagen` | Pide imagen al clasificar |
| `listo` | Estado final después de clasificación |

## Requisitos del sistema

- **Python**: 3.8+
- **Memoria RAM**: 4GB recomendado
- **Almacenamiento**: 500MB para modelos y dependencias

## Limitaciones conocidas

- **GPU**: Solo soporte para NVIDIA CUDA (no AMD ROCm)
- **Latencia**: 800-1500ms por inferencia en CPU
- **Desarrollo**: Servidor Flask no recomendado para producción
import io
import logging
import time
import sys
from pathlib import Path

import numpy as np
from flask import Flask, request, jsonify
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename

# Cargar TensorFlow/Keras
import tensorflow as tf
preprocess_input = tf.keras.applications.resnet50.preprocess_input

# Configurar logging
logging.basicConfig(filename="api.log", level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

# Agregar path del proyecto para importar chatbot
sys.path.insert(0, str(Path(__file__).parent))
from chatbot_unificado import generar_respuesta

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # Límite 5 MB

# Configuración
MODEL_PATH = Path("modelos/clasificador_grundfos.keras")
CLASES = ["Grundfos", "Otros fabricantes"]
EXTENSIONES_PERMITIDAS = {"jpg", "jpeg", "png", "bmp", "tiff", "webp"}
TAMANO_ENTRADA = (224, 224)

# Métricas en memoria
METRICAS = {
    "solicitudes": 0,
    "errores": 0,
    "latencias": [],
    "confianzas": [],
    "inicio": time.time()
}

# Variable global para el modelo
modelo = None


def cargar_modelo():
    """Carga el modelo Keras una sola vez al iniciar."""
    global modelo
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"No se encuentra el modelo en {MODEL_PATH}")
    modelo = tf.keras.models.load_model(str(MODEL_PATH))
    logging.info(f"Modelo cargado desde {MODEL_PATH}")


def extension_valida(nombre):
    """Verifica que la extensión del archivo sea permitida."""
    return "." in nombre and nombre.rsplit(".", 1)[1].lower() in EXTENSIONES_PERMITIDAS


def preprocesar_imagen(image_bytes):
    """
    Preprocesa la imagen igual que en clasificador_visual.py:
    - Convierte a RGB
    - Redimensiona a 224x224
    - Aplica preprocess_input de ResNet50
    - Agrega dimensión de batch
    """
    imagen = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    imagen = imagen.resize(TAMANO_ENTRADA)
    imagen = np.array(imagen, dtype=np.float32)
    imagen = preprocess_input(imagen)
    imagen = np.expand_dims(imagen, axis=0)
    return imagen


def clasificar_imagen(image_bytes):
    """
    Clasifica una imagen y retorna (clase, confianza, todas_probabilidades, latencia_ms).
    """
    t0 = time.time()
    imagen_procesada = preprocesar_imagen(image_bytes)

    with tf.device('/CPU:0'):  # Forzar CPU para consistencia
        prediccion = modelo.predict(imagen_procesada, verbose=0)

    latencia_ms = (time.time() - t0) * 1000

    probabilidades = prediccion[0]
    indice = int(np.argmax(probabilidades))
    confianza = float(probabilidades[indice])
    clase = CLASES[indice]

    # Todas las probabilidades para respuesta detallada
    todas_probs = {CLASES[i]: float(probabilidades[i]) for i in range(len(CLASES))}

    return clase, confianza, todas_probs, latencia_ms


# ---------- Endpoints ----------

@app.before_request
def contar_solicitud():
    if request.path in ("/predict", "/health"):
        METRICAS["solicitudes"] += 1


@app.get("/")
def home():
    return jsonify({
        "mensaje": "API Flask activa - Clasificador de placas Grundfos",
        "modelo": "ResNet50 (entrenado personalizado)",
        "clases": CLASES,
        "endpoints": ["/predict", "/health", "/metrics", "/chat"]
    })


@app.post("/chat")
def chat():
    """
    Endpoint de chatbot para consultas de texto.

    Entrada: JSON con campos:
      - mensaje: str (obligatorio)
      - usuario_tipo: str ("final" o "distribuidor", default: "final")
      - datecode: str (YYYY-MM-DD, opcional, para garantía distribuidor)
      - localidad: str (opcional, para buscar distribuidor cercano)

    Salida: JSON con intencion, puntaje, respuesta y metadatos
    """
    data = request.get_json(force=True)
    if not data or "mensaje" not in data:
        METRICAS["errores"] += 1
        return jsonify({"error": "Se requiere campo 'mensaje'"}), 400

    mensaje = data.get("mensaje", "")
    usuario_tipo = data.get("usuario_tipo", "final")
    datecode = data.get("datecode")
    localidad = data.get("localidad")

    try:
        resultado = generar_respuesta(
            mensaje,
            usuario_tipo=usuario_tipo,
            datecode=datecode,
            localidad=localidad
        )
    except Exception as e:
        METRICAS["errores"] += 1
        logging.exception("Error en chatbot: %s", mensaje)
        return jsonify({"error": f"Error interno: {str(e)}"}), 500

    return jsonify({
        "intencion": resultado.get("intencion"),
        "puntaje": resultado.get("puntaje"),
        "respuesta": resultado.get("respuesta"),
        "localidad_proporcionada": resultado.get("localidad_proporcionada")
    })


@app.get("/health")
def health():
    modelo_cargado = modelo is not None
    return jsonify({
        "estado": "ok" if modelo_cargado else "modelo_no_cargado",
        "modelo_cargado": modelo_cargado,
        "ruta_modelo": str(MODEL_PATH)
    })


@app.get("/metrics")
def metrics():
    lat = METRICAS["latencias"]
    conf = METRICAS["confianzas"]
    lat_ord = sorted(lat)

    return jsonify({
        "solicitudes": METRICAS["solicitudes"],
        "errores": METRICAS["errores"],
        "tasa_error": round(METRICAS["errores"] / max(METRICAS["solicitudes"], 1), 3),
        "latencia_promedio_ms": round(sum(lat) / len(lat), 1) if lat else None,
        "latencia_p95_ms": round(lat_ord[int(0.95 * (len(lat_ord) - 1))], 1) if lat else None,
        "confianza_promedio": round(sum(conf) / len(conf), 3) if conf else None,
        "tiempo_activo_s": round(time.time() - METRICAS["inicio"]),
    })


@app.post("/predict")
def predict():
    """
    Endpoint principal para clasificación de imagen.

    Entrada: multipart/form-data con campo 'file' (imagen)
    Salida: JSON con clase, confianza, todas las probabilidades y latencia
    """
    archivo = request.files.get("file")

    if archivo is None or archivo.filename == "":
        METRICAS["errores"] += 1
        return jsonify({"error": "No se recibió archivo"}), 400

    nombre = secure_filename(archivo.filename)

    if not extension_valida(nombre):
        METRICAS["errores"] += 1
        return jsonify({
            "error": "Formato no permitido",
            "formatos_permitidos": list(EXTENSIONES_PERMITIDAS)
        }), 400

    try:
        imagen_bytes = archivo.read()
        clase, confianza, todas_probs, latencia_ms = clasificar_imagen(imagen_bytes)
    except UnidentifiedImageError:
        METRICAS["errores"] += 1
        logging.warning("Imagen no válida: archivo=%s", nombre)
        return jsonify({"error": "El archivo no es una imagen válida"}), 400
    except Exception as e:
        METRICAS["errores"] += 1
        logging.exception("Error al clasificar: archivo=%s", nombre)
        return jsonify({"error": f"Error interno: {str(e)}"}), 500

    # Registrar métricas
    METRICAS["latencias"].append(latencia_ms)
    METRICAS["confianzas"].append(confianza)

    logging.info(
        "predict archivo=%s clase=%s conf=%.4f lat_ms=%.1f",
        nombre, clase, confianza, latencia_ms
    )

    return jsonify({
        "archivo": nombre,
        "modelo": "ResNet50 (clasificador_grundfos.keras)",
        "clases": CLASES,
        "clase_predicha": clase,
        "confianza": round(confianza, 4),
        "todas_probabilidades": {k: round(v, 4) for k, v in todas_probs.items()},
        "latencia_ms": round(latencia_ms, 1)
    })


@app.errorhandler(413)
def demasiado_grande(_):
    METRICAS["errores"] += 1
    return jsonify({"error": "El archivo supera el límite de 5 MB"}), 413


@app.errorhandler(500)
def error_interno(e):
    METRICAS["errores"] += 1
    logging.exception("Error interno del servidor")
    return jsonify({"error": "Error interno del servidor"}), 500


# Cargar modelo al importar (para gunicorn/uwsgi) o al ejecutar directamente
try:
    cargar_modelo()
except Exception as e:
    logging.error("No se pudo cargar el modelo al inicio: %s", e)


if __name__ == "__main__":
    # Ejecutar servidor de desarrollo
    app.run(host="0.0.0.0", port=5000, threaded=True)
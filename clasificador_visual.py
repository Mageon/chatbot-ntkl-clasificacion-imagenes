
import numpy as np
import importlib

from PIL import Image

# Cargar TensorFlow dinámicamente para evitar errores del analizador estático
# cuando el intérprete seleccionado no tiene sus archivos fuente disponibles.
tf = importlib.import_module("tensorflow")
preprocess_input = tf.keras.applications.resnet50.preprocess_input

# Cargar el modelo entrenado
ruta_modelo = "modelos/clasificador_grundfos.keras"

modelo_visual = tf.keras.models.load_model(ruta_modelo)

# Mantener exactamente el orden utilizado durante el entrenamiento
clases = ["Grundfos", "Otros fabricantes"]


def clasificar_placa(ruta_imagen):
    # Abrir imagen
    imagen = Image.open(ruta_imagen).convert("RGB")

    # Redimensionar a 224 x 224
    imagen = imagen.resize((224, 224))

    # Convertir a arreglo NumPy
    imagen = np.array(imagen, dtype=np.float32)

    # Aplicar preprocesamiento de ResNet50
    imagen = preprocess_input(imagen)

    # Agregar dimensión del lote
    imagen = np.expand_dims(imagen, axis=0)

    # Realizar predicción
    prediccion = modelo_visual.predict(imagen, verbose=0)

    indice = np.argmax(prediccion[0])
    confianza = float(prediccion[0][indice])
    resultado = clases[indice]
    return resultado, confianza

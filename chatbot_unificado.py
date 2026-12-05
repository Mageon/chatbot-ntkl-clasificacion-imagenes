# Aqui se importan las librerias necesarias y se definen funciones para normalizar, tokenizar y aplicar stemming al texto.
import re
import random
import unicodedata
import os
import pandas as pd
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from nltk.tokenize import RegexpTokenizer
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer
from tabulate import tabulate

# Este import manda llamar las intenciones definidas para el chatbot
from intenciones import intenciones

# Importar el clasificador visual para analizar imagenes de bombas
try:
    from clasificador_visual import clasificar_placa
    CLASIFICADOR_DISPONIBLE = True
except ImportError:
    CLASIFICADOR_DISPONIBLE = False
    print("Advertencia: Clasificador visual no disponible. Instala tensorflow para habilitarlo.")

# Descargar recursos necesarios (solo la primera vez) de las stopwords
nltk.download('stopwords', quiet=True)

# Aqui se inicializan el tokenizador y el stemmer para el procesamiento de texto mas adelante
tokenizer = RegexpTokenizer(r'\w+')
stemmer = SnowballStemmer("spanish")
stop_words = set(stopwords.words("spanish"))

# Aqui generamos un dataset para las intenciones importadas
dataset_intenciones = []
for intencion, datos in intenciones.items():
    for ejemplo in datos["ejemplos"]:
        dataset_intenciones.append({
            "texto": ejemplo,
            "intencion": intencion
        })

# Aqui se puede visualizar el dataset generado para verificar que se haya creado correctamente
# print(tabulate(df_dataset.head(), headers='keys', tablefmt='psql'))
df_dataset = pd.DataFrame(dataset_intenciones)

# Aqui se define la funcion para normalizar texto, convirtiendolo a minusculas y eliminando acentos y caracteres especiales.
def normalizar_texto(texto):
    texto = texto.lower()  # Aqui se convierte el texto a minusculas
    texto = unicodedata.normalize("NFD", texto)  # Aqui se separan las letras de sus acentos
    texto = texto.encode("ascii", "ignore").decode("utf-8")  # Aqui se eliminan acentos y simbolos
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)  # Aqui se reemplaza lo que no sea letra por espacio
    texto = re.sub(r"\s+", " ", texto).strip()  # Aqui se juntan espacios repetidos
    return texto

# Aqui se define la funcion para preprocesar texto: normalizacion, tokenizacion, eliminacion de stopwords y stemming.
def preprocesar_texto(texto):
    # Normalizacion
    texto = normalizar_texto(texto)
    # Tokenizacion
    tokens = tokenizer.tokenize(texto)
    # Eliminacion de stopwords
    tokens_filtrados = [
        token
        for token in tokens
        if token not in stop_words
    ]
    # Stemming
    stems = [
        stemmer.stem(token)
        for token in tokens_filtrados
    ]
    return " ".join(stems)

# Aqui se aplica el preprocesamiento de texto a la columna "texto" del dataset y se guarda en "texto_procesado"
df_dataset["texto_procesado"] = df_dataset["texto"].apply(preprocesar_texto)

# imprimir las primeras filas del dataset para verificar el preprocesamiento
# print(df_dataset.head())

# Aqui se crea la matriz TF-IDF a partir del texto procesado del dataset
vectorizador = TfidfVectorizer()
X = vectorizador.fit_transform(df_dataset["texto_procesado"])

# Aqui se puede visualizar la matriz TF-IDF si se desea
# print(X.toarray())

# Aqui se define la variable objetivo (etiquetas) para el modelo, que corresponde a la columna "intencion" del dataset.
y = df_dataset["intencion"]

# Aqui dividimos el dataset en conjunto de entrenamiento y conjunto de prueba, manteniendo la proporcion de cada clase (estratificacion).
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=25,
    stratify=y
)

# en esta parte entrenamos el modelo SVM con los datos de entrenamiento
# y posteriormente podemos evaluar su desempeno en el conjunto de prueba
modelo_svm = LinearSVC()

# Entrenamos el modelo SVM con los datos de entrenamiento
modelo_svm.fit(
    X_train,
    y_train
)

# Evaluamos el desempeno del modelo en el conjunto de prueba
y_pred = modelo_svm.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
# print("Precision en el conjunto de prueba:", accuracy)
# print(classification_report(y_test, y_pred))
# print("Matriz de confusion:")
# print(confusion_matrix(y_test, y_pred))


# Aqui se define la funcion para tokenizar y aplicar stemming al texto.
def tokenizar_y_stem(texto):
    texto = normalizar_texto(texto)
    tokens = tokenizer.tokenize(texto)
    stems = [stemmer.stem(token) for token in tokens]
    return tokens, stems

# En esta funcion construimos un vocabulario basado en stems para cada intencion
def construir_vocabulario_intenciones(intenciones):
    vocabulario = {}
    for nombre_intencion, datos in intenciones.items():
        stems_intencion = []
        for ejemplo in datos["ejemplos"]:
            _, stems = tokenizar_y_stem(ejemplo) # el _ ignora los tokens originales, solo usamos los stems
            stems_intencion.extend(stems)
        vocabulario[nombre_intencion] = set(stems_intencion)
    return vocabulario

# Generamos el vocabulario de stems para cada intencion
vocabulario_intenciones = construir_vocabulario_intenciones(intenciones)

# En este for mostramos el vocabulario de stems para cada intencion
# for k, v in vocabulario_intenciones.items():
#     print(f"{k:20s} -> {sorted(v)}")


# Aqui definimos la funcion para detectar la intencion de un mensaje y devolver la mejor coincidencia de stems del vocabulario de intenciones y su puntaje obtenido
def detectar_intencion(mensaje):
    # aqui usamos la funcion tokenizar_y_stem para obtener los stems del mensaje, en _ ignoramos los tokens originales
    _, stems_mensaje = tokenizar_y_stem(mensaje)
    stems_mensaje = set(stems_mensaje)  # En este paso usamos un set para eliminar duplicados

    # Inicializamos el diccionario de puntajes para cada intencion
    puntajes = {}

    # Comparamos los stems del mensaje con los stems de cada intencion para calcular coincidencias
    for intencion, stems_intencion in vocabulario_intenciones.items():
        coincidencias = stems_mensaje.intersection(stems_intencion)
        puntajes[intencion] = len(coincidencias)

    # Seleccionamos la intencion con mayor coincidencia y obtenemos su puntaje correspondiente
    mejor_intencion = max(puntajes, key=puntajes.get)
    mejor_puntaje = puntajes[mejor_intencion]

    # Verificamos si no hubo coincidencias, si no hubo coincidencias devolvemos "desconocida"
    if mejor_puntaje == 0:
        return "desconocida", 0

    return mejor_intencion, mejor_puntaje


# Aqui realizamos la funcion de calcular la garantia considerando el datecode y la fecha actual donde si excede los 30 meses se cuenta que ya expiro
def calcular_garantia(datecode):
    from datetime import datetime
    if not datecode:
        return "No se proporciono el datecode."
    fecha_fabricacion = datetime.strptime(datecode, "%Y-%m-%d")
    fecha_actual = datetime.now()
    meses_transcurridos = (fecha_actual.year - fecha_fabricacion.year) * 12 + (fecha_actual.month - fecha_fabricacion.month)
    if meses_transcurridos > 30:
        return "La garantia ha expirado."
    else:
        return f"La garantia sigue vigente. Meses transcurridos: {meses_transcurridos}"


# Aqui realizamos la funcion que obtiene el distribuidor mas cercano a una localidad dada
def obtener_distribuidor_cercano(localidad):
    # Aqui devolvemos el distribuidor mas cercano segun la localidad proporcionada
    # Por simplicidad, Estos distribuidores son ficticios y se asignan directamente segun la localidad.
    # Nota: Se elimino la clave duplicada "Merida" y "Cancun" manteniendo solo una entrada por ciudad.
    distribuidores = {
        "Ciudad de Mexico": "Bomba Azteca",
        "Guadalajara": "Hidrobomba del Bajio",
        "Monterrey": "Bombas del Norte",
        "Puebla": "AquaImpulso",
        "Tijuana": "HidroFuerza Fronteriza",
        "Merida": "Bombas Mayas",
        "Cancun": "Caribe Bombas",
        "Leon": "Impulsora Guanajuato",
        "Queretaro": "AquaTorque Queretaro",
        "Toluca": "Bombas del Valle",
        "Aguascalientes": "HidroCentro Aguascalientes",
        "Veracruz": "Costa Bombas Veracruz",
        "San Luis Potosi": "Presion SLP",
        "Chihuahua": "Bomba Sierra Norte",
        "Mexicali": "HidroMexicali",
        "Saltillo": "Bombas del Desierto",
        "Hermosillo": "Sonora Flow Pumps",
        "Culiacan": "AquaNorte Culiacan",
        "Oaxaca": "Bombas Mixtecas",
    }

    return distribuidores.get(localidad, None)


# Aqui definimos la funcion para generar la respuesta del chatbot considerando la intencion detectada, el tipo de usuario y casos especiales
def generar_respuesta(mensaje, usuario_tipo="final", datecode=None, localidad=None, intencion_previa=None):
    # Si se proporciona una intencion previa (para llamadas internas), la usamos directamente
    # Sino, detectamos la intencion del mensaje
    if intencion_previa:
        intencion = intencion_previa
        # Calculamos el puntaje para la intencion previa
        _, stems_mensaje = tokenizar_y_stem(mensaje)
        stems_mensaje = set(stems_mensaje)
        stems_intencion = vocabulario_intenciones.get(intencion, set())
        puntaje = len(stems_mensaje.intersection(stems_intencion))
    else:
        # Primero detectamos la intencion del mensaje
        intencion, puntaje = detectar_intencion(mensaje)

    # En esta parte definimos las intenciones permitidas para el usuario final (usuario general)
    intenciones_final = ["saludo", "consultar_horario", "consultar_contacto", "consultar_devolucion", "consultar_manual", "consultar_distribuidor", "consultar_soporte", "consultar_catalogo", "consultar_garantia", "clasificar_imagen", "despedida", "desconocida"]

    # Esta es una medida de seguridad para evitar que usuarios finales accedan a informacion que solo se les brindaria a usuarios registrados o distribuidores y de paso les informamos que no tienen acceso a esa informacion.
    if usuario_tipo == "final" and intencion not in intenciones_final:
        return {
            "intencion": intencion,
            "puntaje": puntaje,
            "respuesta": "Esa informacion esta disponible solo para distribuidores registrados. Por favor, contacta a un distribuidor para obtener mas detalles."
        }

    # en esta parte manejamos cuando el cliente nos de su ciudad, poder darle el nombre de nuestro distribuidor mas cercano a esa localidad
    if intencion == "consultar_distribuidor":
        if localidad:
            distribuidor_cercano = obtener_distribuidor_cercano(localidad)
            if distribuidor_cercano:
                return {
                    "intencion": "consultar_distribuidor",
                    "puntaje": puntaje,
                    "respuesta": f"El distribuidor mas cercano a {localidad} es {distribuidor_cercano}.",
                    "localidad_proporcionada": True
                }
            else:
                return {
                    "intencion": "consultar_distribuidor",
                    "puntaje": puntaje,
                    "respuesta": f"No se encontro un distribuidor cercano a {localidad}.",
                    "localidad_proporcionada": True
                }
        else:
            return {
                "intencion": "consultar_distribuidor",
                "puntaje": puntaje,
                "respuesta": "Por favor, proporciona tu localidad para poder encontrar el distribuidor mas cercano.",
                "localidad_proporcionada": False
            }

    # Aqui manejamos el caso de consultar garantia para distribuidores, considerando si ya tenemos el datecode o no.
    if intencion == "consultar_garantia" and usuario_tipo == "distribuidor":
        if datecode:  # si ya nos dio el datecode
            return {
                "intencion": intencion,
                "puntaje": puntaje,
                "respuesta": calcular_garantia(datecode)
            }
        else:  # si aun no tenemos el datecode
            return {
                "intencion": intencion,
                "puntaje": puntaje,
                "respuesta": random.choice(intenciones[intencion]["respuestas"])
            }

    # Aqui manejamos la clasificacion de imagenes
    if intencion == "clasificar_imagen":
        if not CLASIFICADOR_DISPONIBLE:
            return {
                "intencion": "clasificar_imagen",
                "puntaje": puntaje,
                "respuesta": "El clasificador visual no esta disponible. Por favor, instala tensorflow para usar esta funcion."
            }
        # El mensaje deberia contener la ruta de la imagen
        # Se espera que el usuario proporcione la ruta despues de la intencion
        return {
            "intencion": "clasificar_imagen",
            "puntaje": puntaje,
            "respuesta": "Por favor, proporciona la ruta de la imagen para clasificar si es una bomba Grundfos u otra marca."
        }

    # Aqui manejaremos las respuestas para las intenciones poniendo en respuesta random despues de haber sido validadas
    if intencion in intenciones:
        plantilla = random.choice(intenciones[intencion]["respuestas"])
        return {
            "intencion": intencion,
            "puntaje": puntaje,
            "respuesta": plantilla
        }

    # Esta parte lo llamamos Fallback que es cuando no se entiende el mensaje y solicitamos que el usuario lo ponga de otra manera o haga otra consulta.
    return {
        "intencion": "desconocida",
        "puntaje": 0,
        "respuesta": "No estoy seguro de haber entendido. Puedes poner de nuevo tu solicitud? Por favor, intenta ser mas claro o especifico."
    }


# Ahorra vamos a realizar el flujo conversacional donde iniciaremos el chat con el usuario y manejaremos sus mensajes de manera interactiva.
def iniciar_chatbot(usuario_tipo="final"):
    historial = []

    print("Chatbot: Hola, soy tu asistente virtual de bombas de agua.")

    # En esta parte preguntamos al usuario si es final o distribuidor registrado y validamos su respuesta para poder dar las opciones y respuestas adecuadas segun su tipo.
    print("Eres un usuario final o distribuidor registrado?")
    usuario_tipo = input("Usuario (final/distribuidor): ").strip().lower()

    while usuario_tipo not in ["final", "distribuidor"]:
        print("Chatbot: Por favor, ingresa 'final' o 'distribuidor'.")
        usuario_tipo = input("Usuario (final/distribuidor): ").strip().lower()

    print(f"Chatbot: Has seleccionado '{usuario_tipo}'.")
    print("Chatbot: Bienvenido a Grundfos Service and Solutions")
    print("Chatbot: Puedes preguntarme por horarios, devoluciones, catalogo o algun distribuidor mas cercano de acuerdo a tu localidad.")

    if usuario_tipo == "distribuidor":
        print("Chatbot: Como distribuidor, tambien puedo ayudarte con garantias, entregas y documentacion tecnica.")

    if CLASIFICADOR_DISPONIBLE:
        print("Chatbot: Tambien puedo clasificar imagenes de placas de bombas.")
        print("Chatbot: Escribe 'clasificar imagen' y luego arrastra el archivo aqui o escribe su ruta.")
        print("Chatbot: Formatos soportados: JPG, JPEG, PNG, BMP, TIFF, WEBP")

    print("Chatbot: Escribe 'salir' para terminar.\n")

    # Variables de estado para manejar flujos multi-paso
    esperando_localidad = False
    mensaje_pendiente = None
    esperando_imagen = False

    while True:
        mensaje_usuario = input("Usuario: ")

        # Aqui validamos la entrada para ver si el usuario desea salir del chat
        if normalizar_texto(mensaje_usuario) == "salir":
            print("Chatbot: Gracias por comunicarte con Grundfos Service and Solutions. ¡Hasta pronto!")
            break

        # Manejar estado: esperando localidad para distribuidor
        if esperando_localidad:
            localidad = mensaje_usuario.strip()
            resultado = generar_respuesta(mensaje_pendiente, usuario_tipo, localidad=localidad, intencion_previa="consultar_distribuidor")
            esperando_localidad = False
            mensaje_pendiente = None
        # Manejar estado: esperando ruta de imagen
        elif esperando_imagen:
            ruta_imagen = mensaje_usuario.strip()
            # Limpiar comillas que vienen al arrastrar y soltar archivos en Windows
            if (ruta_imagen.startswith('"') and ruta_imagen.endswith('"')) or \
               (ruta_imagen.startswith("'") and ruta_imagen.endswith("'")):
                ruta_imagen = ruta_imagen[1:-1]

            # Validar que el archivo existe
            if not os.path.exists(ruta_imagen):
                resultado = {
                    "intencion": "clasificar_imagen",
                    "puntaje": 0,
                    "respuesta": f"No se encontro el archivo: '{ruta_imagen}'. Verifica la ruta e intenta de nuevo."
                }
            elif not os.path.isfile(ruta_imagen):
                resultado = {
                    "intencion": "clasificar_imagen",
                    "puntaje": 0,
                    "respuesta": f"La ruta proporcionada no es un archivo: '{ruta_imagen}'"
                }
            else:
                # Validar extension de imagen
                extensiones_validas = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')
                if not ruta_imagen.lower().endswith(extensiones_validas):
                    resultado = {
                        "intencion": "clasificar_imagen",
                        "puntaje": 0,
                        "respuesta": f"Formato de imagen no soportado. Usa: {', '.join(extensiones_validas)}"
                    }
                elif CLASIFICADOR_DISPONIBLE:
                    try:
                        clase, confianza = clasificar_placa(ruta_imagen)
                        resultado = {
                            "intencion": "clasificar_imagen",
                            "puntaje": 100,
                            "respuesta": f"Resultado: {clase} (Confianza: {round(confianza * 100, 2)}%)"
                        }
                    except Exception as e:
                        resultado = {
                            "intencion": "clasificar_imagen",
                            "puntaje": 0,
                            "respuesta": f"Error al clasificar la imagen: {str(e)}"
                        }
                else:
                    resultado = {
                        "intencion": "clasificar_imagen",
                        "puntaje": 0,
                        "respuesta": "El clasificador visual no esta disponible."
                    }
            esperando_imagen = False
        else:
            # En esta parte vemos lo de la fecha de garantia si el usuario ya dio un datecode (formato YYYY-MM-DD) para consultar garantia
            if re.match(r"\d{4}-\d{2}-\d{2}", mensaje_usuario):
                resultado = generar_respuesta(mensaje_usuario, usuario_tipo, datecode=mensaje_usuario, intencion_previa="consultar_garantia")
            else:
                resultado = generar_respuesta(mensaje_usuario, usuario_tipo)

            # En esta parte vemos si el mensaje del usuario tiene la intencion de consultar un distribuidor cercano
            if detectar_intencion(mensaje_usuario)[0] == "consultar_distribuidor" and not resultado.get("localidad_proporcionada", False):
                print("Chatbot: Por favor, proporciona tu localidad")
                esperando_localidad = True
                mensaje_pendiente = mensaje_usuario
                continue  # Saltar el resto del bucle y esperar la localidad

            # En esta parte manejamos la clasificacion de imagenes
            if detectar_intencion(mensaje_usuario)[0] == "clasificar_imagen":
                print("Chatbot: Por favor, proporciona la ruta de la imagen a clasificar.")
                print("Chatbot: Puedes arrastrar el archivo aqui o escribir la ruta completa (ej: C:\\imagenes\\bomba.jpg)")
                esperando_imagen = True
                continue  # Saltar el resto del bucle y esperar la ruta de la imagen

        # Aqui guardamos la interaccion en el historial
        historial.append({
            "mensaje_usuario": mensaje_usuario,
            "intencion_detectada": resultado["intencion"],
            "puntaje": resultado["puntaje"],
            "respuesta_chatbot": resultado["respuesta"]
        })

        # Aqui mostramos la respuesta del chatbot al usuario
        print(f"Chatbot: {resultado['respuesta']}\n")

    return pd.DataFrame(historial)


# En este punto, el chatbot ya ha terminado y se ha generado un historial de la conversacion en un DataFrame de pandas,
# que se puede utilizar para analisis posteriores o para guardar en un archivo si se desea.
# ahora vamos a realizar pruebas
# por ejemplo, podemos simular una conversacion con un usuario final y un distribuidor

# Mensajes
casos_prueba = [
    {"mensaje": "hola buenos dias", "usuario_tipo": "final", "intencion_esperada": "saludo"},
    {"mensaje": "cual es su horario de atencion", "usuario_tipo": "final", "intencion_esperada": "consultar_horario"},
    {"mensaje": "quiero saber el catalogo de bombas", "usuario_tipo": "final", "intencion_esperada": "consultar_catalogo"},
    {"mensaje": "mi bomba aun tiene garantia", "usuario_tipo": "final", "intencion_esperada": "consultar_garantia"},
    {"mensaje": "mi bomba aun tiene garantia", "usuario_tipo": "distribuidor", "intencion_esperada": "consultar_garantia"},
    {"mensaje": "quiero cambiar mi correo electronico", "usuario_tipo": "final", "intencion_esperada": "desconocida"},
    {"mensaje": "buenas tardes", "usuario_tipo": "final", "intencion_esperada": "saludo"},
    {"mensaje": "trabajan los sabados", "usuario_tipo": "final", "intencion_esperada": "consultar_horario"},
    {"mensaje": "politicas de devolucion", "usuario_tipo": "final", "intencion_esperada": "consultar_devolucion"},
    {"mensaje": "tipos de bombas", "usuario_tipo": "final", "intencion_esperada": "consultar_catalogo"},
    {"mensaje": "documentacion tecnica", "usuario_tipo": "distribuidor", "intencion_esperada": "consultar_manual"},
    {"mensaje": "problema con mi bomba", "usuario_tipo": "final", "intencion_esperada": "consultar_soporte"},
    {"mensaje": "cuando llega mi pedido", "usuario_tipo": "distribuidor", "intencion_esperada": "consultar_entregas"},
    {"mensaje": "distribuidor en Monterrey", "usuario_tipo": "final", "intencion_esperada": "consultar_distribuidor"},
    {"mensaje": "gracias por la ayuda", "usuario_tipo": "final", "intencion_esperada": "despedida"},
    {"mensaje": "quiero saber promociones", "usuario_tipo": "final", "intencion_esperada": "desconocida"}
]

# Guardamos los resultados de los casos de prueba en un historial para analisis posterior
historial_pruebas = []

def ejecutar_casos_prueba(casos_prueba):
    for caso in casos_prueba:
        mensaje = caso["mensaje"]
        usuario_tipo = caso["usuario_tipo"]
        intencion_esperada = caso["intencion_esperada"]

        intencion_detectada, _ = detectar_intencion(mensaje)
        # CORRECCION: Se pasa el mensaje original, no la intencion detectada
        resultado = generar_respuesta(mensaje, usuario_tipo)

        print(f"Mensaje: {mensaje}")
        print(f"Usuario tipo: {usuario_tipo}")
        print(f"Intencion esperada: {intencion_esperada}")
        print(f"Intencion detectada: {intencion_detectada}")
        print(f"Respuesta chatbot: {resultado['respuesta']}\n")

        historial_pruebas.append({
            "mensaje_usuario": mensaje,
            "intencion_detectada": intencion_detectada,
            "intencion_esperada": intencion_esperada,
            "correcto": intencion_detectada == intencion_esperada,
            "respuesta_chatbot": resultado["respuesta"]
        })

    df_resultados = pd.DataFrame(historial_pruebas)

    # Estas son las metricas de evaluacion del chatbot
    precision = df_resultados["correcto"].mean()
    tasa_fallback = (df_resultados["intencion_detectada"] == "desconocida").mean()

    print("Resultados de evaluacion del chatbot:")
    print("-------------------------------------")
    print(f"  Precision de intencion: {precision:.2%}")
    print(f"  Tasa de fallback: {tasa_fallback:.2%}")

    print(tabulate(df_resultados, headers="keys", tablefmt="fancy_grid"))


# Punto de entrada principal
if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "test":
        # Ejecutar casos de prueba
        ejecutar_casos_prueba(casos_prueba)
    elif len(sys.argv) > 1 and sys.argv[1] == "svm":
        # Evaluar modelo SVM
        print(f"Precision del modelo SVM: {accuracy:.2%}")
        print(classification_report(y_test, y_pred))
    else:
        # Iniciar chatbot interactivo
        iniciar_chatbot()

# Aqui se importan las librerías necesarias y se definen funciones para normalizar, tokenizar y aplicar stemming al texto.
import re
import random
import unicodedata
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

#Este import manda llamar las intenciones definidas para el chatbot
from intenciones import intenciones

# Descargar recursos necesarios (solo la primera vez) de las stopwords
nltk.download('stopwords')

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

# Aqui se define la función para normalizar texto, convirtiéndolo a minúsculas y eliminando acentos y caracteres especiales.
def normalizar_texto(texto):        
    texto = texto.lower()  # Aqui se convierte el texto a minúsculas
    texto = unicodedata.normalize("NFD", texto)  # Aqui se separan las letras de sus acentos
    texto = texto.encode("ascii", "ignore").decode("utf-8")  # Aqui se eliminan acentos y símbolos
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)  # Aqui se reemplaza lo que no sea letra por espacio
    texto = re.sub(r"\s+", " ", texto).strip()  # Aqui se juntan espacios repetidos
    return texto

# Aqui se define la función para preprocesar texto: normalización, tokenización, eliminación de stopwords y stemming.
def preprocesar_texto(texto):
    # Normalización
    texto = normalizar_texto(texto)
    # Tokenización
    tokens = tokenizer.tokenize(texto)
    # Eliminación de stopwords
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

#imprimir las primeras filas del dataset para verificar el preprocesamiento
print(df_dataset.head())

# Aqui se crea la matriz TF-IDF a partir del texto procesado del dataset
vectorizador = TfidfVectorizer()
X = vectorizador.fit_transform(df_dataset["texto_procesado"])

# Aqui se puede visualizar la matriz TF-IDF si se desea
# print(X.toarray())

# Aqui se define la variable objetivo (etiquetas) para el modelo, que corresponde a la columna "intencion" del dataset.
y = df_dataset["intencion"]

# Aqui dividimos el dataset en conjunto de entrenamiento y conjunto de prueba, manteniendo la proporción de cada clase (estratificación).
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=25,
    stratify=y
)

# en esta parte entrenamos el modelo SVM con los datos de entrenamiento
# y posteriormente podemos evaluar su desempeño en el conjunto de prueba
modelo_svm = LinearSVC()

# Entrenamos el modelo SVM con los datos de entrenamiento
modelo_svm.fit(
    X_train,
    y_train
)

# Evaluamos el desempeño del modelo en el conjunto de prueba
y_pred = modelo_svm.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
# print("Precisión en el conjunto de prueba:", accuracy)
# print(classification_report(y_test, y_pred))
# print("Matriz de confusión:")
# print(confusion_matrix(y_test, y_pred))


# ==========================================
# FUNCIONES DEL AVANCE 1 (CHATBOT POR REGLAS)
# Se conservan únicamente como referencia
# ==========================================

# # Aqui se define la función para tokenizar y aplicar stemming al texto.
def tokenizar_y_stem(texto):    
    texto = normalizar_texto(texto)
    tokens = tokenizer.tokenize(texto)
    stems = [stemmer.stem(token) for token in tokens]
    return tokens, stems

# # En esta funcion construimos un vocabulario basado en stems para cada intención
def construir_vocabulario_intenciones(intenciones):   
    vocabulario = {}
    for nombre_intencion, datos in intenciones.items():
        stems_intencion = []
        for ejemplo in datos["ejemplos"]:
            _, stems = tokenizar_y_stem(ejemplo) # el _ ignora los tokens originales, solo usamos los stems
            stems_intencion.extend(stems)
        vocabulario[nombre_intencion] = set(stems_intencion)
    return vocabulario

# # Generamos el vocabulario de stems para cada intención
vocabulario_intenciones = construir_vocabulario_intenciones(intenciones)

# # En este for mostramos el vocabulario de stems para cada intención
# for k, v in vocabulario_intenciones.items():
#     print(f"{k:20s} -> {sorted(v)}")



# Aqui definimos la funcion para detectar la intencion de un mensaje y devolver la mejor coincidencia de stems del vocabulario de intenciones y su puntaje obtenido
def detectar_intencion(mensaje):    
    # aqui usamos la funcion tokenizar_y_stem para obtener los stems del mensaje, en _ ignoramos los tokens originales
    _, stems_mensaje = tokenizar_y_stem(mensaje)
    stems_mensaje = set(stems_mensaje)  # En este paso usamos un set para eliminar duplicados

    # Inicializamos el diccionario de puntajes para cada intención
    puntajes = {}

    # Comparamos los stems del mensaje con los stems de cada intención para calcular coincidencias
    for intencion, stems_intencion in vocabulario_intenciones.items():
        coincidencias = stems_mensaje.intersection(stems_intencion)
        puntajes[intencion] = len(coincidencias)

    # Seleccionamos la intención con mayor coincidencia y obtenemos su puntaje correspondiente
    mejor_intencion = max(puntajes, key=puntajes.get)
    mejor_puntaje = puntajes[mejor_intencion]

    # Verificamos si no hubo coincidencias, si no hubo coincidencias devolvemos "desconocida"
    if mejor_puntaje == 0:
        return "desconocida", 0

    return mejor_intencion, mejor_puntaje

#aqui realizamos la funcion de calcular la garantía considerando el datecode y la fecha actual donde si excede los 30 meses se cuenta que ya expiro
def calcular_garantia(datecode):
    from datetime import datetime
    if not datecode:
        return "No se proporcionó el datecode."
    fecha_fabricacion = datetime.strptime(datecode, "%Y-%m-%d")
    fecha_actual = datetime.now()
    meses_transcurridos = (fecha_actual.year - fecha_fabricacion.year) * 12 + (fecha_actual.month - fecha_fabricacion.month)
    if meses_transcurridos > 30:
        return "La garantía ha expirado."
    else:
        return f"La garantía sigue vigente. Meses transcurridos: {meses_transcurridos}"



# Aqui realizamos la funcion que obtiene el distribuidor más cercano a una localidad dada
def obtener_distribuidor_cercano(localidad):
    # Aquí devolvemos el distribuidor más cercano según la localidad proporcionada
    # Por simplicidad, Estos distribuidores son ficticios y se asignan directamente según la localidad.
    distribuidores = {
        "Ciudad de México": "Bomba Azteca",
        "Guadalajara": "Hidrobomba del Bajío",
        "Monterrey": "Bombas del Norte",
        "Puebla": "AquaImpulso",
        "Tijuana": "HidroFuerza Fronteriza",
        "Mérida": "Bombas Mayas",
        "Cancún": "Caribe Bombas",
        "León": "Impulsora Guanajuato",
        "Querétaro": "AquaTorque Querétaro",
        "Toluca": "Bombas del Valle",
        "Aguascalientes": "HidroCentro Aguascalientes",
        "Mérida": "TurboBomba Yucatán",
        "Veracruz": "Costa Bombas Veracruz",
        "San Luis Potosí": "Presión SLP",
        "Chihuahua": "Bomba Sierra Norte",
        "Mexicali": "HidroMexicali",
        "Saltillo": "Bombas del Desierto",
        "Hermosillo": "Sonora Flow Pumps",
        "Culiacán": "AquaNorte Culiacán",
        "Oaxaca": "Bombas Mixtecas",
        "Cancún": "Caribe Bombas"
    }

    return distribuidores.get(localidad, None)




# Aqui definimos la funcion para generar la respuesta del chatbot considerando la intención detectada, el tipo de usuario y casos especiales
def generar_respuesta(mensaje, usuario_tipo="final", datecode=None, localidad=None):
    # Primero detectamos la intención del mensaje
    intencion, puntaje = detectar_intencion(mensaje)

    # En esta parte definimos las intenciones permitidas para el usuario final (usuaruio general)
    intenciones_final = ["saludo", "consultar_horario", "consultar_contacto", "consultar_devolucion", "consultar_manual", "consultar_distribuidor", "despedida", "desconocida"]

    # Esta es una medida de seguridad para evitar que usuarios finales accedan a información que solo se les brindaria a usuarios registrados o distribuidores y de paso les informamos que no tienen acceso a esa información.
    if usuario_tipo == "final" and intencion not in intenciones_final:
        return {
            "intencion": intencion,
            "puntaje": puntaje,
            "respuesta": "Esa información está disponible solo para distribuidores registrados. Por favor, contacta a un distribuidor para obtener más detalles."
        }

    # en esta parte manejamos cuando el cliente nos de su ciudad, poder darle el nmobre de nuestro disctruidor mas cercano a esa localidad
    if intencion == "consultar_distribuidor":
        if localidad:
            distribuidor_cercano = obtener_distribuidor_cercano(localidad)
            if distribuidor_cercano:
                return {
                    "intencion": "consultar_distribuidor",
                    "puntaje": puntaje,
                    "respuesta": f"El distribuidor más cercano a {localidad} es {distribuidor_cercano}."
                }
            else:
                return {
                    "intencion": "consultar_distribuidor",
                    "puntaje": puntaje,
                    "respuesta": f"No se encontró un distribuidor cercano a {localidad}."
                }
        else:
            return {
                "intencion": "consultar_distribuidor",
                "puntaje": puntaje,
                "respuesta": "Por favor, proporciona tu localidad para poder encontrar el distribuidor más cercano."
            }

    # Aqui manejamos el caso de consultar garantía para distribuidores, considerando si ya tenemos el datecode o no.
    if intencion == "consultar_garantia" and usuario_tipo == "distribuidor":
        if datecode:  # si ya nos dio el datecode
            return {
                "intencion": intencion,
                "puntaje": puntaje,
                "respuesta": calcular_garantia(datecode)
            }
        else:  # si aún no tenemos el datecode
            return {
                "intencion": intencion,
                "puntaje": puntaje,
                "respuesta": random.choice(intenciones[intencion]["respuestas"]) 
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
        "respuesta": "No estoy seguro de haber entendido. Puedes poner de nuevo tu solicitud? Por favor, intenta ser más claro o específico."
    }


# Ahorra vamos a realizar el flujo conversacional donde iniciaremos el chat con el usuario y manejaremos sus mensajes de manera interactiva.
def iniciar_chatbot(usuario_tipo="final"):
    historial = []

    print("Chatbot: Hola, soy tu asistente virtual de bombas de agua.")

    # En esta parte preguntamos al usuario si es final o distribuidor registrado y validamos su respuesta para poder dar las opciones y respuestas adecuadas según su tipo.
    print("Eres un usuario final o distribuidor registrado?")
    usuario_tipo = input("Usuario (final/distribuidor): ").strip().lower()

    while usuario_tipo not in ["final", "distribuidor"]:
        print("Chatbot: Por favor, ingresa 'final' o 'distribuidor'.")
        usuario_tipo = input("Usuario (final/distribuidor): ").strip().lower()

    print(f"Chatbot: Has seleccionado '{usuario_tipo}'.")
    print("Chatbot: Bienvenido a Grundfos Service and Solutions")
    print("Chatbot: Puedes preguntarme por horarios, devoluciones, catálogo o algun distribuidor mas cercano de acuerdo a tu localidad.")

    if usuario_tipo == "distribuidor":
        print("Chatbot: Como distribuidor, también puedo ayudarte con garantías, entregas y documentación técnica.")

    print("Chatbot: Escribe 'salir' para terminar.\n")

    while True:
        mensaje_usuario = input("Usuario: ")

        # Aqui validamos la entrada para ver si el usuario desea salir del chat
        if normalizar_texto(mensaje_usuario) == "salir":
            print("Chatbot: Gracias por comunicarte con Grundfos Service and Solutions. ¡Hasta pronto!")
            break

        # En esta parte vemos lo de la fecha de garantía si el usuario ya dio un datecode (formato YYYY-MM-DD) para consultar garantía
        if re.match(r"\d{4}-\d{2}-\d{2}", mensaje_usuario):
            resultado = generar_respuesta("consultar_garantia", usuario_tipo, datecode=mensaje_usuario)
        else:
            resultado = generar_respuesta(mensaje_usuario, usuario_tipo)

        # En esta parte vemos si el mensaje del usuario teien la intencion de consultar un distribuidor cercano
        if detectar_intencion(mensaje_usuario)[0] == "consultar_distribuidor":
            print("Chatbot: Por favor, proporciona tu localidad")
            localidad = input("Usuario: ").strip()
            resultado = generar_respuesta("consultar_distribuidor", usuario_tipo, localidad=localidad)

        # Aqui guardamos la interacción en el historial 
        historial.append({
            "mensaje_usuario": mensaje_usuario,
            "intencion_detectada": resultado["intencion"],
            "puntaje": resultado["puntaje"],
            "respuesta_chatbot": resultado["respuesta"]
        })

        # Aqui mostramos la respuesta del chatbot al usuario
        print(f"Chatbot: {resultado['respuesta']}\n")

    return pd.DataFrame(historial)



# En este punto, el chatbot ya ha terminado y se ha generado un historial de la conversación en un DataFrame de pandas,
# que se puede utilizar para análisis posteriores o para guardar en un archivo si se desea.
# ahora vamos a realizar pruebas 
# por ejemplo, podemos simular una conversación con un usuario final y un distribuidor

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

# Guardamos los resultados de los casos de prueba en un historial para análisis posterior
historial_pruebas = []

def ejecutar_casos_prueba(casos_prueba):
    for caso in casos_prueba:
        mensaje = caso["mensaje"]
        usuario_tipo = caso["usuario_tipo"]
        intencion_esperada = caso["intencion_esperada"]

        intencion_detectada, _ = detectar_intencion(mensaje)
        resultado = generar_respuesta(intencion_detectada, usuario_tipo)

        print(f"Mensaje: {mensaje}")
        print(f"Usuario tipo: {usuario_tipo}")
        print(f"Intención esperada: {intencion_esperada}")
        print(f"Intención detectada: {intencion_detectada}")
        print(f"Respuesta chatbot: {resultado['respuesta']}\n")

        historial_pruebas.append({
            "mensaje_usuario": mensaje,
            "intencion_detectada": intencion_detectada,
            "intencion_esperada": intencion_esperada,
            "correcto": intencion_detectada == intencion_esperada,
            "respuesta_chatbot": resultado["respuesta"]
        })

    df_resultados = pd.DataFrame(historial_pruebas)

    # Estas son las metricas de evaluación del chatbot
    precision = df_resultados["correcto"].mean()
    tasa_fallback = (df_resultados["intencion_detectada"] == "desconocida").mean()

    print("Resultados de evaluación del chatbot:")
    print("-------------------------------------")
    print(f"  Precisión de intención: {precision:.2%}")
    print(f"  Tasa de fallback: {tasa_fallback:.2%}")

    print(tabulate(df_resultados, headers="keys", tablefmt="fancy_grid"))




# Ejecutamos los casos de prueba o probamos el chatbot manual, aqui comentamos y descomentamos según sea el proceso
# ejecutar_casos_prueba(casos_prueba)

# Iniciamos el chatbot
iniciar_chatbot()
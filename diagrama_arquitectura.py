from graphviz import Digraph

def generar_diagrama_arquitectura():
    """Genera diagrama de flujo completo del sistema Grundfos"""
    dot = Digraph("Grundfos_Clasiificador_Flujo", format="png")
    dot.attr(rankdir="LR", bgcolor="white", nodesep="0.8", ranksep="0.7")
    dot.attr("node", shape="box", style="rounded,filled", fontname="Arial", fontsize="10", margin="0.2")
    dot.attr("edge", color="#666666", arrowsize="0.7", fontname="Arial", fontsize="9")

    # Nodos principales con iconos Unicode
    nodos = {
        "usuario": ("👤 Usuario\n(Streamlit UI)", "#E8F5E9", "#2E7D32"),
        "streamlit": ("📊 Streamlit Frontend\n:http://localhost:8501", "#E3F2FD", "#1565C0"),
        "api": ("🌐 Flask API\n:http://localhost:5000\n/ | /health | /chat | /predict", "#FFF3E0", "#EF6C00"),
        "intencion": ("🎯 Detección Intención\nTF-IDF + LinearSVC\n8 intenciones + 3 distribuidor", "#F3E5F5", "#7B1FA2"),
        "chatbot": ("💬 Chatbot Contextual\nRespuestas basadas en intención", "#E0F7FA", "#006064"),
        "imagen": ("🖼️ Subida de Imagen\n(streamlit file_uploader)", "#FFF8E1", "#F57F17"),
        "preprocesado": ("⚙️ Preprocesamiento\nRGB · 224×224 · Normalizar", "#FBE9E7", "#D84315"),
        "resnet": ("🧠 ResNet50\nClasificación\nGrundfos vs Otros", "#FCE4EC", "#C2185B"),
        "resultado": ("✅ Resultado\n:84.52% Grundfos\n:99.2ms latencia", "#E8F5E9", "#1B5E20"),
        "garantia": ("📅 Cálculo Garantía\nValidación datecode", "#F1F8E9", "#556B2F"),
        "distribuidor": ("📍 Búsqueda Distribuidor\nPor ciudad", "#F0F4C3", "#7A8450"),
        "log": ("📝 Registro y Métricas\nlatencia · errores", "#ECEFF1", "#455A64"),
    }

    for k, (t, f, c) in nodos.items():
        dot.node(k, t, fillcolor=f, color=c)

    # Flujo de conexión
    conexiones = [
        # Flujo de interacción
        ("usuario", "streamlit", "interfaz web"),
        ("streamlit", "api", "REST/JSON\n(8501 → 5000)"),

        # Ruta Chatbot
        ("api", "intencion", "mensaje"),
        ("intencion", "chatbot", "intención detectada"),
        ("chatbot", "resultado", "respuesta contextual"),
        ("chatbot", "garantia", "flujo garantía"),
        ("chatbot", "distribuidor", "flujo distribuidor"),

        # Ruta Clasificación de Imagen
        ("streamlit", "imagen", "botón clasificar"),
        ("imagen", "api", "POST /predict"),
        ("api", "preprocesado", "imagen binaria"),
        ("preprocesado", "resnet", "tensor 224×224"),
        ("resnet", "resultado", "predicción"),
        ("resultado", "chatbot", "resultado → mensaje"),

        # Métricas
        ("api", "log", "todas las peticiones"),
        ("preprocesado", "log", "tiempo preprocesado"),
        ("resnet", "log", "latencia inferencia"),
        ("chatbot", "log", "tiempo respuesta"),
        ("resultado", "log", "confianza de predicción"),
    ]

    for a, b, l in conexiones:
        dot.edge(a, b, label=l)

    # Subgrafos para organizar por tipos de flujo
    with dot.subgraph(name="cluster_chatbot") as c:
        c.attr(style="dashed", color="#7B1FA2", label="Flujo Chatbot")
        c.node("intencion")
        c.node("chatbot")
        c.node("garantia")
        c.node("distribuidor")

    with dot.subgraph(name="cluster_imagen") as c:
        c.attr(style="dashed", color="#C2185B", label="Flujo Clasificación")
        c.node("imagen")
        c.node("preprocesado")
        c.node("resnet")
        c.node("resultado")

    return dot

dot = generar_diagrama_arquitectura()
dot
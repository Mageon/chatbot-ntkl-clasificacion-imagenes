import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", st.secrets.get("API_URL", "http://localhost:5000"))

st.set_page_config(
    page_title="Chatbot Grundfos",
    page_icon="🔧",
    layout="wide"
)

st.title("🔧 Chatbot Grundfos - Asistente de Bombas de Agua")

# Estado de sesión
if "ultima_prediccion" not in st.session_state:
    st.session_state.ultima_prediccion = None
if "historial_chat" not in st.session_state:
    st.session_state.historial_chat = []
if "usuario_tipo" not in st.session_state:
    st.session_state.usuario_tipo = "final"

# Sidebar - Estado del servicio
with st.sidebar:
    st.subheader("Estado del servicio")
    try:
        salud = requests.get(f"{API_URL}/health", timeout=3).json()
        modelo_cargado = salud.get("modelo_cargado", False)
        st.success("API en línea")
        st.info(f"Modelo: {'Cargado' if modelo_cargado else 'No disponible'}")
    except:
        st.error("API fuera de línea")

    st.divider()
    st.subheader("Tipo de usuario")
    st.session_state.usuario_tipo = st.radio("Eres:", ["final", "distribuidor"],
                                              index=0 if st.session_state.usuario_tipo == "final" else 1)

    st.divider()
    st.caption("Formatos soportados: JPG, JPEG, PNG, BMP, TIFF, WEBP")

# Tabs principales
tab1, tab2 = st.tabs(["Chatbot", "Clasificador"])

# ==================== TAB CHATBOT ====================
with tab1:
    st.subheader("Consulta al Chatbot")

    for m in st.session_state.historial_chat:
        with st.chat_message(m["rol"]):
            st.write(m["contenido"])

    entrada = st.chat_input("Escribe tu pregunta...")

    if entrada:
        payload = {"mensaje": entrada, "usuario_tipo": st.session_state.usuario_tipo}

        try:
            r = requests.post(f"{API_URL}/chat", json=payload, timeout=30)
            if r.ok:
                datos = r.json()
                respuesta = datos.get("respuesta", "Sin respuesta")
            else:
                respuesta = f"Error: {r.json().get('error', 'desconocido')}"
        except Exception as e:
            respuesta = "No se pudo conectar al servicio."

        st.session_state.historial_chat.extend([
            {"rol": "user", "contenido": entrada},
            {"rol": "assistant", "contenido": respuesta}
        ])

        st.rerun()

    if st.button("Limpiar historial"):
        st.session_state.historial_chat = []
        st.rerun()

# ==================== TAB CLASIFICADOR ====================
with tab2:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Subir imagen de placa")
        archivo = st.file_uploader(
            "Selecciona una imagen",
            type=["jpg", "jpeg", "png", "bmp", "tiff", "webp"]
        )

        if archivo is not None:
            st.image(archivo, caption="Imagen cargada", width=300)

            if st.button("Clasificar con ResNet50", type="primary"):
                with st.spinner("Analizando con IA..."):
                    try:
                        r = requests.post(
                            f"{API_URL}/predict",
                            files={"file": (archivo.name, archivo.getvalue(), archivo.type)},
                            timeout=30
                        )

                        if r.ok:
                            st.session_state.ultima_prediccion = r.json()
                            st.success("Clasificación completada")
                        else:
                            st.error(r.json().get("error", "Error desconocido"))
                    except Exception as e:
                        st.error("No se pudo conectar al servicio")

    with col2:
        d = st.session_state.ultima_prediccion

        if d is None:
            st.info("Arrastra una imagen de la placa de la bomba para clasificarla")
            st.markdown("""
            **¿Qué clasifica?**
            - **Grundfos**: Placas de bombas Grundfos
            - **Otros fabricantes**: Placas de marcas diferentes
            """)
        else:
            st.subheader("Resultado de clasificación")
            c1, c2, c3 = st.columns(3)
            c1.metric("Clase", d["clase_predicha"])
            c2.metric("Confianza", f"{d['confianza']:.1%}")
            c3.metric("Latencia", f"{d['latencia_ms']:.1f} ms")

            if d["todas_probabilidades"]:
                st.markdown("**Probabilidades:**")
                for clase, prob in d["todas_probabilidades"].items():
                    st.progress(prob, text=f"{clase}: {prob:.1%}")

                if st.button("Preguntar sobre resultado"):
                    contexto = f"La imagen fue clasificada como {d['clase_predicha']} con {d['confianza']:.1%} de confianza."
                    if "historial_chat" not in st.session_state:
                        st.session_state.historial_chat = []
                    st.session_state.historial_chat.append({
                        "rol": "assistant",
                        "contenido": contexto + " ¿Qué te gustaría saber?"
                    })
                    st.rerun()

# ==================== MÉTRICAS ====================
if st.sidebar.expander("Estadísticas"):
    try:
        metrics = requests.get(f"{API_URL}/metrics", timeout=3).json()
        st.metric("Solicitudes totales", metrics.get("solicitudes", 0))
        st.metric("Tasa de error", f"{metrics.get('tasa_error', 0)*100:.1f}%")
        st.metric("Latencia promedio", f"{metrics.get('latencia_promedio_ms', 0):.1f} ms")
    except:
        st.info("Sin datos de métricas")
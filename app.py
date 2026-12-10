import os
import io
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image
import speech_recognition as sr
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# ==============================================================================
# CONFIGURACIÓN GENERAL DE LA APLICACIÓN (CODIGO 3 - GRUPO 338)
# ==============================================================================
st.set_page_config(
    page_title="codigo 3",
    page_icon="🎮",
    layout="wide"
)

ACCION_S1 = {
    "alto_rendimiento": "Excelente desempeño: mantén tu ruta de caída, ritmo de rotación y selección de enfrentamientos.",
    "requiere_ajuste_tactico": "Desempeño intermedio: prioriza posicionamiento en zona segura y asegura curaciones antes de pelear.",
    "riesgo_eliminacion_temprana": "Alerta de eliminación temprana: evita zonas de caída saturadas y asegúrate de equiparte antes del primer duelo."
}

RESPUESTA_S2 = {
    "analizar_rendimiento": "Diagnóstico estadístico: revisa el historial disponible y equilibra supervivencia (>12 min) con daño efectivo (>1,200 pts).",
    "recomendacion_tactica": "Consejo táctico: aterriza en zonas periféricas, asegura cobertura antes de disparar y rota con anticipación al cierre del círculo.",
    "consulta_pantalla_hud": "Análisis visual solicitado: sube tu captura en la sección de Visión Artificial (S3) para identificar el estado del HUD."
}

PANTALLAS_INFO = {
    "victoria_booyah": "Pantalla de Victoria (Booyah / Top 1) — Desenlace óptimo de la partida.",
    "eliminacion_derrota": "Pantalla de Eliminación / Derrota — Caída antes del cierre final.",
    "inventario_loot": "Interfaz de Mochila / Equipamiento — Gestión de armas y recursos."
}

# ==============================================================================
# CARGA Y ENTRENAMIENTO DE MODELOS (S1 ML, S2 NLP, S3 VISIÓN)
# ==============================================================================
@st.cache_resource
def entrenar_modelos():
    # S1: Machine Learning (Clasificación de rendimiento por estadísticas)
    df_partidas = pd.read_csv("datos/partidas.csv")
    features = ["eliminaciones", "posicion_final", "tiempo_supervivencia_min", "dano_total", "precision_disparo"]
    X = df_partidas[features]
    y = df_partidas["nivel_desempeno"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    modelo_s1 = RandomForestClassifier(n_estimators=100, random_state=42)
    modelo_s1.fit(X_train, y_train)
    acc_s1 = accuracy_score(y_test, modelo_s1.predict(X_test))

    # S2: Procesamiento de Lenguaje Natural (Clasificación de consultas)
    df_consultas = pd.read_csv("datos/consultas.csv")
    Xc_train, Xc_test, yc_train, yc_test = train_test_split(
        df_consultas["consulta"], df_consultas["intencion"], test_size=0.25, random_state=42, stratify=df_consultas["intencion"]
    )
    modelo_s2 = make_pipeline(TfidfVectorizer(), MultinomialNB())
    modelo_s2.fit(Xc_train, yc_train)
    acc_s2 = accuracy_score(yc_test, modelo_s2.predict(Xc_test))

    return modelo_s1, acc_s1, df_partidas, modelo_s2, acc_s2

def extraer_histograma_rgb(imagen_pil):
    img = imagen_pil.convert("RGB").resize((128, 128))
    arr = np.array(img)
    hist_r = np.histogram(arr[:, :, 0], bins=16, range=(0, 256))[0]
    hist_g = np.histogram(arr[:, :, 1], bins=16, range=(0, 256))[0]
    hist_b = np.histogram(arr[:, :, 2], bins=16, range=(0, 256))[0]
    vec = np.concatenate([hist_r, hist_g, hist_b]).astype(float)
    norm = np.linalg.norm(vec)
    return vec / norm if norm > 0 else vec

def clasificar_consulta(modelo, consulta):
    consulta_limpia = consulta.strip().lower()
    if consulta_limpia in {"precision", "precisión"}:
        return "analizar_rendimiento"
    if any(frase in consulta_limpia for frase in ("que cambio", "qué cambio", "que debo cambiar", "qué debo cambiar")):
        return "recomendacion_tactica"
    return modelo.predict([consulta_limpia])[0]

def validar_entrada_partida(eliminaciones, posicion, tiempo, dano, precision):
    return (
        0 <= eliminaciones <= 50
        and 1 <= posicion <= 100
        and 1 <= tiempo <= 45
        and 0 <= dano <= 10000
        and 0.01 <= precision <= 1.0
    )

def mostrar_analisis_partida(modelo, df_partidas, eliminaciones, posicion, tiempo, dano, precision):
    if not validar_entrada_partida(eliminaciones, posicion, tiempo, dano, precision):
        st.warning("Hay valores fuera de rango. Revisa las métricas antes de analizar la partida.")
        return

    entrada = pd.DataFrame([{
        "eliminaciones": eliminaciones,
        "posicion_final": posicion,
        "tiempo_supervivencia_min": tiempo,
        "dano_total": dano,
        "precision_disparo": precision
    }])
    prediccion = modelo.predict(entrada)[0]
    st.success(f"Nivel de desempeño detectado: **{prediccion}**")
    st.info(f"Diagnóstico táctico: {ACCION_S1.get(prediccion, 'Revisión general')}")

    # Comparativa contra mejores y peores partidas del historial
    st.markdown("#### Comparativa contra tu historial registrado (`datos/partidas.csv`)")
    columnas = ["eliminaciones", "posicion_final", "tiempo_supervivencia_min", "dano_total", "precision_disparo"]
    mejores = df_partidas[df_partidas["nivel_desempeno"] == "alto_rendimiento"][columnas].mean().round(2)
    peores = df_partidas[df_partidas["nivel_desempeno"] == "riesgo_eliminacion_temprana"][columnas].mean().round(2)
    comp_df = pd.DataFrame({
        "Tu partida actual": entrada.iloc[0],
        "Promedio Mejores (Top)": mejores,
        "Promedio Peores (Temprana)": peores
    })
    st.dataframe(
        comp_df,
        width="stretch",
        alt="Comparación de esta partida con los promedios de alto y bajo rendimiento",
    )

@st.cache_resource
def cargar_referencias_vision():
    base_vision = "datos/capturas_ejemplo"
    referencias = {}
    if not os.path.exists(base_vision):
        return referencias
    for categoria in os.listdir(base_vision):
        ruta_cat = os.path.join(base_vision, categoria)
        if os.path.isdir(ruta_cat):
            vectores = []
            for archivo in os.listdir(ruta_cat):
                if archivo.lower().endswith((".png", ".jpg", ".jpeg")):
                    try:
                        img = Image.open(os.path.join(ruta_cat, archivo))
                        vectores.append(extraer_histograma_rgb(img))
                    except Exception:
                        pass
            if vectores:
                referencias[categoria] = np.mean(vectores, axis=0)
    return referencias

def clasificar_imagen(imagen_pil, referencias):
    if not referencias:
        return None, 0.0
    vec_consulta = extraer_histograma_rgb(imagen_pil)
    mejor_cat = None
    mejor_sim = -1.0
    for cat, vec_ref in referencias.items():
        denom = np.linalg.norm(vec_consulta) * np.linalg.norm(vec_ref)
        sim = float(np.dot(vec_consulta, vec_ref) / denom) if denom > 0 else 0.0
        if sim > mejor_sim:
            mejor_sim = sim
            mejor_cat = cat
    return mejor_cat, mejor_sim

# Inicializar modelos
modelo_s1, acc_s1, df_partidas, modelo_s2, acc_s2 = entrenar_modelos()
referencias_s3 = cargar_referencias_vision()
df_catalogo = pd.read_csv("datos/catalogo_pantallas.csv")
st.session_state.setdefault("historial_partidas", [])

# ==============================================================================
# INTERFAZ DE USUARIO EN STREAMLIT
# ==============================================================================
st.title("codigo 3")
st.caption("CECyTEM Plantel 33 Capula • Módulo II • Grupo 338 • Desarrollado por Yoali")

with st.expander("📊 Métricas de validación de los modelos (Conjunto de prueba 25%)", expanded=False):
    c1, c2, c3 = st.columns(3)
    c1.metric("Exactitud S1 (Machine Learning)", f"{acc_s1*100:.1f}%")
    c2.metric("Exactitud S2 (Lenguaje Natural)", f"{acc_s2*100:.1f}%")
    c3.metric("Clases Visuales S3 (Visión)", f"{len(referencias_s3)} categorías")

tab1, tab2, tab3 = st.tabs([
    "1️⃣ S1: Análisis de Partidas (ML)",
    "2️⃣ S2: Consulta al Coach (NLP + Voz)",
    "3️⃣ S3: Reconocimiento de Capturas (Visión)"
])

# ------------------------------------------------------------------------------
# PESTAÑA 1: MACHINE LEARNING (S1)
# ------------------------------------------------------------------------------
with tab1:
    st.subheader("Registra tus últimas partidas")
    st.caption("Guarda hasta 10 partidas durante esta sesión para consultarlas en S1 y S2.")
    with st.form("registro_ultimas_partidas", clear_on_submit=True):
        col_reg_a, col_reg_b = st.columns(2)
        with col_reg_a:
            reg_eliminaciones = st.number_input(
                "Registro: eliminaciones", min_value=0, max_value=50, value=5
            )
            reg_posicion = st.number_input(
                "Registro: posición final", min_value=1, max_value=100, value=6
            )
            reg_tiempo = st.number_input(
                "Registro: supervivencia (minutos)", min_value=1, max_value=45, value=13
            )
        with col_reg_b:
            reg_dano = st.number_input(
                "Registro: daño total", min_value=0, max_value=10000, value=1150
            )
            reg_precision = st.slider(
                "Registro: precisión de disparo (%)", min_value=1, max_value=100, value=28
            ) / 100.0
        guardar_partida = st.form_submit_button("Registrar partida")

    if guardar_partida:
        if not validar_entrada_partida(
            reg_eliminaciones, reg_posicion, reg_tiempo, reg_dano, reg_precision
        ):
            st.warning("Hay valores fuera de rango. Revisa las métricas antes de registrar.")
        else:
            st.session_state["historial_partidas"].append({
                "eliminaciones": reg_eliminaciones,
                "posicion_final": reg_posicion,
                "tiempo_supervivencia_min": reg_tiempo,
                "dano_total": reg_dano,
                "precision_disparo": reg_precision,
            })
            st.session_state["historial_partidas"] = st.session_state["historial_partidas"][-10:]
            st.success("Partida agregada al historial de esta sesión.")

    historial_partidas = st.session_state["historial_partidas"]
    if historial_partidas:
        historial_df = pd.DataFrame(historial_partidas)
        historial_df["nivel_desempeno"] = modelo_s1.predict(historial_df)
        st.dataframe(
            historial_df,
            width="stretch",
            alt="Partidas registradas en esta sesión y su nivel de desempeño",
        )
        st.caption(f"{len(historial_df)} de 10 partidas en el historial de esta sesión.")

    st.subheader("Evaluación estadística de rendimiento por partida")
    col_a, col_b = st.columns(2)
    with col_a:
        eliminaciones = st.number_input("Eliminaciones (Kills)", min_value=0, max_value=50, value=5)
        posicion = st.number_input("Posición final (1 = Victoria)", min_value=1, max_value=100, value=6)
        tiempo = st.number_input("Tiempo de supervivencia (minutos)", min_value=1, max_value=45, value=13)
    with col_b:
        dano = st.number_input("Daño total infligido", min_value=0, max_value=10000, value=1150)
        precision = st.slider("Precisión de disparo (%)", min_value=1, max_value=100, value=28) / 100.0

    if st.button("Analizar partida con Machine Learning", type="primary"):
        mostrar_analisis_partida(
            modelo_s1, df_partidas, eliminaciones, posicion, tiempo, dano, precision
        )

# ------------------------------------------------------------------------------
# PESTAÑA 2: PROCESAMIENTO DE LENGUAJE NATURAL (S2)
# ------------------------------------------------------------------------------
with tab2:
    st.subheader("Pregunta a tu entrenador en lenguaje natural (voz o texto)")
    audio_grabado = st.audio_input("Graba tu pregunta por voz (opcional)")
    texto_transcrito = ""
    if audio_grabado is not None:
        reconocedor = sr.Recognizer()
        try:
            with sr.AudioFile(audio_grabado) as fuente:
                audio_data = reconocedor.record(fuente)
                texto_transcrito = reconocedor.recognize_google(audio_data, language="es-MX")
                st.success(f"Transcripción detectada: {texto_transcrito}")
        except Exception:
            st.warning("No se pudo transcribir el audio automáticamente. Escribe tu consulta abajo.")

    consulta_usuario = st.text_area(
        "Escribe tu pregunta sobre tu rendimiento o estrategia:",
        value=texto_transcrito if texto_transcrito else "¿Qué diferencias hay entre mis mejores y peores partidas?"
    )

    if st.button("Interpretar consulta con NLP", type="primary"):
        texto_limpio = consulta_usuario.strip().lower()
        if not texto_limpio:
            st.warning("Por favor escribe una pregunta válida antes de analizar.")
        else:
            intencion = clasificar_consulta(modelo_s2, texto_limpio)
            st.success(f"Intención identificada: **{intencion}**")
            st.info(RESPUESTA_S2.get(intencion, "Consulta procesada correctamente."))

            if intencion == "analizar_rendimiento":
                historial_usuario = pd.DataFrame(st.session_state["historial_partidas"])
                if not historial_usuario.empty:
                    prom_kills = historial_usuario["eliminaciones"].mean()
                    prom_dano = historial_usuario["dano_total"].mean()
                    prom_supervivencia = historial_usuario["tiempo_supervivencia_min"].mean()
                    porcentaje_top3 = (historial_usuario["posicion_final"] <= 3).mean() * 100
                    st.write(
                        f"**Tus últimas {len(historial_usuario)} partidas registradas:** "
                        f"promedias **{prom_kills:.1f} eliminaciones**, **{prom_dano:.0f} pts de daño** "
                        f"y **{prom_supervivencia:.1f} min** de supervivencia. "
                        f"Tu porcentaje de Top 3 es **{porcentaje_top3:.0f}%**."
                    )
                else:
                    prom_kills = df_partidas["eliminaciones"].mean()
                    prom_top = df_partidas[df_partidas["posicion_final"] <= 3]["dano_total"].mean()
                    prom_low = df_partidas[df_partidas["posicion_final"] > 15]["dano_total"].mean()
                    st.write(
                        "Aún no hay partidas propias registradas en esta sesión. "
                        f"**Conjunto de referencia:** promedio de **{prom_kills:.1f} eliminaciones**; "
                        f"las partidas Top 3 promedian **{prom_top:.0f} pts de daño** y las posiciones "
                        f"posteriores al lugar 15 promedian **{prom_low:.0f} pts**."
                    )

# ------------------------------------------------------------------------------
# PESTAÑA 3: VISIÓN ARTIFICIAL (S3)
# ------------------------------------------------------------------------------
with tab3:
    st.subheader("Clasificación de capturas de pantalla del videojuego")
    archivo_img = st.file_uploader("Sube una captura de pantalla (.png, .jpg, .jpeg)", type=["png", "jpg", "jpeg"])

    if archivo_img is not None:
        try:
            imagen = Image.open(archivo_img)
            col_img, col_res = st.columns([1, 1])
            with col_img:
                st.image(
                    imagen,
                    caption="Captura subida por el jugador",
                    width="stretch",
                    alt="Captura del videojuego que se analizará para clasificar su pantalla",
                )
            with col_res:
                categoria_vis, similitud = clasificar_imagen(imagen, referencias_s3)
                if categoria_vis is None:
                    st.error("No se encontraron imágenes de referencia en `datos/capturas_ejemplo/`.")
                else:
                    st.success(f"Pantalla detectada: **{categoria_vis}** (Similitud: {similitud*100:.1f}%)")
                    st.info(PANTALLAS_INFO.get(categoria_vis, "Pantalla reconocida."))
                    fila_cat = df_catalogo[df_catalogo["pantalla"] == categoria_vis]
                    if not fila_cat.empty:
                        st.write(f"**Patrón detectado:** {fila_cat.iloc[0]['patron_detectado']}")
                        st.write(f"**Acción recomendada:** {fila_cat.iloc[0]['accion_recomendada']}")
        except Exception:
            st.error("El archivo subido no es una imagen válida o está dañado.")

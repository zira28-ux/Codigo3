# codigo 3 — GameSense | Grupo 338

**Proyecto Integrador del Módulo II · CECyTEM Plantel 33 Capula**  
**Proyecto elegido:** GameSense (videojuegos) · **Aplicación:** codigo 3

La actividad presenta cuatro opciones de proyecto integrador: GameSense, Catrina IA, MoodBeat y FutbolIA. El equipo eligió **GameSense**. La plantilla de mantenimiento descargada junto con la guía se usa únicamente como ejemplo técnico de estructura; no es el proyecto integrador que se entrega.

## El problema

Nuestro sistema ayuda a jugadores de videojuegos Battle Royale (Free Fire, PUBG Mobile y similares) a entender su rendimiento y decidir qué mejorar, a partir de las estadísticas de sus partidas, preguntas en español y capturas de pantalla, entregando una evaluación, recomendaciones y una clasificación visual. Hoy suelen revisar cada partida por separado, sin identificar patrones entre sus resultados.

**Usuarios:** jugadores del plantel que desean revisar sus partidas antes de volver a jugar.  
**Finalidad:** ofrecer un entrenador de videojuegos sencillo, interactivo y explicable.

## Alcance del MVP

**Sí o sí:**

1. Clasificar una partida y compararla con el conjunto de referencia.
2. Registrar hasta 10 partidas durante la sesión y consultar su resumen en lenguaje natural o por voz.
3. Clasificar una captura del juego como victoria, derrota o inventario.

**Si sobra tiempo:** guardar historiales entre sesiones, leer cifras del HUD con OCR y sustituir los mockups sintéticos por capturas reales autorizadas de distintos dispositivos.

## Los tres submódulos

| Submódulo | Función en GameSense | Datos / método | Resultado documentado |
|---|---|---|---|
| **S1 · Machine Learning** | Clasifica el rendimiento de una partida nueva y permite comparar las últimas partidas registradas con el conjunto de referencia. | 100 registros etiquetados; `RandomForestClassifier`; separación estratificada 75/25. | **96.0%** de exactitud en el conjunto de prueba registrado en la bitácora del proyecto. |
| **S2 · Lenguaje natural y voz** | Clasifica preguntas escritas o transcritas y muestra un diagnóstico o recomendación. | 94 consultas etiquetadas en tres intenciones; TF-IDF + Naive Bayes. La voz se transcribe en español con SpeechRecognition y el servicio de Google. | **87.5%** de exactitud en la prueba registrada en la bitácora del proyecto. |
| **S3 · Visión artificial** | Clasifica una captura como victoria, derrota o inventario. | 30 referencias por categoría; histogramas RGB y similitud coseno. | **30/30** mockups de validación independientes del conjunto de referencia se clasificaron en su categoría. |

Las exactitudes de S1 y S2 corresponden a la validación guardada del modelo; las pruebas de flujo de esta entrega están separadas en `datos/pruebas.csv` y se reportan abajo. S3 usa 30 referencias y 10 imágenes de validación por categoría, todas ilustraciones HUD sintéticas generadas con semillas separadas. El 30/30 mide el desempeño sobre mockups del mismo generador; no estima el desempeño con capturas reales de partidas.

## Los datos

Los datos fueron preparados y etiquetados por Yoali. Los conjuntos tabulares de partidas y consultas son **simulados con ejemplos realistas**; no son registros personales de jugadores.

| Archivo / columnas | Qué significa | Ejemplo | Origen |
|---|---|---|---|
| `datos/partidas.csv`: `id_partida`, `mapa`, `eliminaciones`, `posicion_final`, `tiempo_supervivencia_min`, `dano_total`, `precision_disparo`, `nivel_desempeno` | Partidas y etiqueta de rendimiento para S1. Hay 100 filas: 35 de alto rendimiento, 35 de ajuste táctico y 30 de riesgo temprano. | `P001`, `Bermuda`, 8 eliminaciones, posición 1, 18 min, 2100 de daño, 0.45 de precisión. | Datos simulados realistas y etiquetados por el equipo. |
| `datos/consultas.csv`: `consulta`, `intencion` | Preguntas de jugador y su intención para S2. Hay 94 filas: 32 de análisis, 32 tácticas y 30 sobre capturas. | `que debo mejorar para sobrevivir mas tiempo` → `recomendacion_tactica`. | Preguntas redactadas y etiquetadas por el equipo. |
| `datos/catalogo_pantallas.csv`: `pantalla`, `descripcion`, `patron_detectado`, `accion_recomendada` | Significado de cada clase visual y orientación para interpretarla. | `victoria_booyah` → registrar como referencia positiva y replicar la ruta de caída. | Catálogo descriptivo elaborado por el equipo. |
| `datos/capturas_ejemplo/<categoria>/*.png` | 90 imágenes de referencia que usa S3: 30 por categoría. | `datos/capturas_ejemplo/inventario_loot/inventario_loot_1.png`. | Mockups HUD sintéticos; se generan con `scripts/generar_capturas_sinteticas.py`. |
| `datos/capturas_validacion/<categoria>/*.png` | 30 imágenes de validación apartadas: 10 por categoría, no cargadas por la app. | `datos/capturas_validacion/victoria_booyah/victoria_booyah_validacion_01.png`. | Mockups HUD sintéticos con semillas separadas de las referencias. |
| `datos/pruebas.csv` | Casos definidos antes de ejecutar la matriz; cubren S1, S2, S3, límites, errores y sorpresas. | Métricas de una partida + una consulta + la clase de imagen esperada. | Casos de prueba del equipo. |

## Cómo se instala y ejecuta

Se requiere Python 3.10 o posterior. Para reproducirlo desde una copia nueva:

```bash
git clone https://github.com/zira28-ux/Codigo3.git
cd Codigo3
pip install -r requirements.txt
streamlit run app.py
```

Abre `http://localhost:8501`. En la pestaña S1 se pueden registrar hasta 10 partidas en la sesión actual; el registro se reinicia al cerrar o recargar la sesión. En S2 se puede escribir una pregunta o grabarla; la transcripción requiere internet. En S3 se carga una captura `.png`, `.jpg` o `.jpeg`.

## Enlaces

- **Repositorio:** [zira28-ux/Codigo3](https://github.com/zira28-ux/Codigo3)
- **App publicada:** [gamesense-338-yoali.streamlit.app](https://gamesense-338-yoali.streamlit.app). El 10 de diciembre de 2026 se redeplegó desde `main` (`app.py`) y se comprobó en navegador que abre, registra y analiza una partida S1, y clasifica una consulta S2 con resumen de sesión. La carga visual S3 está cubierta con AppTest; no se completó una carga desde el selector del navegador.

## Pruebas

La matriz completa está en `datos/pruebas.csv`. La suite local tiene **4 pruebas automatizadas**; los 10 casos se ejecutaron con Streamlit `AppTest` y cubren S1/S2/S3 según aplican, pregunta vacía, métricas inválidas e imagen dañada: **10 de 10 casos aprobados**. Además, S3 clasificó correctamente **30 de 30** mockups apartados de validación, y el recorrido de demo pasa con una partida, pregunta e imagen no vistas. También se comprobó que el registro conserve las 10 partidas más recientes y que S2 genere un resumen a partir de ellas.

Para volver a correr la suite automatizada después de instalar las dependencias:

```bash
python -m unittest discover -s tests -v
```

| # | Tipo | Caso | Resultado esperado | Resultado obtenido | ¿Pasó? |
|---:|---|---|---|---|---|
| 1 | Normal | Partida de alto rendimiento, pregunta de análisis y captura de victoria | `alto_rendimiento`, `analizar_rendimiento`, `victoria_booyah` | Mismos resultados; la app mostró diagnóstico y clasificación visual | Sí |
| 2 | Normal | Partida de riesgo temprano, pregunta táctica y captura de derrota | `riesgo_eliminacion_temprana`, `recomendacion_tactica`, `eliminacion_derrota` | Mismos resultados; la app mostró recomendación y clase de derrota | Sí |
| 3 | Normal | Partida media, consulta sobre mochila y captura de inventario | `requiere_ajuste_tactico`, `consulta_pantalla_hud`, `inventario_loot` | Mismos resultados; la captura se clasificó como inventario | Sí |
| 4 | Límite | Consulta de una palabra y métricas mínimas válidas | `riesgo_eliminacion_temprana`, `analizar_rendimiento`; sin imagen | Mismos resultados; sin excepción | Sí |
| 5 | Límite | Consulta de una palabra y métricas altas válidas | `alto_rendimiento`, `recomendacion_tactica`, `victoria_booyah` | Mismos resultados; sin excepción | Sí |
| 6 | Error | Pregunta vacía | Partida válida; aviso de entrada vacía; sin imagen | S1 clasificó la partida; S2 mostró aviso; la app siguió ejecutándose | Sí |
| 7 | Error | Métricas fuera de rango e imagen inválida | Aviso de validación y error controlado de imagen | El validador rechazó las métricas y la app mostró error controlado para la imagen dañada | Sí |
| 8 | Sorpresa | Mucho daño, eliminación antes del Top 5 y consulta táctica combinada | `requiere_ajuste_tactico`, `recomendacion_tactica`, `inventario_loot` | Mismos resultados; sin excepción | Sí |
| 9 | Normal | Métricas nuevas, pregunta de análisis y captura de victoria | `alto_rendimiento`, `analizar_rendimiento`, `victoria_booyah` | Mismos resultados; sin excepción | Sí |
| 10 | Sorpresa | Zona concurrida, métricas nuevas y captura de inventario | `requiere_ajuste_tactico`, `recomendacion_tactica`, `inventario_loot` | Mismos resultados; sin excepción | Sí |

## Guion de demostración

El recorrido cronometrado de cinco minutos usa entradas S1 y S2 que no aparecen en sus conjuntos y una imagen S3 del holdout. El guion y el registro para anotar los dos ensayos reales están en [docs/guion-demo.md](docs/guion-demo.md); las casillas de ensayo siguen pendientes.

## Limitaciones

- S1 y S2 usan conjuntos pequeños y simulados; el resultado puede no representar partidas o formas de hablar de todos los jugadores.
- S3 se validó con mockups HUD sintéticos del mismo generador y no con capturas reales de juego; la cifra 30/30 no demuestra generalización a imágenes comerciales.
- El registro de las últimas 10 partidas vive solo en la sesión del navegador y no se conserva después de recargar o cerrar la app.
- S3 compara colores mediante histogramas y similitud coseno; cambios de iluminación, resolución o composición pueden causar confusiones. No es una CNN ni extrae texto del HUD.
- La transcripción de voz depende de internet, audio claro y los formatos admitidos por el navegador; si falla, se puede escribir la pregunta.

## Equipo

- **Kimberli**
- **Yoali** — datos, etiquetado, modelos S1/S2/S3, interfaz, pruebas y documentación.
- **Yareli**
- **Daniela**

CECyTEM Plantel 33 Capula, Grupo 338. La guía pide que cada integrante pueda explicar cualquier parte del proyecto y participar en la exposición.

## Pendientes de entrega que dependen de cuentas o evidencia del equipo

- La guía pide un repositorio privado con acceso del docente, commits de todos en al menos tres días, dos ensayos de demo de máximo cinco minutos y registro de entrega en Moodle. El repositorio conectado estaba vacío y público cuando se revisó; este trabajo no puede reconstruir un historial anterior ni registrar el trabajo en Moodle por el equipo. Verifiquen privacidad/acceso y completen los ensayos y la entrega. La captura disponible de S2 está en `docs/evidencia/app-local-s2.jpg`.

## Revisión frente a la guía

La matriz de cumplimiento, resultados locales y pendientes de entrega están en [docs/VERIFICACION.md](docs/VERIFICACION.md).

## Entregables para revisión

- [Informe del Proyecto Integrador en PDF](output/pdf/Informe_GameSense_Grupo_338.pdf)
- [Paquete completo listo para copiar a una memoria USB](output/pdf/Entrega_GameSense_Grupo_338_USB.zip)


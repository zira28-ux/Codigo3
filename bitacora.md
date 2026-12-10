# Bitácora de Desarrollo — GameSense (Grupo 338)

- **Fecha:** 03 de diciembre de 2026
  - **Avanzamos:** Definición del problema, frase del proyecto, alcance MVP y creación del repositorio privado en rama `main`.
  - **Roles hoy:** Programa: Yoali | Registra: Yoali | Prueba: Yoali
  - **Se atascó:** Ningún bloqueo; estructura base verificada.
  - **Commit(s) del día:** `Define ficha de problema GameSense y estructura inicial del repositorio`
  - **Siguiente paso:** Construir `partidas.csv`, `consultas.csv` y capturas de referencia.

- **Fecha:** 04 de diciembre de 2026
  - **Avanzamos:** Creación y limpieza de 100 registros en `partidas.csv`, 94 consultas en `consultas.csv` y 12 imágenes de referencia en `datos/capturas_ejemplo/`.
  - **Roles hoy:** Programa: Yoali | Registra: Yoali | Prueba: Yoali
  - **Se atascó:** Desbalance inicial en etiquetas de consultas; se equilibraron a 30+ por clase.
  - **Commit(s) del día:** `Agrega datasets limpios de partidas, consultas y capturas de referencia`
  - **Siguiente paso:** Conectar los modelos S1, S2 y S3 en `app.py`.

- **Fecha:** 05 - 06 de diciembre de 2026
  - **Avanzamos:** Implementación completa de `app.py` en Streamlit integrando Random Forest (S1), TF-IDF + Naive Bayes (S2) e histogramas RGB (S3).
  - **Roles hoy:** Programa: Yoali | Registra: Yoali | Prueba: Yoali
  - **Se atascó:** Manejo de entradas vacías y archivos no válidos; resuelto con `st.warning` y `st.error`.
  - **Commit(s) del día:** `Integra modelos S1, S2 y S3 en app.py con manejo de errores`
  - **Siguiente paso:** Ejecutar matriz de pruebas y documentar resultados.

- **Fecha:** 07 de diciembre de 2026
  - **Avanzamos:** Ejecución de los 8 casos de `datos/pruebas.csv`, actualización de `README.md`, `INSTRUCCIONES.md` y verificación en entorno limpio.
  - **Roles hoy:** Programa: Yoali | Registra: Yoali | Prueba: Yoali
  - **Se atascó:** Ningún error crítico; listo para congelamiento y ensayo de demo.
  - **Commit(s) del día:** `Completa matriz de pruebas y documentacion final en README`
  - **Siguiente paso:** Ensayar presentación de 5 minutos con cronómetro.

> **Nota de verificación (10 de diciembre de 2026):** Las entradas anteriores son el contenido de esta bitácora; no se encontraron commits locales ni historial remoto que permitan comprobar sus fechas. El repositorio de GitHub indicado estaba vacío y público al revisarlo. Por ello, los commits que se creen ahora documentarán únicamente el trabajo realizado desde esta verificación y no se usarán para afirmar actividad histórica.

- **Fecha:** 10 de diciembre de 2026
  - **Avanzamos:** Se verificó GameSense frente a la guía, se completó la matriz a 10 casos, se añadieron pruebas AppTest, se documentaron datos, límites y pasos de ejecución, y se probó la app localmente.
  - **Pruebas:** 2 pruebas automatizadas aprobadas; incluyen 10 casos funcionales y registro de las 10 partidas recientes. La interfaz se abrió y se revisó en el navegador.
  - **Pendiente externo:** Subir evidencia visual/video al repo, confirmar publicación Streamlit, ensayar la demo dos veces y completar la entrega Moodle. El acceso de Edge a archivos locales está desactivado, por lo que no se verificó la carga de captura desde el navegador; la cobertura S3 sí pasó con AppTest.
  - **Siguiente paso:** Crear el historial real a partir de hoy y revisar con el docente el acceso privado, los requisitos de colaboración y la entrega final.
  - **Publicación:** Se redeplegó `main` (`app.py`) en Streamlit Community Cloud con la URL `https://gamesense-338-yoali.streamlit.app`; se comprobó el flujo S1 de registro/análisis y el flujo S2 de consulta/resumen.

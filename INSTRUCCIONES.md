# Guía de ejecución — codigo 3 / GameSense

## Requisitos

- Python 3.10 o posterior.
- Navegador web actual.
- Conexión a internet únicamente para transcribir audio con el servicio de Google.

## Ejecutar en local

Abre una terminal en la carpeta raíz, donde están `app.py` y `requirements.txt`, y ejecuta:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Después abre `http://localhost:8501`.

## Recorrido de demostración

1. **S1 — Análisis de partidas:** agrega varias partidas con “Registrar partida”. El historial de esta sesión conserva las 10 más recientes. También puedes analizar métricas individuales y compararlas con el conjunto de referencia.
2. **S2 — Coach de texto o voz:** escribe una pregunta o usa el control de audio. Si no se transcribe, escribe la pregunta. Para ver un resumen personalizado, registra primero partidas en S1.
3. **S3 — Capturas:** sube una imagen `.png`, `.jpg` o `.jpeg`. La app la compara con `datos/capturas_ejemplo/` y muestra la clase más parecida.

## Archivos de datos

Consulta [`datos/README_datos.md`](datos/README_datos.md) para conocer columnas, clases, cantidades y origen. La matriz de pruebas es [`datos/pruebas.csv`](datos/pruebas.csv).

No agregues contraseñas, tokens, secretos, entornos virtuales, la plantilla de mantenimiento ni la guía PDF al repositorio. Las imágenes de referencia de GameSense sí forman parte de `datos/` y deben incluirse.

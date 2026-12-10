# Guion de demostración GameSense (5 minutos)

Este guion prepara la presentación; no sustituye los dos ensayos que pide la guía. Abran la app local antes de iniciar el cronómetro y tengan a la mano una imagen de S3.

## Recorrido cronometrado

| Tiempo | Qué mostrar | Guion breve |
|---|---|---|
| 0:00–0:40 | Problema y usuario | “GameSense ayuda a jugadores Battle Royale a encontrar patrones en sus partidas y decidir qué mejorar. Hoy cada partida se ve por separado.” |
| 0:40–1:20 | Datos y tres áreas | “S1 usa 100 partidas simuladas; S2, 94 preguntas redactadas y etiquetadas por el equipo. S3 compara colores de imágenes con histogramas. Sus imágenes son mockups HUD sintéticos, no capturas reales.” |
| 1:20–2:25 | S1: registrar y analizar | En la app, registren y analicen una partida con 8 eliminaciones, posición 1, 18 minutos, 2100 de daño y 45 % de precisión. Muestren la etiqueta y la comparativa. |
| 2:25–3:20 | S2: consultar | Pregunten: `puedes resumir mi rendimiento en las partidas`. Muestren la intención identificada y el resumen de la partida registrada. |
| 3:20–4:20 | S3: cargar imagen | Carguen `datos/capturas_validacion/victoria_booyah/victoria_booyah_validacion_01.png`, que se mantuvo fuera de las referencias. Muestren la categoría y la similitud. |
| 4:20–5:00 | Resultado y limitación | “S1 obtuvo 96.0 % y S2 87.5 % en sus pruebas guardadas. S3 clasificó 30/30 mockups apartados del conjunto de referencia; eso no mide capturas reales. El siguiente paso es validar con pantallas reales y autorizadas.” |

## Preparación rápida

- Abrir `streamlit run app.py`, comprobar que S1, S2 y S3 aparecen y dejar la pestaña lista.
- Usar una sola partida y repetir sus valores al analizarla en S1.
- Los valores de S1 no aparecen juntos en `datos/partidas.csv`; la frase de S2 no está en `datos/consultas.csv`.
- Escribir la consulta de S2; el reconocimiento de voz requiere internet y puede consumir tiempo.
- Usar una imagen apartada de `datos/capturas_validacion/`, no una referencia de entrenamiento.
- Confirmar que el selector S3 puede leer el PNG local antes de presentar.
- Detenerse a los 5 minutos; si una parte falla, explicar la limitación y mostrar la evidencia guardada.

## Registro de ensayos del equipo

Completen estos renglones después de cada ensayo real. No cuenten una lectura del guion como ensayo.

| Ensayo | Fecha | Duración | Quién presentó | Qué se corrigió |
|---|---|---:|---|---|
| 1 | Pendiente | Pendiente | Pendiente | Pendiente |
| 2 | Pendiente | Pendiente | Pendiente | Pendiente |

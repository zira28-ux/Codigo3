# Diccionario de Datos — GameSense (Grupo 338)

Este directorio contiene los conjuntos de datos utilizados por los tres submódulos de **GameSense**:

## 1. `partidas.csv` (Submódulo S1: Machine Learning)
- **Origen:** Registros históricos simulados con base en métricas reales de partidas Battle Royale (Free Fire / PUBG Mobile), elaborados y etiquetados por Yoali (Grupo 338).
- **Registros:** 100 partidas (35 `alto_rendimiento`, 35 `requiere_ajuste_tactico`, 30 `riesgo_eliminacion_temprana`).
- **Columnas:**
  - `id_partida`: Identificador único (`P001` a `P100`).
  - `mapa`: Escenario jugado (`Bermuda`, `Purgatorio`, `Kalahari`, `Erangel`).
  - `eliminaciones`: Número de bajas conseguidas en la partida (entero).
  - `posicion_final`: Lugar ocupado al finalizar la ronda (1 = victoria).
  - `tiempo_supervivencia_min`: Minutos sobrevividos en la partida.
  - `dano_total`: Puntos de daño infligidos a oponentes.
  - `precision_disparo`: Proporción de disparos acertados (0.00 a 1.00).
  - `nivel_desempeno`: Etiqueta objetivo para clasificación supervisada.

## 2. `consultas.csv` (Submódulo S2: Procesamiento de Lenguaje Natural)
- **Origen:** 94 preguntas cotidianas redactadas y etiquetadas por el equipo para entrenar el clasificador de intenciones.
- **Columnas:**
  - `consulta`: Pregunta en español escrita en minúsculas y sin signos especiales.
  - `intencion`: Categoría de intención (`analizar_rendimiento`, `recomendacion_tactica`, `consulta_pantalla_hud`).

## 3. `catalogo_pantallas.csv` y `capturas_ejemplo/` (Submódulo S3: Visión Artificial)
- **Origen:** Catálogo descriptivo y 12 capturas de referencia (4 por clase) generadas con paletas representativas de HUD de juego (`victoria_booyah`, `eliminacion_derrota`, `inventario_loot`).
- **Columnas del catálogo:** `pantalla` (clase), `descripcion` (qué representa), `patron_detectado` (interpretación) y `accion_recomendada` (siguiente paso sugerido).
- **Ejemplo:** `victoria_booyah` representa la pantalla de primer lugar; recomienda conservar la ruta de caída como referencia.

## 4. `pruebas.csv` (validación de la aplicación)
- Contiene 10 casos: normales, límite, error y sorpresa.
- Cada fila junta métricas S1, una consulta S2 y una clase de imagen S3; `ninguna` indica que la prueba no requiere subir una imagen.
- Las columnas `nivel_esperado_s1`, `intencion_esperada_s2` y `pantalla_esperada_s3` guardan las salidas esperadas. Los resultados obtenidos y el estado se registran en el README después de ejecutar cada caso.

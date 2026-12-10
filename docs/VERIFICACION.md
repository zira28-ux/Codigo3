# Verificación de la actividad — GameSense

Revisión local realizada el 10 de diciembre de 2026 con la guía detallada del Proyecto Integrador y las instrucciones de la actividad del aula.

## Requisitos contrastados

| Requisito | Evidencia local | Estado |
|---|---|---|
| Elegir uno de los cuatro proyectos y definir problema, usuario y MVP | GameSense, una de las opciones indicadas en la actividad; problema, usuario objetivo y alcance descritos en `README.md`. La plantilla de mantenimiento se identifica solo como ejemplo técnico, no como proyecto elegido. | Cumple |
| Documentar datos y procedencia | `datos/README_datos.md` y diccionario en `README.md`; fuentes simuladas identificadas | Cumple con limitación documentada |
| Probar los submódulos S1, S2 y S3 | `datos/pruebas.csv`, `tests/test_app_matrix.py`; 10/10 casos y 30/30 imágenes S3 apartadas aprobados | Cumple localmente; S3 usa mockups sintéticos |
| Reunir ejemplos y reservar validación | 30 referencias por clase en `datos/capturas_ejemplo/` y 10 imágenes independientes por clase en `datos/capturas_validacion/` | Cumple el mínimo numérico; falta reemplazar mockups por capturas reales |
| Ejecutar desde un clon limpio | Se clonó `codex/verificacion-guia` (commit `4b1ccec`), se creó un entorno virtual nuevo, se instaló `requirements.txt` desde PyPI y se ejecutó la app en `http://127.0.0.1:8771` | Cumple localmente |
| Manejar entradas inválidas y errores | casos de consulta vacía, rangos inválidos e imagen dañada en la matriz | Cumple localmente |
| Explicar limitaciones y plan alternativo | Sección Limitaciones de `README.md`; captura real de la interfaz local en [`docs/evidencia/app-local-s2.jpg`](evidencia/app-local-s2.jpg) | Cumple evidencia visual; falta video si el equipo decide usarlo |
| Mantener repositorio privado con acceso del docente | El repositorio `zira28-ux/Codigo3` se observó público al revisar | Pendiente en configuración de GitHub |
| Mostrar historial de contribuciones durante al menos tres días | El remoto estaba vacío y el checkout no tenía historial Git | Pendiente; no se puede reconstruir retrospectivamente |
| Publicar y verificar el enlace de Streamlit Cloud | Se redeplegó `main` (`app.py`) en `https://gamesense-338-yoali.streamlit.app`; el 10 de diciembre de 2026 la interfaz pública abrió y S1/S2 dieron resultados funcionales | Cumple para app publicada; falta comprobar carga S3 desde navegador |
| Ensayar dos veces la demostración de máximo cinco minutos | Guion cronometrado y registro vacío en `docs/guion-demo.md`; no hay evidencia de ensayos reales | Pendiente del equipo |
| Entregar el enlace en Moodle | No se registró la entrega | Pendiente del equipo |
| No publicar secretos | Revisión del contenido rastreado sin claves conocidas; secretos locales están excluidos por `.gitignore` | Cumple con la revisión local |

## Pruebas locales

- Desde el entorno virtual de validación: `python -m unittest discover -s tests -v`; 4 pruebas aprobadas, 10/10 casos de flujo y 30/30 imágenes S3 de validación apartada.
- El flujo de demo de cinco minutos también pasa con una partida S1, una pregunta S2 y una captura S3 que no aparecen en los conjuntos de referencia/entrenamiento.
- Se separaron 30 imágenes de referencia y 10 de validación por clase (75/25); el test confirma que las referencias no incluyen el conjunto apartado.
- Dentro de la matriz: 10 casos funcionales (S1/S2/S3), incluyendo valores límite y archivo de imagen dañado.
- Se comprobó que la sesión conserva como máximo las 10 partidas más recientes y que S2 usa esos datos en su resumen.
- La interfaz del clon se abrió en Edge; S1 registró una partida, clasificó `requiere_ajuste_tactico` y mostró la comparativa; S2 identificó `analizar_rendimiento` y mostró el resumen personalizado.
- La captura [`docs/evidencia/app-local-s2.jpg`](evidencia/app-local-s2.jpg) conserva una ejecución local visible de S2 con la intención `analizar_rendimiento`, diagnóstico y estadísticas personalizadas.
- La carga de archivo S3 desde el diálogo visible del navegador sigue pendiente: la extensión de ChatGPT en Edge requiere el permiso “Allow access to file URLs”. La carga funcional y el archivo dañado están cubiertos por AppTest; no se cambió el permiso del navegador.
- El servidor local iniciado desde el clon y su entorno nuevo usa `http://127.0.0.1:8771` y se deja activo para revisión.
- La prueba web al enlace previamente anotado de Streamlit Cloud devolvió HTTP 404.
- Después se redeplegó la rama `main`, seleccionando el repositorio `zira28-ux/Codigo3`, y se verificó en la URL pública el registro/análisis S1 y la consulta con resumen S2.

## Cierre requerido antes de afirmar cumplimiento total

El código y la ejecución local y pública están verificados para S1 y S2; S3 pasa la matriz local y valida 30 imágenes apartadas, y ya existe evidencia visual versionada. Los datos S3 siguen siendo mockups sintéticos, por lo que no demuestran desempeño con capturas reales. Para declarar cumplidos todos los puntos de entrega todavía se requiere que el equipo configure acceso privado y del docente, genere historial real de contribuciones, pruebe la carga visual S3 en navegador, ensaye la demo y entregue el enlace en Moodle. La bitácora previa no prueba por sí sola que esos commits históricos existan.

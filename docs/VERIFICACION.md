# Verificación de la actividad — GameSense

Revisión local realizada el 10 de diciembre de 2026 con la guía detallada del Proyecto Integrador y las instrucciones de la actividad del aula.

## Requisitos contrastados

| Requisito | Evidencia local | Estado |
|---|---|---|
| Elegir uno de los cuatro proyectos y definir problema, usuario y MVP | GameSense, problema, usuario objetivo y alcance descritos en `README.md` | Cumple |
| Documentar datos y procedencia | `datos/README_datos.md` y diccionario en `README.md`; fuentes simuladas identificadas | Cumple con limitación documentada |
| Probar los submódulos S1, S2 y S3 | `datos/pruebas.csv`, `tests/test_app_matrix.py`; 10/10 casos aprobados en AppTest | Cumple localmente |
| Ejecutar desde un clon limpio | Se clonó `codex/verificacion-guia` (commit `4b1ccec`), se creó un entorno virtual nuevo, se instaló `requirements.txt` desde PyPI y se ejecutó la app en `http://127.0.0.1:8771` | Cumple localmente |
| Manejar entradas inválidas y errores | casos de consulta vacía, rangos inválidos e imagen dañada en la matriz | Cumple localmente |
| Explicar limitaciones y plan alternativo | Sección Limitaciones de `README.md`; captura real de la interfaz local en [`docs/evidencia/app-local-s2.jpg`](evidencia/app-local-s2.jpg) | Cumple evidencia visual; falta video si el equipo decide usarlo |
| Mantener repositorio privado con acceso del docente | El repositorio `zira28-ux/Codigo3` se observó público al revisar | Pendiente en configuración de GitHub |
| Mostrar historial de contribuciones durante al menos tres días | El remoto estaba vacío y el checkout no tenía historial Git | Pendiente; no se puede reconstruir retrospectivamente |
| Publicar y verificar el enlace de Streamlit Cloud | Se redeplegó `main` (`app.py`) en `https://gamesense-338-yoali.streamlit.app`; el 10 de diciembre de 2026 la interfaz pública abrió y S1/S2 dieron resultados funcionales | Cumple para app publicada; falta comprobar carga S3 desde navegador |
| Ensayar dos veces la demostración de máximo cinco minutos | No existe evidencia de los ensayos en este entorno | Pendiente del equipo |
| Entregar el enlace en Moodle | No se registró la entrega | Pendiente del equipo |
| No publicar secretos | Revisión del contenido rastreado sin claves conocidas; secretos locales están excluidos por `.gitignore` | Cumple con la revisión local |

## Pruebas locales

- Desde un clon y entorno virtual nuevos: `pip install -r requirements.txt` y `python -m unittest discover -s tests -v`; 2 pruebas aprobadas.
- Dentro de la matriz: 10 casos funcionales (S1/S2/S3), incluyendo valores límite y archivo de imagen dañado.
- Se comprobó que la sesión conserva como máximo las 10 partidas más recientes y que S2 usa esos datos en su resumen.
- La interfaz del clon se abrió en Edge; S1 registró una partida, clasificó `requiere_ajuste_tactico` y mostró la comparativa; S2 identificó `analizar_rendimiento` y mostró el resumen personalizado.
- La captura [`docs/evidencia/app-local-s2.jpg`](evidencia/app-local-s2.jpg) conserva una ejecución local visible de S2 con la intención `analizar_rendimiento`, diagnóstico y estadísticas personalizadas.
- La carga de archivo S3 desde el diálogo visible del navegador no se verificó: Edge bloqueó el acceso a archivos locales para la extensión. La carga se cubrió con AppTest, incluidos los errores de imagen.
- El servidor local iniciado desde el clon y su entorno nuevo usa `http://127.0.0.1:8771` y se deja activo para revisión.
- La prueba web al enlace previamente anotado de Streamlit Cloud devolvió HTTP 404.
- Después se redeplegó la rama `main`, seleccionando el repositorio `zira28-ux/Codigo3`, y se verificó en la URL pública el registro/análisis S1 y la consulta con resumen S2.

## Cierre requerido antes de afirmar cumplimiento total

El código y la ejecución local y pública están verificados para S1 y S2, y ya existe evidencia visual versionada. Para declarar cumplidos todos los puntos de entrega todavía se requiere que el equipo configure acceso privado y del docente, genere historial real de contribuciones, complete una prueba de carga visual S3 en navegador, ensaye la demo y entregue el enlace en Moodle. La bitácora previa no prueba por sí sola que esos commits históricos existan.

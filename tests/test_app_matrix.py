"""Pruebas de integración para la matriz del proyecto GameSense."""

import ast
import csv
import copy
import os
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]
APP_PATH = ROOT / "app.py"
CASES_PATH = ROOT / "datos" / "pruebas.csv"


def widget_by_label(widgets, label):
    return next(widget for widget in widgets if widget.label == label)


def load_validation_function():
    """Load the app's pure range validator without executing its UI."""
    tree = ast.parse(APP_PATH.read_text(encoding="utf-8"))
    function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "validar_entrada_partida"
    )
    module = ast.Module(body=[function], type_ignores=[])
    namespace = {}
    exec(compile(module, str(APP_PATH), "exec"), namespace)
    return namespace["validar_entrada_partida"]


def load_vision_functions():
    """Load S3 image functions without executing the complete Streamlit UI."""
    names = {"extraer_histograma_rgb", "clasificar_imagen", "cargar_referencias_vision"}
    tree = ast.parse(APP_PATH.read_text(encoding="utf-8"))
    functions = [
        copy.deepcopy(node) for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name in names
    ]
    if {node.name for node in functions} != names:
        raise AssertionError("No se encontraron todas las funciones principales de S3")
    for function in functions:
        function.decorator_list = []
    module = ast.Module(body=functions, type_ignores=[])
    namespace = {"np": np, "os": os, "Image": Image}
    exec(compile(module, str(APP_PATH), "exec"), namespace)
    return namespace


class AppMatrixTests(unittest.TestCase):
    def run_app(self):
        # The first app run imports the ML/NLP stack and can be slower on a clean clone.
        app = AppTest.from_file(str(APP_PATH), default_timeout=120).run()
        self.assertFalse(app.exception, [item.value for item in app.exception])
        return app

    def test_vision_references_meet_floor_and_holdout_classifies(self):
        vision = load_vision_functions()
        references = vision["cargar_referencias_vision"]()
        expected_classes = {
            "victoria_booyah",
            "eliminacion_derrota",
            "inventario_loot",
        }
        self.assertEqual(set(references), expected_classes)

        tested = 0
        for category in sorted(expected_classes):
            images = sorted((ROOT / "datos" / "capturas_ejemplo" / category).glob("*.png"))
            holdout = sorted((ROOT / "datos" / "capturas_validacion" / category).glob("*.png"))
            with self.subTest(category=category):
                self.assertGreaterEqual(len(images), 30)
                self.assertEqual(len(holdout), 10)
                for image_path in holdout:
                    with Image.open(image_path) as image:
                        prediction, similarity = vision["clasificar_imagen"](image, references)
                    self.assertEqual(category, prediction, image_path.name)
                    self.assertGreaterEqual(similarity, 0.0, image_path.name)
                    tested += 1
        print(f"VISION_HOLDOUT|{tested}/30|PASS")

    def test_five_minute_demo_uses_three_unseen_inputs(self):
        values = {
            "eliminaciones": 8,
            "posicion_final": 1,
            "tiempo_supervivencia_min": 18,
            "dano_total": 2100,
            "precision_disparo": 0.45,
        }
        metrics = list(values)
        partidas = pd.read_csv(ROOT / "datos" / "partidas.csv")
        self.assertFalse(
            ((partidas[metrics] == list(values.values())).all(axis=1)).any(),
            "La partida de demo debe estar fuera del conjunto S1",
        )

        query = "puedes resumir mi rendimiento en las partidas"
        consultas = pd.read_csv(ROOT / "datos" / "consultas.csv")
        self.assertNotIn(query, set(consultas["consulta"].str.strip().str.lower()))
        image_path = (
            ROOT / "datos" / "capturas_validacion" / "victoria_booyah"
            / "victoria_booyah_validacion_01.png"
        )
        self.assertTrue(image_path.exists())

        app = self.run_app()
        registration = {
            "Registro: eliminaciones": 8,
            "Registro: posición final": 1,
            "Registro: supervivencia (minutos)": 18,
            "Registro: daño total": 2100,
        }
        for label, value in registration.items():
            widget_by_label(app.number_input, label).set_value(value)
        widget_by_label(app.slider, "Registro: precisión de disparo (%)").set_value(45)
        widget_by_label(app.form_submit_button, "Registrar partida").click().run()

        analysis = {
            "Eliminaciones (Kills)": 8,
            "Posición final (1 = Victoria)": 1,
            "Tiempo de supervivencia (minutos)": 18,
            "Daño total infligido": 2100,
        }
        for label, value in analysis.items():
            widget_by_label(app.number_input, label).set_value(value)
        widget_by_label(app.slider, "Precisión de disparo (%)").set_value(45)
        widget_by_label(app.button, "Analizar partida con Machine Learning").click().run()
        self.assertTrue(any("alto_rendimiento" in item.value for item in app.success))

        widget_by_label(
            app.text_area, "Escribe tu pregunta sobre tu rendimiento o estrategia:"
        ).set_value(query)
        widget_by_label(app.button, "Interpretar consulta con NLP").click().run()
        self.assertTrue(
            any("analizar_rendimiento" in item.value for item in app.success)
        )
        self.assertTrue(
            any("Tus últimas 1 partidas registradas" in item.value for item in app.markdown)
        )

        app.file_uploader[0].upload(image_path.name, image_path.read_bytes()).run()
        self.assertTrue(
            any("victoria_booyah" in item.value for item in app.success),
            [item.value for item in app.success],
        )
        self.assertFalse(app.exception, [item.value for item in app.exception])

    def test_all_ten_documented_cases(self):
        validator = load_validation_function()
        with CASES_PATH.open(encoding="utf-8-sig", newline="") as source:
            cases = list(csv.DictReader(source))
        self.assertEqual(len(cases), 10)

        for case in cases:
            with self.subTest(case=case["tipo_caso"]):
                app = self.run_app()
                invalid_metrics = case["nivel_esperado_s1"] == "aviso_datos_fuera_rango"

                if invalid_metrics:
                    values = [
                        int(case["eliminaciones"]),
                        int(case["posicion_final"]),
                        int(case["tiempo_supervivencia_min"]),
                        int(case["dano_total"]),
                        float(case["precision_disparo"]),
                    ]
                    self.assertFalse(validator(*values))
                else:
                    fields = {
                        "Eliminaciones (Kills)": int(case["eliminaciones"]),
                        "Posición final (1 = Victoria)": int(case["posicion_final"]),
                        "Tiempo de supervivencia (minutos)": int(case["tiempo_supervivencia_min"]),
                        "Daño total infligido": int(case["dano_total"]),
                    }
                    for label, value in fields.items():
                        widget_by_label(app.number_input, label).set_value(value)
                    widget_by_label(app.slider, "Precisión de disparo (%)").set_value(
                        round(float(case["precision_disparo"]) * 100)
                    )
                    widget_by_label(
                        app.button, "Analizar partida con Machine Learning"
                    ).click().run()
                    expected = case["nivel_esperado_s1"]
                    self.assertTrue(
                        any(expected in alert.value for alert in app.success),
                        [alert.value for alert in app.success],
                    )

                query = case["consulta_texto"]
                widget_by_label(app.text_area, "Escribe tu pregunta sobre tu rendimiento o estrategia:").set_value(query)
                widget_by_label(app.button, "Interpretar consulta con NLP").click().run()
                expected_intent = case["intencion_esperada_s2"]
                if expected_intent.startswith("aviso_"):
                    self.assertTrue(app.warning, [item.value for item in app.warning])
                else:
                    self.assertTrue(
                        any(expected_intent in alert.value for alert in app.success),
                        [alert.value for alert in app.success],
                    )

                expected_screen = case["pantalla_esperada_s3"]
                if expected_screen != "ninguna":
                    if expected_screen.startswith("aviso_"):
                        upload = b"this is not a valid image"
                        filename = "captura_danada.png"
                    else:
                        filename = next(
                            (ROOT / "datos" / "capturas_ejemplo" / expected_screen).glob("*.png")
                        ).name
                        upload = next(
                            (ROOT / "datos" / "capturas_ejemplo" / expected_screen).glob("*.png")
                        ).read_bytes()
                    app.file_uploader[0].upload(filename, upload).run()
                    if expected_screen.startswith("aviso_"):
                        self.assertTrue(app.error, [item.value for item in app.error])
                    else:
                        self.assertTrue(
                            any(expected_screen in alert.value for alert in app.success),
                            [alert.value for alert in app.success],
                        )

                self.assertFalse(app.exception, [item.value for item in app.exception])
                print(f"CASE_RESULT|{case['tipo_caso']}|PASS")

    def test_registration_keeps_only_the_latest_ten(self):
        app = self.run_app()
        for _ in range(11):
            widget_by_label(app.form_submit_button, "Registrar partida").click().run()
        self.assertEqual(len(app.dataframe[-1].value), 10)
        self.assertTrue(any("10 de 10" in item.value for item in app.caption))

        widget_by_label(
            app.text_area, "Escribe tu pregunta sobre tu rendimiento o estrategia:"
        ).set_value("muestra mis estadisticas principales como jugador")
        widget_by_label(app.button, "Interpretar consulta con NLP").click().run()
        self.assertTrue(
            any("Tus últimas 10 partidas registradas" in item.value for item in app.markdown)
        )
        self.assertFalse(app.exception, [item.value for item in app.exception])


if __name__ == "__main__":
    unittest.main()

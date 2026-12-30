"""Pruebas unitarias del módulo de cálculos estadísticos.

Verifican media, varianza poblacional (ddof=0), medidas teóricas de la
distribución exponencial, el error porcentual absoluto, la tabla
comparativa con Pandas y la generación de los archivos CSV de
resultados. También comprueban que las estadísticas experimentales de
una muestra generada por Transformada Inversa sean razonablemente
próximas a las teóricas.
"""

import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from modelo.distribuciones import (
    generar_uniformes,
    transformada_inversa_exponencial,
)
from modelo.estadisticas import (
    calcular_estadisticas_exponenciales,
    error_porcentual_absoluto,
    guardar_muestras_csv,
    guardar_tabla_csv,
    media_muestral,
    media_teorica_exponencial,
    tabla_comparativa,
    varianza_poblacional,
    varianza_teorica_exponencial,
)


class TestMedidasIndividuales(unittest.TestCase):
    """Pruebas de media, varianza poblacional y error porcentual."""

    def test_media_muestral(self):
        self.assertAlmostEqual(media_muestral([1.0, 2.0, 3.0, 4.0]), 2.5)

    def test_varianza_poblacional_ddof_cero(self):
        """La varianza poblacional divide entre N (ddof=0): 1.25 para [1..4]."""
        datos = [1.0, 2.0, 3.0, 4.0]
        self.assertAlmostEqual(varianza_poblacional(datos), 1.25)
        # Coincide con np.var(..., ddof=0) y difiere de la varianza muestral.
        self.assertAlmostEqual(varianza_poblacional(datos), float(np.var(datos)))
        self.assertNotAlmostEqual(varianza_poblacional(datos), float(np.var(datos, ddof=1)))

    def test_varianza_de_muestra_constante_es_cero(self):
        self.assertAlmostEqual(varianza_poblacional([3.0, 3.0, 3.0]), 0.0)

    def test_error_porcentual_absoluto(self):
        """Error porcentual = |experimental - teórico| / |teórico| * 100."""
        self.assertAlmostEqual(error_porcentual_absoluto(2.1, 2.0), 5.0)
        self.assertAlmostEqual(error_porcentual_absoluto(1.9, 2.0), 5.0)
        self.assertAlmostEqual(error_porcentual_absoluto(2.0, 2.0), 0.0)

    def test_error_porcentual_con_teorico_cero_es_rechazado(self):
        with self.assertRaises(ValueError):
            error_porcentual_absoluto(1.0, 0.0)


class TestMedidasTeoricasExponenciales(unittest.TestCase):
    """Pruebas de la media y varianza teóricas: 1/λ y 1/λ²."""

    def test_valores_teoricos_de_la_tabla(self):
        esperados = {0.5: (2.00, 4.00), 1.0: (1.00, 1.00), 2.0: (0.50, 0.25)}
        for lam, (media_t, var_t) in esperados.items():
            with self.subTest(lam=lam):
                self.assertAlmostEqual(media_teorica_exponencial(lam), media_t)
                self.assertAlmostEqual(varianza_teorica_exponencial(lam), var_t)

    def test_lambda_invalido_es_rechazado(self):
        for lam_invalido in (0.0, -2.0, float("inf"), float("-inf"), float("nan")):
            with self.subTest(lam=lam_invalido):
                with self.assertRaises(ValueError):
                    media_teorica_exponencial(lam_invalido)
                with self.assertRaises(ValueError):
                    varianza_teorica_exponencial(lam_invalido)


class TestEstadisticasExponenciales(unittest.TestCase):
    """Pruebas del resumen estadístico de una muestra exponencial."""

    def test_resumen_con_valores_conocidos(self):
        muestra = np.array([1.0, 2.0, 3.0, 4.0])
        resumen = calcular_estadisticas_exponenciales(muestra, lam=1.0)
        self.assertAlmostEqual(resumen["media_experimental"], 2.5)
        self.assertAlmostEqual(resumen["varianza_experimental"], 1.25)
        self.assertAlmostEqual(resumen["media_teorica"], 1.0)
        self.assertAlmostEqual(resumen["varianza_teorica"], 1.0)
        self.assertAlmostEqual(resumen["error_porcentual_media"], 150.0)
        self.assertAlmostEqual(resumen["error_porcentual_varianza"], 25.0)

    def test_estadisticas_experimentales_cercanas_a_las_teoricas(self):
        """Con N = 10000 los errores deben ser pequeños (variabilidad de muestreo)."""
        u = generar_uniformes(n=10000, semilla=42)
        for lam in (0.5, 1.0, 2.0):
            with self.subTest(lam=lam):
                x = transformada_inversa_exponencial(u, lam=lam)
                resumen = calcular_estadisticas_exponenciales(x, lam=lam)
                self.assertLess(resumen["error_porcentual_media"], 5.0)
                self.assertLess(resumen["error_porcentual_varianza"], 15.0)


class TestTablasYArchivos(unittest.TestCase):
    """Pruebas de la tabla comparativa y de los archivos CSV."""

    def _resumenes(self):
        u = generar_uniformes(n=200, semilla=42)
        return [
            calcular_estadisticas_exponenciales(
                transformada_inversa_exponencial(u, lam=lam), lam=lam
            )
            for lam in (0.5, 1.0, 2.0)
        ]

    def test_tabla_comparativa_columnas_y_fila_por_lambda(self):
        tabla = tabla_comparativa(self._resumenes())
        self.assertIsInstance(tabla, pd.DataFrame)
        self.assertEqual(
            list(tabla.columns),
            [
                "Lambda",
                "Media teórica",
                "Media experimental",
                "Varianza teórica",
                "Varianza experimental",
                "Error porcentual de la media",
                "Error porcentual de la varianza",
            ],
        )
        self.assertEqual(len(tabla), 3)
        self.assertEqual(list(tabla["Lambda"]), [0.5, 1.0, 2.0])

    def test_guardar_muestras_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "subcarpeta" / "muestras_generadas.csv"
            u = generar_uniformes(n=50, semilla=42)
            exponenciales = {
                lam: transformada_inversa_exponencial(u, lam=lam) for lam in (0.5, 1.0, 2.0)
            }
            guardar_muestras_csv(ruta, u, exponenciales)
            self.assertTrue(ruta.is_file())
            tabla = pd.read_csv(ruta)
            self.assertEqual(len(tabla), 50)
            self.assertEqual(
                list(tabla.columns),
                [
                    "uniforme",
                    "exp_lambda_0.5",
                    "exp_lambda_1.0",
                    "exp_lambda_2.0",
                ],
            )
            np.testing.assert_allclose(tabla["uniforme"].to_numpy(), u)

    def test_guardar_tabla_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "comparacion_estadistica.csv"
            tabla = tabla_comparativa(self._resumenes())
            guardar_tabla_csv(tabla, ruta)
            self.assertTrue(ruta.is_file())
            recuperada = pd.read_csv(ruta)
            self.assertEqual(list(recuperada.columns), list(tabla.columns))
            self.assertEqual(len(recuperada), 3)


if __name__ == "__main__":
    unittest.main()

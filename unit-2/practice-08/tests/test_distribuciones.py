"""Pruebas unitarias del módulo de generación de variables aleatorias.

Cubren la Actividad 1 (uniformes) y la Actividad 2 (Transformada Inversa
exponencial): tamaños de muestra, dominio de los valores, corrección
matemática de la transformación, validación de parámetros y
reproducibilidad con semilla.
"""

import math
import unittest

import numpy as np

from modelo.distribuciones import (
    generar_uniformes,
    transformada_inversa_exponencial,
    verificar_muestra_exponencial,
)


class TestGenerarUniformes(unittest.TestCase):
    """Pruebas de la generación de la muestra uniforme U(0,1)."""

    def test_genera_exactamente_10000_valores_por_defecto(self):
        """Con la configuración predeterminada se generan N = 10000 valores."""
        u = generar_uniformes()
        self.assertEqual(len(u), 10000)

    def test_valores_pertenecen_al_intervalo_abierto_0_1(self):
        """Todos los valores deben estar estrictamente dentro de (0, 1)."""
        u = generar_uniformes(n=10000, semilla=123)
        self.assertTrue(np.all(u > 0.0))
        self.assertTrue(np.all(u < 1.0))

    def test_semilla_permite_reproducir_resultados(self):
        """Dos ejecuciones con la misma semilla producen la misma muestra."""
        u1 = generar_uniformes(n=1000, semilla=2026)
        u2 = generar_uniformes(n=1000, semilla=2026)
        np.testing.assert_array_equal(u1, u2)

    def test_semillas_diferentes_producen_muestras_diferentes(self):
        """Semillas distintas producen muestras distintas."""
        u1 = generar_uniformes(n=1000, semilla=1)
        u2 = generar_uniformes(n=1000, semilla=2)
        self.assertFalse(np.array_equal(u1, u2))

    def test_n_invalido_es_rechazado(self):
        """N debe ser un entero estrictamente positivo."""
        for n_invalido in (0, -5, 2.5, "10"):
            with self.subTest(n=n_invalido):
                with self.assertRaises(ValueError):
                    generar_uniformes(n=n_invalido)

    def test_sin_semilla_tamano_personalizado(self):
        """Se admite un tamaño personalizado sin semilla fija."""
        u = generar_uniformes(n=37)
        self.assertEqual(len(u), 37)


class TestTransformadaInversaExponencial(unittest.TestCase):
    """Pruebas de X = -ln(1 - U) / λ con estabilidad numérica (log1p)."""

    def test_formula_matematica_correcta(self):
        """La transformación coincide con -ln(1 - U) / λ evaluada a mano."""
        u = np.array([0.1, 0.5, 0.9])
        lam = 0.5
        esperado = -np.log(1.0 - u) / lam
        obtenido = transformada_inversa_exponencial(u, lam=lam)
        np.testing.assert_allclose(obtenido, esperado, rtol=1e-12)

    def test_valor_puntual_verificable_a_mano(self):
        """Para U = 0.5 y λ = 0.5: X = -ln(0.5)/0.5 = 2·ln(2)."""
        x = transformada_inversa_exponencial(np.array([0.5]), lam=0.5)
        self.assertAlmostEqual(float(x[0]), 2.0 * math.log(2.0), places=12)

    def test_es_la_inversa_de_la_acumulada_exponencial(self):
        """F(X) = 1 - e^(-λX) debe devolver exactamente U (identidad inversa)."""
        u = generar_uniformes(n=500, semilla=7)
        lam = 1.0
        x = transformada_inversa_exponencial(u, lam=lam)
        recuperado = 1.0 - np.exp(-lam * x)
        np.testing.assert_allclose(recuperado, u, rtol=1e-10, atol=1e-12)

    def test_transforma_los_10000_valores(self):
        """La muestra exponencial conserva la cantidad de datos generados."""
        u = generar_uniformes(semilla=42)
        x = transformada_inversa_exponencial(u, lam=0.5)
        self.assertEqual(len(x), 10000)

    def test_valores_finitos_y_no_negativos(self):
        """Los valores exponenciales son finitos y >= 0."""
        u = generar_uniformes(semilla=42)
        x = transformada_inversa_exponencial(u, lam=0.5)
        self.assertTrue(np.all(np.isfinite(x)))
        self.assertTrue(np.all(x >= 0.0))
        self.assertTrue(verificar_muestra_exponencial(x))

    def test_verificar_muestra_detecta_valores_invalidos(self):
        """El verificador rechaza negativos, infinitos y NaN."""
        self.assertTrue(verificar_muestra_exponencial(np.array([0.0, 1.5, 3.0])))
        self.assertFalse(verificar_muestra_exponencial(np.array([-0.1, 1.0])))
        self.assertFalse(verificar_muestra_exponencial(np.array([np.inf, 1.0])))
        self.assertFalse(verificar_muestra_exponencial(np.array([np.nan, 1.0])))

    def test_lambda_cero_negativo_infinito_o_nan_es_rechazado(self):
        """λ debe ser finito y estrictamente mayor que cero."""
        u = np.array([0.5])
        for lam_invalido in (0.0, -1.0, -0.5, float("inf"), float("-inf"), float("nan")):
            with self.subTest(lam=lam_invalido):
                with self.assertRaises(ValueError):
                    transformada_inversa_exponencial(u, lam=lam_invalido)

    def test_u_fuera_del_intervalo_abierto_es_rechazado(self):
        """Los valores de U deben pertenecer al intervalo abierto (0, 1)."""
        for u_invalido in (0.0, 1.0, 1.5, -0.1):
            with self.subTest(u=u_invalido):
                with self.assertRaises(ValueError):
                    transformada_inversa_exponencial(np.array([u_invalido]), lam=0.5)

    def test_lambdas_de_la_experimentacion_producen_escalas_correctas(self):
        """Para cada λ de la experimentación, la media observable es ~ 1/λ."""
        u = generar_uniformes(n=10000, semilla=42)
        for lam in (0.5, 1.0, 2.0):
            with self.subTest(lam=lam):
                x = transformada_inversa_exponencial(u, lam=lam)
                self.assertAlmostEqual(float(np.mean(x)), 1.0 / lam, delta=0.15)


if __name__ == "__main__":
    unittest.main()

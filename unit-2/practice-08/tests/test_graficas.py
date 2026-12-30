"""Pruebas unitarias del módulo de gráficas.

Comprueban que las gráficas PNG se generan correctamente a partir de
las muestras reales, que las carpetas de destino se crean de forma
automática y que el contenido del archivo es una imagen PNG válida.
Se fija el backend `Agg` para que las pruebas funcionen también en
entornos sin entorno gráfico.
"""

import tempfile
import unittest
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.image as mpimg  # noqa: E402  (debe ir después de fijar el backend)

from modelo.distribuciones import (  # noqa: E402
    generar_uniformes,
    transformada_inversa_exponencial,
)
from vista.graficas import (  # noqa: E402
    graficar_comparacion_lambdas,
    graficar_histograma_exponencial,
    graficar_histograma_uniforme,
)


class TestGraficas(unittest.TestCase):
    """Pruebas de generación de archivos PNG."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.ruta_base = Path(self._tmp.name)
        self.u = generar_uniformes(n=500, semilla=42)

    def _verificar_png(self, ruta):
        """Comprueba existencia, firma PNG y decodificación de la imagen."""
        self.assertTrue(ruta.is_file())
        self.assertGreater(ruta.stat().st_size, 0)
        with open(ruta, "rb") as archivo:
            self.assertEqual(archivo.read(8), b"\x89PNG\r\n\x1a\n")
        imagen = mpimg.imread(ruta)
        self.assertEqual(imagen.ndim, 3)
        self.assertGreater(imagen.shape[0], 100)

    def test_histograma_uniforme_genera_png(self):
        ruta = self.ruta_base / "histograma_uniforme.png"
        resultado = graficar_histograma_uniforme(self.u, ruta)
        self.assertEqual(resultado, ruta)
        self._verificar_png(ruta)

    def test_histograma_exponencial_genera_png(self):
        ruta = self.ruta_base / "histograma_exponencial.png"
        x = transformada_inversa_exponencial(self.u, lam=0.5)
        resultado = graficar_histograma_exponencial(x, lam=0.5, ruta=ruta)
        self.assertEqual(resultado, ruta)
        self._verificar_png(ruta)

    def test_comparacion_lambdas_genera_png(self):
        ruta = self.ruta_base / "comparacion_lambda.png"
        muestras = {
            lam: transformada_inversa_exponencial(self.u, lam=lam) for lam in (0.5, 1.0, 2.0)
        }
        resultado = graficar_comparacion_lambdas(muestras, ruta)
        self.assertEqual(resultado, ruta)
        self._verificar_png(ruta)

    def test_creacion_automatica_de_carpetas(self):
        """La carpeta `resultados` se crea automáticamente si no existe."""
        ruta = self.ruta_base / "resultados" / "sub" / "histograma_uniforme.png"
        graficar_histograma_uniforme(self.u, ruta)
        self.assertTrue(ruta.is_file())

    def test_lambda_invalido_es_rechazado_en_el_histograma(self):
        ruta = self.ruta_base / "invalido.png"
        x = transformada_inversa_exponencial(self.u, lam=1.0)
        with self.assertRaises(ValueError):
            graficar_histograma_exponencial(x, lam=0.0, ruta=ruta)


if __name__ == "__main__":
    unittest.main()

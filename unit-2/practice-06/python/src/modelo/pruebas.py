"""Pruebas de uniformidad programadas paso a paso, como en los algoritmos de la guía.

SciPy solo se usa para convertir cada estadístico en su valor p.
"""

from dataclasses import dataclass
from math import sqrt

from scipy import stats

ALFA = 0.05
INTERVALOS = 10


@dataclass(frozen=True)
class ResultadoChi:
    observadas: list[int]
    esperada: float
    estadistico: float
    grados_libertad: int
    valor_p: float


@dataclass(frozen=True)
class ResultadoKS:
    d_mas: float
    d_menos: float
    estadistico: float
    valor_p: float


def chi_cuadrado(numeros: list[float], k: int = INTERVALOS) -> ResultadoChi:
    """Compara las frecuencias observadas en k intervalos con la frecuencia n/k."""
    observadas = [0] * k
    for u in numeros:
        observadas[min(int(u * k), k - 1)] += 1

    esperada = len(numeros) / k
    chi2 = 0.0
    for o in observadas:
        chi2 += (o - esperada) ** 2 / esperada

    gl = k - 1
    return ResultadoChi(observadas, esperada, chi2, gl, float(stats.chi2.sf(chi2, gl)))


def kolmogorov_smirnov(numeros: list[float]) -> ResultadoKS:
    """Mayor distancia entre la acumulada empírica y F(x) = x."""
    n = len(numeros)
    d_mas = d_menos = 0.0
    for i, u in enumerate(sorted(numeros), start=1):
        d_mas = max(d_mas, i / n - u)
        d_menos = max(d_menos, u - (i - 1) / n)

    d = max(d_mas, d_menos)
    # Distribución asintótica de Kolmogorov, válida para n grande.
    return ResultadoKS(d_mas, d_menos, d, float(stats.kstwobign.sf(sqrt(n) * d)))


def decision(valor_p: float) -> str:
    return "No se rechaza H0" if valor_p >= ALFA else "Se rechaza H0"

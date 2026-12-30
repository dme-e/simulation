"""Método de aceptación-rechazo de Von Neumann."""

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Problema:
    """Distribución objetivo f, propuesta g (con su forma de generarla) y constante M."""

    nombre: str
    propuesta: str
    f: Callable
    g: Callable
    generar_propuesta: Callable
    m: float
    media_teorica: float

    @property
    def eficiencia_teorica(self) -> float:
        return 100 / self.m


@dataclass(frozen=True)
class Resultado:
    problema: Problema
    n: int
    aceptados_x: np.ndarray
    aceptados_y: np.ndarray
    rechazados_x: np.ndarray
    rechazados_y: np.ndarray

    @property
    def aceptados(self) -> int:
        return len(self.aceptados_x)

    @property
    def rechazados(self) -> int:
        return len(self.rechazados_x)

    @property
    def eficiencia(self) -> float:
        """E = (NA / NG) * 100."""
        return self.aceptados / self.n * 100


# f(x) = 2x con propuesta uniforme: el criterio queda U <= X.
LINEAL = Problema("f(x) = 2x", "g(x) = 1", lambda x: 2 * x, lambda x: 1.0,
                  lambda azar: azar.random(), m=2, media_teorica=2 / 3)

# Actividad complementaria, f(x) = 3x² con propuesta uniforme: el criterio queda U <= X².
CUADRATICA = Problema("f(x) = 3x²", "g(x) = 1", lambda x: 3 * x**2, lambda x: 1.0,
                      lambda azar: azar.random(), m=3, media_teorica=3 / 4)

# Misma f(x) = 3x² con una propuesta más parecida, g(x) = 2x, que se genera como raíz de U.
CUADRATICA_MEJOR = Problema("f(x) = 3x²", "g(x) = 2x", lambda x: 3 * x**2, lambda x: 2 * x,
                            lambda azar: azar.random() ** 0.5, m=1.5, media_teorica=3 / 4)


def simular(problema: Problema, n: int, semilla: int) -> Resultado:
    """Genera n candidatos y decide uno por uno si se aceptan."""
    if n < 1:
        raise ValueError("El número de candidatos debe ser positivo")
    azar = np.random.default_rng(semilla)
    aceptados, rechazados = [], []
    for _ in range(n):
        x = problema.generar_propuesta(azar)
        u = 1.0 - azar.random()  # en (0, 1], así un candidato con f(x) = 0 nunca se acepta
        techo = problema.m * problema.g(x)
        punto = (x, u * techo)  # altura del punto bajo la curva M·g(x)
        if u * techo <= problema.f(x):  # equivale a U <= f(X) / (M·g(X))
            aceptados.append(punto)
        else:
            rechazados.append(punto)
    a = np.array(aceptados).reshape(-1, 2)
    r = np.array(rechazados).reshape(-1, 2)
    return Resultado(problema, n, a[:, 0], a[:, 1], r[:, 0], r[:, 1])

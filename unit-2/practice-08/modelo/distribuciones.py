"""Generación de variables aleatorias por el método de Transformada Inversa.

Este módulo implementa dos operaciones fundamentales de la práctica:

1. La generación de una muestra uniforme U(0,1) con NumPy, garantizando
   que todos los valores pertenezcan al intervalo abierto (0, 1).
2. La Transformada Inversa de la distribución exponencial::

       X = -ln(1 - U) / λ

   evaluada de forma numéricamente estable con ``numpy.log1p``.

La transformación se implementa con operaciones matemáticas explícitas:
no se utiliza ``numpy.random.exponential`` ni ninguna función equivalente
que genere variables exponenciales directamente.
"""

from __future__ import annotations

import numpy as np

# Tamaño de muestra predeterminado de la práctica.
N_PREDETERMINADO = 10000


def validar_lambda(lam: float) -> float:
    """Valida que λ sea un número finito y estrictamente mayor que cero.

    Parameters
    ----------
    lam : float
        Tasa de ocurrencia de la distribución exponencial.

    Returns
    -------
    float
        El valor de λ convertido a ``float``.

    Raises
    ------
    ValueError
        Si λ no es un número finito o no es estrictamente positivo.
    """
    try:
        valor = float(lam)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            f"λ debe ser un número finito y estrictamente mayor que cero; se recibió: {lam!r}"
        ) from exc
    if not np.isfinite(valor) or valor <= 0.0:
        raise ValueError(
            f"λ debe ser un número finito y estrictamente mayor que cero; se recibió: {lam!r}"
        )
    return valor


def generar_uniformes(n: int = N_PREDETERMINADO, semilla: int | None = None) -> np.ndarray:
    """Genera una muestra de `n` números pseudoaleatorios U(0,1).

    Se utiliza el generador pseudoaleatorio de NumPy
    (``numpy.random.default_rng``). Para garantizar que todos los valores
    pertenezcan al intervalo abierto (0, 1) —dominio de la Transformada
    Inversa exponencial— cualquier valor en el borde (0.0) que llegara a
    generarse se vuelve a muestrear.

    Parameters
    ----------
    n : int, opcional
        Cantidad de valores a generar (por defecto 10000).
    semilla : int o None, opcional
        Semilla del generador. Con una semilla fija los resultados son
        reproducibles; con ``None`` el generador se inicializa de forma
        aleatoria.

    Returns
    -------
    numpy.ndarray
        Arreglo de `n` valores en el intervalo abierto (0, 1).

    Raises
    ------
    ValueError
        Si `n` no es un entero estrictamente positivo.
    """
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n <= 0:
        raise ValueError(f"n debe ser un entero estrictamente positivo; se recibió: {n!r}")

    generador = np.random.default_rng(semilla)
    u = generador.random(int(n))

    # Re-muestreo de los valores en el borde para asegurar el intervalo abierto.
    mascara = (u <= 0.0) | (u >= 1.0)
    while np.any(mascara):
        u[mascara] = generador.random(int(np.count_nonzero(mascara)))
        mascara = (u <= 0.0) | (u >= 1.0)
    return u


def transformada_inversa_exponencial(u, lam: float = 0.5) -> np.ndarray:
    """Aplica la Transformada Inversa de la distribución exponencial.

    Implementa explícitamente la fórmula::

        X = -ln(1 - U) / λ

    evaluada como ``-numpy.log1p(-u) / lam`` para mejorar la estabilidad
    numérica cuando `u` está muy cerca de 0 (``log1p`` calcula
    ``ln(1 + z)`` sin perder precisión para `z` pequeño).

    Parameters
    ----------
    u : array_like
        Muestra de valores uniformes en el intervalo abierto (0, 1).
    lam : float, opcional
        Tasa de la distribución exponencial (por defecto 0.5). Debe ser
        un número finito y estrictamente mayor que cero.

    Returns
    -------
    numpy.ndarray
        Muestra exponencial con valores finitos y no negativos.

    Raises
    ------
    ValueError
        Si λ es inválido, si la muestra está vacía o si algún valor de
        `u` no pertenece al intervalo abierto (0, 1).
    """
    lam = validar_lambda(lam)

    valores = np.asarray(u, dtype=float)
    if valores.size == 0:
        raise ValueError("la muestra u no puede estar vacía")
    if not np.all(np.isfinite(valores)):
        raise ValueError("todos los valores de u deben ser números finitos")
    if np.any(valores <= 0.0) or np.any(valores >= 1.0):
        raise ValueError("los valores de u deben pertenecer al intervalo abierto (0, 1)")

    x = -np.log1p(-valores) / lam

    # Verificación final del dominio de la distribución exponencial.
    if not np.all(np.isfinite(x)) or np.any(x < 0.0):
        raise RuntimeError("la transformación produjo valores que deben ser finitos y no negativos")
    return x


def verificar_muestra_exponencial(x) -> bool:
    """Comprueba que una muestra exponencial sea finita y no negativa.

    Parameters
    ----------
    x : array_like
        Muestra a verificar.

    Returns
    -------
    bool
        ``True`` si todos los valores son finitos y ``>= 0``.
    """
    valores = np.asarray(x, dtype=float)
    return bool(np.all(np.isfinite(valores)) and np.all(valores >= 0.0))

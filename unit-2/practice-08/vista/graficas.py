"""Elaboración de gráficas de la simulación.

Genera las tres figuras de la práctica con un estilo académico,
limpio y consistente (títulos descriptivos, etiquetas de ejes con
unidades, leyenda y cuadrícula discreta):

- histograma de la distribución uniforme U(0,1);
- histograma de la muestra exponencial con su densidad teórica
  superpuesta;
- gráfica comparativa de las tres exponenciales (λ = 0.5, 1.0 y 2.0).

Todas las funciones guardan la figura como PNG de buena resolución
(150 ppp) y devuelven la ruta del archivo generado. El backend de
Matplotlib (interactivo o no interactivo) lo decide `main.py` antes de
importar este módulo; en entornos sin entorno gráfico Matplotlib
selecciona `Agg` automáticamente.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from modelo.distribuciones import validar_lambda

# Resolución de las imágenes PNG guardadas (píxeles por pulgada).
DPI = 150

# Colores consistentes para la comparación de los valores de λ.
COLORES_LAMBDA = ("#1f77b4", "#ff7f0e", "#2ca02c")


def _como_arreglo(muestra) -> np.ndarray:
    """Convierte la muestra a un arreglo 1-D de floats finitos y no vacío."""
    valores = np.asarray(muestra, dtype=float)
    if valores.size == 0:
        raise ValueError("la muestra no puede estar vacía")
    if not np.all(np.isfinite(valores)):
        raise ValueError("todos los valores de la muestra deben ser números finitos")
    return valores


def _estilo_ejes(ax, titulo: str, etiqueta_x: str, etiqueta_y: str) -> None:
    """Aplica el estilo académico común a un conjunto de ejes."""
    ax.set_title(titulo)
    ax.set_xlabel(etiqueta_x)
    ax.set_ylabel(etiqueta_y)
    ax.grid(True, linestyle="--", alpha=0.5)


def _guardar(fig, ruta, mostrar: bool) -> Path:
    """Guarda la figura como PNG y cierra la figura."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta, dpi=DPI, bbox_inches="tight")
    if mostrar:
        plt.show()
    plt.close(fig)
    return ruta


def graficar_histograma_uniforme(uniformes, ruta, mostrar: bool = False) -> Path:
    """Genera el histograma de la muestra uniforme U(0,1).

    Se superpone la densidad teórica constante f(u) = 1 para facilitar
    la comparación visual entre la muestra experimental y la
    distribución uniforme.

    Parameters
    ----------
    uniformes : array_like
        Muestra de valores en el intervalo (0, 1).
    ruta : pathlib.Path o str
        Ruta del archivo PNG de salida.
    mostrar : bool, opcional
        Si es ``True``, muestra la gráfica en una ventana.

    Returns
    -------
    pathlib.Path
        Ruta del archivo generado.
    """
    valores = _como_arreglo(uniformes)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(
        valores,
        bins=30,
        density=True,
        alpha=0.65,
        color="#1f77b4",
        edgecolor="white",
        label="Histograma experimental (muestra U(0,1))",
    )
    ax.axhline(1.0, color="#c0392b", linewidth=2.0, linestyle="--", label="Densidad teórica f(u) = 1")
    _estilo_ejes(
        ax,
        f"Distribución uniforme U(0,1) — {valores.size} valores pseudoaleatorios",
        "Valor (u)",
        "Densidad de probabilidad",
    )
    ax.set_xlim(0.0, 1.0)
    ax.legend()
    return _guardar(fig, ruta, mostrar)


def graficar_histograma_exponencial(exponenciales, lam: float, ruta, mostrar: bool = False) -> Path:
    """Genera el histograma de la muestra exponencial y su curva teórica.

    El histograma se normaliza como densidad de probabilidad y se
    superpone la densidad teórica::

        f(x) = λ · exp(-λx),   para x >= 0.

    Parameters
    ----------
    exponenciales : array_like
        Muestra exponencial generada por Transformada Inversa.
    lam : float
        Tasa de la distribución exponencial (λ > 0).
    ruta : pathlib.Path o str
        Ruta del archivo PNG de salida.
    mostrar : bool, opcional
        Si es ``True``, muestra la gráfica en una ventana.

    Returns
    -------
    pathlib.Path
        Ruta del archivo generado.
    """
    lam = validar_lambda(lam)
    valores = _como_arreglo(exponenciales)

    # Dominio de la curva teórica: de 0 hasta un poco más del máximo observado.
    x_max = float(np.max(valores))
    x_teorica = np.linspace(0.0, max(x_max, 1.0 / lam) * 1.05, 300)
    y_teorica = lam * np.exp(-lam * x_teorica)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(
        valores,
        bins=40,
        density=True,
        alpha=0.6,
        color="#1f77b4",
        edgecolor="white",
        label="Histograma experimental (Transformada Inversa)",
    )
    ax.plot(
        x_teorica,
        y_teorica,
        color="#c0392b",
        linewidth=2.2,
        label=f"Densidad teórica f(x) = λ·exp(-λx), λ = {lam}",
    )
    _estilo_ejes(
        ax,
        f"Distribución exponencial por Transformada Inversa (λ = {lam})",
        "Tiempo entre eventos (x)",
        "Densidad de probabilidad",
    )
    ax.set_xlim(0.0, float(np.percentile(valores, 99.5)) * 1.1)
    ax.legend()
    return _guardar(fig, ruta, mostrar)


def graficar_comparacion_lambdas(muestras: dict, ruta, mostrar: bool = False) -> Path:
    """Genera la gráfica comparativa de las exponenciales para varios λ.

    Se superponen los histogramas normalizados (con transparencia) y las
    densidades teóricas de cada λ usando los mismos intervalos de
    agrupación y el mismo rango en el eje X, de modo que las tres
    distribuciones sean visualmente comparables.

    Parameters
    ----------
    muestras : dict
        Diccionario {λ: muestra exponencial} con las muestras obtenidas
        de la misma muestra uniforme.
    ruta : pathlib.Path o str
        Ruta del archivo PNG de salida.
    mostrar : bool, opcional
        Si es ``True``, muestra la gráfica en una ventana.

    Returns
    -------
    pathlib.Path
        Ruta del archivo generado.
    """
    if not muestras:
        raise ValueError("debe indicarse al menos una muestra exponencial")

    datos = []
    for lam, muestra in muestras.items():
        lam = validar_lambda(lam)
        datos.append((lam, _como_arreglo(muestra)))
    datos.sort(key=lambda par: par[0])

    # Intervalo común de comparación: hasta el percentil 99 de la cola
    # más larga (λ más pequeño), para que las tres curvas se lean juntas.
    x_superior = float(np.percentile(datos[0][1], 99))
    bins = np.linspace(0.0, x_superior, 51)
    x_teorica = np.linspace(0.0, x_superior, 300)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    for indice, (lam, valores) in enumerate(datos):
        color = COLORES_LAMBDA[indice % len(COLORES_LAMBDA)]
        ax.hist(
            valores,
            bins=bins,
            density=True,
            alpha=0.35,
            color=color,
            edgecolor="white",
            label=f"Histograma experimental λ = {lam}",
        )
        ax.plot(
            x_teorica,
            lam * np.exp(-lam * x_teorica),
            color=color,
            linewidth=2.2,
            label=f"Densidad teórica λ = {lam}",
        )
    _estilo_ejes(
        ax,
        "Comparación de distribuciones exponenciales para distintos valores de λ",
        "Tiempo entre eventos (x)",
        "Densidad de probabilidad",
    )
    ax.set_xlim(0.0, x_superior)
    ax.legend()
    return _guardar(fig, ruta, mostrar)

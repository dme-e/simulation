"""Cálculos estadísticos de la simulación.

Incluye:

- medidas experimentales: media y varianza poblacional;
- medidas teóricas de la distribución exponencial: media 1/λ y
  varianza 1/λ²;
- error porcentual absoluto entre medidas experimentales y teóricas;
- tablas comparativas construidas con Pandas;
- persistencia de las muestras y de las tablas en archivos CSV.

Decisión sobre la varianza: se utiliza de manera consistente la
varianza poblacional (``ddof=0``), es decir, la que divide entre N. La
simulación compara la muestra generada contra los parámetros teóricos
de la distribución (media 1/λ y varianza 1/λ²), que son momentos
poblacionales; usar el mismo criterio en ambos lados hace comparables
las magnitudes y, para N = 10000, la diferencia con la varianza
muestral (ddof=1) es despreciable.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from modelo.distribuciones import validar_lambda

# Orden de las columnas de la tabla comparativa final.
COLUMNAS_TABLA = [
    "Lambda",
    "Media teórica",
    "Media experimental",
    "Varianza teórica",
    "Varianza experimental",
    "Error porcentual de la media",
    "Error porcentual de la varianza",
]


def _como_arreglo(muestra) -> np.ndarray:
    """Convierte la muestra a un arreglo 1-D de floats finitos y no vacío."""
    valores = np.asarray(muestra, dtype=float)
    if valores.size == 0:
        raise ValueError("la muestra no puede estar vacía")
    if not np.all(np.isfinite(valores)):
        raise ValueError("todos los valores de la muestra deben ser números finitos")
    return valores


def media_muestral(muestra) -> float:
    """Devuelve la media aritmética de la muestra."""
    return float(np.mean(_como_arreglo(muestra)))


def varianza_poblacional(muestra) -> float:
    """Devuelve la varianza poblacional (ddof=0) de la muestra.

    Divide entre N de forma consistente con los parámetros teóricos
    poblacionales (1/λ y 1/λ²) con los que se compara.
    """
    return float(np.var(_como_arreglo(muestra)))


def media_teorica_exponencial(lam: float) -> float:
    """Devuelve la media teórica de la exponencial: 1/λ."""
    lam = validar_lambda(lam)
    return 1.0 / lam


def varianza_teorica_exponencial(lam: float) -> float:
    """Devuelve la varianza teórica de la exponencial: 1/λ²."""
    lam = validar_lambda(lam)
    return 1.0 / (lam * lam)


def error_porcentual_absoluto(experimental: float, teorico: float) -> float:
    """Devuelve el error porcentual absoluto.

    Se aplica la fórmula::

        error porcentual = |experimental - teórico| / |teórico| * 100

    Raises
    ------
    ValueError
        Si alguno de los valores no es finito o si el valor teórico es
        cero (la fórmula no está definida).
    """
    exp = float(experimental)
    teo = float(teorico)
    if not np.isfinite(exp) or not np.isfinite(teo):
        raise ValueError("las medidas deben ser números finitos")
    if teo == 0.0:
        raise ValueError("el valor teórico no puede ser cero para calcular el error porcentual")
    return abs(exp - teo) / abs(teo) * 100.0


def calcular_estadisticas_exponenciales(muestra, lam: float) -> dict:
    """Resume una muestra exponencial frente a su distribución teórica.

    Parameters
    ----------
    muestra : array_like
        Muestra exponencial generada por Transformada Inversa.
    lam : float
        Tasa de la distribución exponencial (λ > 0).

    Returns
    -------
    dict
        Diccionario con la media y la varianza experimentales, las
        teóricas y los errores porcentuales correspondientes.
    """
    lam = validar_lambda(lam)
    media_exp = media_muestral(muestra)
    varianza_exp = varianza_poblacional(muestra)
    media_teo = media_teorica_exponencial(lam)
    varianza_teo = varianza_teorica_exponencial(lam)
    return {
        "lambda": lam,
        "media_teorica": media_teo,
        "media_experimental": media_exp,
        "varianza_teorica": varianza_teo,
        "varianza_experimental": varianza_exp,
        "error_porcentual_media": error_porcentual_absoluto(media_exp, media_teo),
        "error_porcentual_varianza": error_porcentual_absoluto(varianza_exp, varianza_teo),
    }


def tabla_comparativa(resumenes: list) -> pd.DataFrame:
    """Construye la tabla comparativa final con Pandas.

    Parameters
    ----------
    resumenes : list
        Lista de diccionarios devueltos por
        :func:`calcular_estadisticas_exponenciales`.

    Returns
    -------
    pandas.DataFrame
        Tabla con una fila por λ y las columnas de :data:`COLUMNAS_TABLA`.
    """
    filas = [
        {
            "Lambda": r["lambda"],
            "Media teórica": r["media_teorica"],
            "Media experimental": r["media_experimental"],
            "Varianza teórica": r["varianza_teorica"],
            "Varianza experimental": r["varianza_experimental"],
            "Error porcentual de la media": r["error_porcentual_media"],
            "Error porcentual de la varianza": r["error_porcentual_varianza"],
        }
        for r in resumenes
    ]
    return pd.DataFrame(filas, columns=COLUMNAS_TABLA)


def guardar_muestras_csv(ruta, uniformes, exponenciales: dict) -> Path:
    """Guarda la muestra uniforme y las muestras exponenciales en CSV.

    El archivo contiene la columna ``uniforme`` y una columna
    ``exp_lambda_<λ>`` por cada parámetro de la experimentación.

    Parameters
    ----------
    ruta : pathlib.Path o str
        Ruta del archivo CSV (se crean los directorios necesarios).
    uniformes : array_like
        Muestra uniforme original U(0,1).
    exponenciales : dict
        Diccionario {λ: muestra exponencial} con las muestras
        obtenidas de la misma muestra uniforme.

    Returns
    -------
    pathlib.Path
        Ruta del archivo generado.
    """
    ruta = Path(ruta)
    u = _como_arreglo(uniformes)
    datos = {"uniforme": u}
    for lam, muestra in exponenciales.items():
        x = _como_arreglo(muestra)
        if x.size != u.size:
            raise ValueError("todas las muestras deben tener la misma cantidad de datos")
        datos[f"exp_lambda_{lam}"] = x

    ruta.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(datos).to_csv(ruta, index=False, encoding="utf-8")
    return ruta


def guardar_tabla_csv(tabla: pd.DataFrame, ruta) -> Path:
    """Guarda una tabla comparativa en un archivo CSV.

    Parameters
    ----------
    tabla : pandas.DataFrame
        Tabla a persistir.
    ruta : pathlib.Path o str
        Ruta del archivo CSV (se crean los directorios necesarios).

    Returns
    -------
    pathlib.Path
        Ruta del archivo generado.
    """
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(ruta, index=False, encoding="utf-8")
    return ruta

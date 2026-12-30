"""Vista de consola: imprime los resultados de cada actividad."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from modelo.distribuciones import verificar_muestra_exponencial
from modelo.estadisticas import error_porcentual_absoluto, media_muestral, varianza_poblacional

# Valores teóricos de referencia de la guía: {λ: (media 1/λ, varianza 1/λ²)}.
TABLA_TEORICA = {0.5: (2.00, 4.00), 1.0: (1.00, 1.00), 2.0: (0.50, 0.25)}

SEPARADOR = "=" * 66


def imprimir_seccion(titulo: str) -> None:
    """Imprime un separador y el título de una sección."""
    print()
    print(SEPARADOR)
    print(f" {titulo}")
    print(SEPARADOR)


def mostrar_configuracion(n: int, semilla: int, lambdas: tuple) -> None:
    """Muestra la configuración de la simulación."""
    imprimir_seccion("Práctica 08 — Transformada Inversa")
    print(f"  Tamaño de la muestra (N) ....... {n}")
    print(f"  Semilla del generador .......... {semilla}")
    print(f"  Valores de λ ................... {lambdas}")


def mostrar_resultados_uniformes(uniformes: np.ndarray) -> None:
    """Muestra las estadísticas de la muestra uniforme (Actividad 1)."""
    imprimir_seccion("Actividad 1 — Distribución uniforme U(0,1)")

    media_exp = media_muestral(uniformes)
    varianza_exp = varianza_poblacional(uniformes)
    media_teo = 0.5
    varianza_teo = 1.0 / 12.0

    print(f"  Valores generados .............. {uniformes.size}")
    print(f"  Mínimo / máximo ................ {uniformes.min():.6f} / {uniformes.max():.6f}")
    print()
    tabla = pd.DataFrame(
        [
            {
                "Medida": "Media",
                "Experimental": media_exp,
                "Teórica": media_teo,
                "Error porcentual (%)": error_porcentual_absoluto(media_exp, media_teo),
            },
            {
                "Medida": "Varianza",
                "Experimental": varianza_exp,
                "Teórica": varianza_teo,
                "Error porcentual (%)": error_porcentual_absoluto(varianza_exp, varianza_teo),
            },
        ]
    )
    print(tabla.round(6).to_string(index=False))
    print()
    print("  Media teórica de U(0,1): 0.5 — varianza teórica: 1/12 ≈ 0.083333.")


def mostrar_transformada_inversa(uniformes: np.ndarray, exponenciales: np.ndarray) -> None:
    """Muestra los primeros valores exponenciales y las verificaciones (Actividad 2)."""
    imprimir_seccion("Actividad 2 — Transformada Inversa exponencial (λ = 0.5)")
    print("  Fórmula implementada: X = -ln(1 - U) / λ, evaluada como -np.log1p(-u) / λ")
    print()
    print("  Primeros 10 valores exponenciales:")
    for posicion, valor in enumerate(exponenciales[:10], start=1):
        print(f"    [{posicion:2d}] {valor:.6f}")
    print()
    print(f"  Cantidad total de datos generados ... {exponenciales.size}")
    finitos = bool(np.all(np.isfinite(exponenciales)))
    no_negativos = bool(np.all(exponenciales >= 0.0))
    print(f"  Valores finitos ..................... {'sí' if finitos else 'no'}")
    print(f"  Valores no negativos ................ {'sí' if no_negativos else 'no'}")
    print(f"  Verificación integrada ............... {'correcta' if verificar_muestra_exponencial(exponenciales) else 'fallida'}")


def mostrar_estadisticas_lambda(resumen: dict) -> None:
    """Muestra la comparación estadística para un valor de λ (Actividad 4)."""
    lam = resumen["lambda"]
    imprimir_seccion(f"Actividad 4 — Comparación de medidas estadísticas (λ = {lam})")
    tabla = pd.DataFrame(
        [
            {
                "Medida": "Media",
                "Experimental": resumen["media_experimental"],
                "Teórica": resumen["media_teorica"],
                "Error porcentual (%)": resumen["error_porcentual_media"],
            },
            {
                "Medida": "Varianza",
                "Experimental": resumen["varianza_experimental"],
                "Teórica": resumen["varianza_teorica"],
                "Error porcentual (%)": resumen["error_porcentual_varianza"],
            },
        ]
    )
    print(tabla.round(4).to_string(index=False))
    print()
    print(
        f"  Media teórica = 1/λ = {resumen['media_teorica']:.4f}; "
        f"varianza teórica = 1/λ² = {resumen['varianza_teorica']:.4f}"
    )
    print("  Fórmula: error porcentual = |experimental - teórico| / |teórico| * 100")
    print("  La varianza se calcula como varianza poblacional (ddof=0): divide entre N")
    print("  para ser consistente con la varianza teórica 1/λ², que también es un")
    print("  parámetro poblacional.")


def verificar_valores_teoricos(resumenes: list) -> bool:
    """Comprueba que los valores teóricos coincidan con la tabla de referencia."""
    for resumen in resumenes:
        lam = resumen["lambda"]
        media_esperada, varianza_esperada = TABLA_TEORICA[lam]
        if abs(resumen["media_teorica"] - media_esperada) > 1e-12:
            return False
        if abs(resumen["varianza_teorica"] - varianza_esperada) > 1e-12:
            return False
    return True


def mostrar_experimentacion(tabla: pd.DataFrame, resumenes: list) -> None:
    """Muestra la tabla comparativa final de la experimentación (Actividad 5)."""
    imprimir_seccion("Actividad 5 — Experimentación con λ = 0.5, 1.0 y 2.0")
    print("  Tabla comparativa final:")
    print()
    print(tabla.round(4).to_string(index=False))
    print()
    teoricos_ok = verificar_valores_teoricos(resumenes)
    print(f"  Verificación de valores teóricos (0.5→2.00/4.00, 1.0→1.00/1.00, 2.0→0.50/0.25): {'correcta' if teoricos_ok else 'fallida'}")


def mostrar_interpretacion(resumenes: list) -> None:
    """Muestra una breve interpretación de los resultados obtenidos."""
    imprimir_seccion("Interpretación de los resultados")
    print(
        """  Las medidas experimentales de las tres muestras se acercan a los
  valores teóricos (errores porcentuales pequeños), lo que confirma que
  la Transformada Inversa genera variables con la distribución esperada.

  Al aumentar λ, la media (1/λ) y la varianza (1/λ²) disminuyen: la
  distribución se concentra cerca de cero y los tiempos de espera entre
  eventos se acortan. Esto se observa con claridad en la gráfica
  comparativa.

  Las pequeñas diferencias entre lo experimental y lo teórico son
  debidas a la variabilidad estadística de la muestra: con N = 10000
  valores los estimadores se concentran alrededor de los parámetros
  poblacionales, pero no coinciden exactamente con ellos.

  Los errores porcentuales son idénticos para los tres λ porque las
  tres muestras se obtienen de la misma U aplicando solo un factor de
  escala 1/λ: los errores relativos se conservan al escalar."""
    )
    print()
    for resumen in resumenes:
        print(
            f"    λ = {resumen['lambda']}: error de la media = "
            f"{resumen['error_porcentual_media']:.2f} %, error de la varianza = "
            f"{resumen['error_porcentual_varianza']:.2f} %"
        )


def mostrar_archivos(rutas: list) -> None:
    """Muestra la ubicación de los archivos generados."""
    imprimir_seccion("Archivos generados")
    for ruta in rutas:
        print(f"  {Path(ruta).as_posix()}")
    print()
    print("  Los archivos se regeneran en cada ejecución del programa.")

"""Práctica 05: generador congruencial lineal (LCG) en Python.

Uso, desde unit-2/practice-05/python:
    python -m src.main
"""

from __future__ import annotations

from pathlib import Path

from src.controlador.controlador import ControladorLCG
from src.modelo.lcg import ConfiguracionLCG
from src.vista.consola import (
    imprimir_analisis_periodos,
    imprimir_comparacion,
    imprimir_primeros_valores,
)
from src.vista.graficas import graficar_secuencia, graficar_semillas

# Parámetros de la guía
MULTIPLICADOR = 1664525
INCREMENTO = 1013904223
MODULO = 2**32
CANTIDAD = 10_000
SEMILLAS = (12345, 2026)  # la de la guía y otra para comparar

RESULTADOS = Path(__file__).resolve().parents[2] / "resultados"


def main() -> None:
    secuencias = {}
    for semilla in SEMILLAS:
        configuracion = ConfiguracionLCG(MULTIPLICADOR, INCREMENTO, MODULO, semilla)
        controlador = ControladorLCG(configuracion, CANTIDAD)
        valores = controlador.generar_secuencia()
        secuencias[semilla] = valores

        print(f"\nSecuencia Python (semilla={semilla}, n={CANTIDAD})")
        imprimir_primeros_valores(valores, 20)
        controlador.exportar_csv(valores, RESULTADOS / f"secuencia_python_semilla{semilla}.csv")

        ruta_java = RESULTADOS / f"secuencia_java_semilla{semilla}.csv"
        if ruta_java.exists():
            filas, coinciden = controlador.comparar_con_java(valores, ruta_java)
            imprimir_comparacion(semilla, filas, coinciden, len(valores))
        else:
            print("\nFalta el CSV de Java: ejecuta primero la versión Java para comparar.")

    print("\nAnálisis del período")
    casos = [("Guía (m=2^32)", MULTIPLICADOR, INCREMENTO, MODULO, 12345, False)]
    for bits in (8, 12, 16):
        m = 2**bits
        casos.append((f"Guía reducida a m=2^{bits}", MULTIPLICADOR % m, INCREMENTO % m, m, 12345 % m, True))
    casos.append(("Inadecuado (a=5, c=0, m=16)", 5, 0, 16, 1, True))
    imprimir_analisis_periodos(ControladorLCG.analizar_periodos(casos))

    graficar_secuencia(secuencias[12345], 12345, RESULTADOS / "secuencia_semilla12345.png")
    graficar_semillas(secuencias, RESULTADOS / "comparacion_semillas.png")
    print(f"\nCSV y gráficas guardados en: {RESULTADOS}")


if __name__ == "__main__":
    main()

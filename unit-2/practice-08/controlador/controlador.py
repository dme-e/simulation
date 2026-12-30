"""Controlador: ejecuta las cinco actividades y entrega los resultados a las vistas."""

from __future__ import annotations

from pathlib import Path

from modelo.distribuciones import (
    N_PREDETERMINADO,
    generar_uniformes,
    transformada_inversa_exponencial,
)
from modelo.estadisticas import (
    calcular_estadisticas_exponenciales,
    guardar_muestras_csv,
    guardar_tabla_csv,
    tabla_comparativa,
)
from vista import consola, graficas

LAMBDAS = (0.5, 1.0, 2.0)
LAMBDA_INICIAL = LAMBDAS[0]


def ejecutar(carpeta: Path, semilla: int, mostrar: bool = False) -> None:
    consola.mostrar_configuracion(N_PREDETERMINADO, semilla, LAMBDAS)

    # Actividad 1: muestra uniforme
    uniformes = generar_uniformes(semilla=semilla)
    consola.mostrar_resultados_uniformes(uniformes)

    # Actividad 2: transformada inversa, con la misma U para cada λ
    exponenciales = {lam: transformada_inversa_exponencial(uniformes, lam) for lam in LAMBDAS}
    consola.mostrar_transformada_inversa(uniformes, exponenciales[LAMBDA_INICIAL])

    # Actividad 4: medidas experimentales y teóricas
    resumenes = [calcular_estadisticas_exponenciales(x, lam) for lam, x in exponenciales.items()]
    consola.mostrar_estadisticas_lambda(resumenes[0])

    # Actividad 5: comparación de los tres valores de λ
    tabla = tabla_comparativa(resumenes)
    consola.mostrar_experimentacion(tabla, resumenes)
    consola.mostrar_interpretacion(resumenes)

    # Actividad 3 y archivos de salida
    consola.mostrar_archivos([
        graficas.graficar_histograma_uniforme(
            uniformes, carpeta / "histograma_uniforme.png", mostrar),
        graficas.graficar_histograma_exponencial(
            exponenciales[LAMBDA_INICIAL], LAMBDA_INICIAL,
            carpeta / "histograma_exponencial.png", mostrar),
        graficas.graficar_comparacion_lambdas(
            exponenciales, carpeta / "comparacion_lambda.png", mostrar),
        guardar_tabla_csv(tabla, carpeta / "comparacion_estadistica.csv"),
        guardar_muestras_csv(carpeta / "muestras_generadas.csv", uniformes, exponenciales),
    ])

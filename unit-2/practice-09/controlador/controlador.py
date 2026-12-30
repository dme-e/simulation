"""Ejecuta las simulaciones de la guía y entrega los resultados a las vistas."""

from modelo.aceptacion_rechazo import CUADRATICA, CUADRATICA_MEJOR, LINEAL, simular
from vista import consola, graficas

TAMANOS = (1_000, 5_000, 10_000)
SEMILLA = 42


def ejecutar(carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)

    lineales = [simular(LINEAL, n, SEMILLA) for n in TAMANOS]
    consola.mostrar_eficiencias("Actividad principal: f(x) = 2x", lineales)

    cuadraticas = [simular(CUADRATICA, n, SEMILLA) for n in TAMANOS]
    consola.mostrar_eficiencias("Actividad complementaria: f(x) = 3x²", cuadraticas)

    mejor = simular(CUADRATICA_MEJOR, TAMANOS[-1], SEMILLA)
    consola.mostrar_eficiencias("Influencia de la propuesta en f(x) = 3x²", [cuadraticas[-1], mejor])

    consola.guardar_csv([*lineales, *cuadraticas, mejor], carpeta / "eficiencias.csv")
    graficas.graficar_simulacion(lineales[-1], carpeta / "lineal_2x.png")
    graficas.graficar_simulacion(cuadraticas[-1], carpeta / "cuadratica_3x2.png")
    graficas.graficar_simulacion(mejor, carpeta / "cuadratica_propuesta_2x.png")
    graficas.graficar_eficiencia(lineales, carpeta / "eficiencia.png")
    print(f"\nCSV y gráficas guardados en: {carpeta}")

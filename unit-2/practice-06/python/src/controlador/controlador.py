"""Coordina el generador, las pruebas y las vistas."""

from time import perf_counter

from src.modelo.lcg import CONFIGURACIONES, generar
from src.modelo.pruebas import chi_cuadrado, kolmogorov_smirnov
from src.vista import archivos, consola, graficas

CANTIDAD = 10_000
TAMANOS = (1_000, 10_000, 100_000, 1_000_000)


def evaluar(config, n):
    """Genera n números y aplica las dos pruebas; mide el tiempo total."""
    inicio = perf_counter()
    numeros = generar(config, n)
    chi = chi_cuadrado(numeros)
    ks = kolmogorov_smirnov(numeros)
    tiempo = perf_counter() - inicio
    fila = {"configuracion": config.nombre, "n": n, "chi2": chi.estadistico, "p_chi2": chi.valor_p,
            "d": ks.estadistico, "p_ks": ks.valor_p, "tiempo": tiempo}
    return numeros, chi, ks, fila


def ejecutar(carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)

    # 1. Detalle con los parámetros de la guía
    principal = CONFIGURACIONES[0]
    numeros, chi, ks, _ = evaluar(principal, CANTIDAD)
    consola.mostrar_detalle(principal.nombre, numeros, chi, ks)
    archivos.guardar_numeros(numeros, carpeta / "numeros_python.csv")

    # 2. Comparación de configuraciones
    evaluaciones = {c.nombre: evaluar(c, CANTIDAD) for c in CONFIGURACIONES}
    filas_config = [e[3] for e in evaluaciones.values()]
    consola.mostrar_resumen("Comparación de configuraciones", filas_config)
    archivos.guardar_resumen(filas_config, carpeta / "configuraciones_python.csv")

    # 3. Tamaños de muestra y comparación con Java
    filas_n = [evaluar(principal, n)[3] for n in TAMANOS]
    consola.mostrar_resumen("Efecto del tamaño de muestra", filas_n)
    archivos.guardar_resumen(filas_n, carpeta / "tamanos_python.csv")
    ruta_java = carpeta / "tamanos_java.csv"
    if ruta_java.exists():
        consola.mostrar_comparacion(list(zip(filas_n, archivos.leer_resumen(ruta_java))))
    else:
        print("\nFalta tamanos_java.csv: ejecuta primero la versión Java para comparar.")

    graficas.graficar_frecuencias(chi, carpeta / "chi_cuadrado.png")
    elegidas = [principal.nombre, "Período 64", "Período 4"]
    graficas.graficar_acumuladas({n: evaluaciones[n][0] for n in elegidas},
                                 carpeta / "kolmogorov_smirnov.png")
    print(f"\nCSV y gráficas guardados en: {carpeta}")

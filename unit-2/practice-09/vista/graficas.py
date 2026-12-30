"""Gráficas de aceptados y rechazados, histograma con la curva y eficiencia."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

EJE_X = np.linspace(0, 1, 200)


def graficar_simulacion(resultado, ruta):
    """Izquierda: puntos aceptados y rechazados. Derecha: histograma y curva teórica."""
    p = resultado.problema
    curva = p.f(EJE_X)
    techo = p.m * np.array([p.g(x) for x in EJE_X])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    ax1.scatter(resultado.rechazados_x, resultado.rechazados_y, s=3, color="tab:red", alpha=0.5,
                label=f"Rechazados ({resultado.rechazados})")
    ax1.scatter(resultado.aceptados_x, resultado.aceptados_y, s=3, color="tab:green", alpha=0.5,
                label=f"Aceptados ({resultado.aceptados})")
    ax1.plot(EJE_X, curva, color="black", label=p.nombre)
    ax1.plot(EJE_X, techo, "--", color="tab:blue", label="M·g(x)")
    ax1.set(title="Candidatos generados", xlabel="x", ylabel="U·M·g(x)")
    ax1.legend(loc="upper left")

    ax2.hist(resultado.aceptados_x, bins=30, range=(0, 1), density=True, alpha=0.6,
             edgecolor="white", label="Muestra aceptada")
    ax2.plot(EJE_X, curva, color="black", label=f"Densidad teórica {p.nombre}")
    ax2.set(title="Histograma y curva teórica", xlabel="x", ylabel="Densidad")
    ax2.legend(loc="upper left")

    fig.suptitle(f"Aceptación-rechazo: {p.nombre}, {p.propuesta}, M = {p.m}, N = {resultado.n}, "
                 f"eficiencia = {resultado.eficiencia:.2f} %")
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def graficar_eficiencia(resultados, ruta):
    """Eficiencia experimental frente a la teórica para cada N."""
    etiquetas = [f"N = {r.n}" for r in resultados]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    barras = ax.bar(etiquetas, [r.eficiencia for r in resultados], width=0.5, alpha=0.75)
    ax.bar_label(barras, fmt="%.2f %%", label_type="center", color="white")
    teorica = resultados[0].problema.eficiencia_teorica
    ax.axhline(teorica, color="red", linestyle="--", label=f"Teórica ({teorica:.0f} %)")
    ax.set(title="Eficiencia del método para f(x) = 2x", ylabel="Eficiencia (%)", ylim=(0, 65))
    ax.legend()
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)

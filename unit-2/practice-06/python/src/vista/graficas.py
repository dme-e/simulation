"""Gráficas de las pruebas de uniformidad."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def graficar_frecuencias(chi, ruta):
    k = len(chi.observadas)
    etiquetas = [f"{i / k:.1f}-{(i + 1) / k:.1f}" for i in range(k)]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    barras = ax.bar(etiquetas, chi.observadas, alpha=0.75, label="Observada")
    ax.bar_label(barras, label_type="center", color="white")
    ax.axhline(chi.esperada, color="red", linestyle="--", label="Esperada")
    ax.set(title="Chi-cuadrado: frecuencias por intervalo", xlabel="Intervalo", ylabel="Frecuencia")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def graficar_acumuladas(muestras, ruta):
    """Acumulada empírica y teórica de cada configuración (nombre -> números)."""
    fig, ejes = plt.subplots(1, len(muestras), figsize=(5 * len(muestras), 4.5))
    for ax, (nombre, numeros) in zip(ejes, muestras.items()):
        n = len(numeros)
        ax.step(sorted(numeros), [i / n for i in range(1, n + 1)], where="post", label="Empírica Fn(x)")
        ax.plot([0, 1], [0, 1], "r--", label="Teórica F(x) = x")
        ax.set(title=nombre, xlabel="x", ylabel="Probabilidad acumulada")
        ax.grid(True, alpha=0.3)
        ax.legend()
    fig.suptitle("Kolmogorov-Smirnov: acumulada empírica y teórica")
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)

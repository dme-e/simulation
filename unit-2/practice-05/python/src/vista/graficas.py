"""Gráficas de la secuencia: dispersión de U(n), pares consecutivos e histograma."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.modelo.lcg import ValorLCG


def graficar_secuencia(valores: list[ValorLCG], semilla: int, ruta: Path) -> None:
    u = [v.u for v in valores]
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 4.5))

    ax1.plot(range(1, 201), u[:200], marker=".", linewidth=0.7)
    ax1.set(title="Primeros 200 valores", xlabel="n", ylabel="U(n)")

    ax2.scatter(u[:-1], u[1:], s=2)
    ax2.set(title="Pares consecutivos", xlabel="U(n)", ylabel="U(n+1)")

    ax3.hist(u, bins=10, range=(0, 1), edgecolor="white")
    ax3.axhline(len(u) / 10, color="red", linestyle="--", label="Frecuencia esperada")
    ax3.set(title=f"Histograma ({len(u)} valores)", xlabel="U(n)", ylabel="Frecuencia")
    ax3.legend(loc="lower right")

    fig.suptitle(f"Generador congruencial lineal, semilla {semilla}")
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def graficar_semillas(por_semilla: dict[int, list[ValorLCG]], ruta: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for semilla, valores in por_semilla.items():
        ax.plot(range(1, 51), [v.u for v in valores[:50]], marker="o", markersize=3,
                linewidth=1, label=f"Semilla {semilla}")
    ax.set(title="Efecto de cambiar la semilla (primeros 50 valores)", xlabel="n", ylabel="U(n)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)

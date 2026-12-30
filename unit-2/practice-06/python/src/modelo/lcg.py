"""Generador congruencial lineal: X(n+1) = (a * X(n) + c) mod m, U(n) = X(n) / m."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConfiguracionLCG:
    nombre: str
    a: int
    c: int
    m: int
    semilla: int

    def __post_init__(self):
        if self.m < 1 or not 0 <= self.semilla < self.m:
            raise ValueError("Se requiere m >= 1 y una semilla en [0, m)")


# Parámetros de la práctica 05 y cuatro variantes para comparar.
CONFIGURACIONES = (
    ConfiguracionLCG("Guía, semilla 12345", 1664525, 1013904223, 2**32, 12345),
    ConfiguracionLCG("Guía, semilla 2026", 1664525, 1013904223, 2**32, 2026),
    ConfiguracionLCG("RANDU", 65539, 0, 2**31, 12345),
    ConfiguracionLCG("Período 64", 5, 0, 256, 1),
    ConfiguracionLCG("Período 4", 5, 0, 16, 1),
)


def generar(config: ConfiguracionLCG, cantidad: int) -> list[float]:
    """Devuelve `cantidad` números pseudoaleatorios en [0, 1)."""
    if cantidad < 1:
        raise ValueError("La cantidad debe ser positiva")
    x = config.semilla
    numeros = []
    for _ in range(cantidad):
        x = (config.a * x + config.c) % config.m
        numeros.append(x / config.m)
    return numeros

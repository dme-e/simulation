"""Controller: coordinates the LCG model, the analysis and the outputs."""

from __future__ import annotations

import csv
from pathlib import Path

from src.modelo.lcg import (
    ConfiguracionLCG,
    GeneradorLCG,
    ValorLCG,
    cumple_hull_dobell,
    periodo_empirico,
)

CABECERA_CSV = ["indice", "x", "u"]


class ControladorLCG:
    """Generates the sequence, analyses its period and exports the results."""

    def __init__(self, configuracion: ConfiguracionLCG, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad de valores debe ser positiva")
        self._config = configuracion
        self._cantidad = cantidad

    def generar_secuencia(self) -> list[ValorLCG]:
        return GeneradorLCG(self._config).generar(self._cantidad)

    @staticmethod
    def exportar_csv(valores: list[ValorLCG], ruta: Path) -> None:
        """Write the sequence to CSV so Java and Python outputs can be compared."""
        ruta.parent.mkdir(parents=True, exist_ok=True)
        with ruta.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(CABECERA_CSV)
            for valor in valores:
                escritor.writerow([valor.indice, valor.x, repr(valor.u)])

    @staticmethod
    def analizar_periodos(
        parametros: list[tuple[str, int, int, int, int, bool]],
    ) -> list[dict]:
        """Analyse several configurations.

        Each tuple is (etiqueta, a, c, m, semilla, medir). For every one we
        report whether Hull-Dobell holds. The period is measured by counting
        when `medir` is True; for m = 2^32 it is deduced from Hull-Dobell.
        """
        filas: list[dict] = []
        for etiqueta, a, c, m, semilla, medir in parametros:
            if medir:
                periodo = periodo_empirico(a, c, m, semilla)
            else:
                periodo = m if cumple_hull_dobell(a, c, m) else None
            filas.append(
                {
                    "etiqueta": etiqueta,
                    "a": a,
                    "c": c,
                    "m": m,
                    "semilla": semilla,
                    "hull_dobell": cumple_hull_dobell(a, c, m),
                    "periodo": periodo,
                }
            )
        return filas

    @staticmethod
    def comparar_con_java(valores: list[ValorLCG], ruta_java: Path) -> tuple[list[dict], int]:
        """Compara la secuencia con el CSV de Java: primeras 20 filas y total de coincidencias."""
        with ruta_java.open(encoding="utf-8") as archivo:
            java = [int(fila["x"]) for fila in csv.DictReader(archivo)]
        if len(java) != len(valores):
            raise ValueError(f"Java tiene {len(java)} valores y Python {len(valores)}")
        filas = [
            {"n": v.indice, "python": v.x, "java": x, "u": v.u}
            for v, x in zip(valores[:20], java)
        ]
        return filas, sum(v.x == x for v, x in zip(valores, java))

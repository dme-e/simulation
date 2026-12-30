"""Console view: prints tables for the LCG practice."""

from __future__ import annotations

from src.modelo.lcg import ValorLCG


def imprimir_primeros_valores(valores: list[ValorLCG], cantidad: int = 20) -> None:
    print(f"{'n':>4} | {'X(n)':>12} | {'U(n)':>12}")
    print("-" * 36)
    for valor in valores[:cantidad]:
        print(f"{valor.indice:>4} | {valor.x:>12} | {valor.u:>12.8f}")


def imprimir_analisis_periodos(filas: list[dict]) -> None:
    print(f"{'Caso':<28} | {'a':>10} | {'c':>10} | {'m':>10} | {'Hull-Dobell':>11} | {'Período':>10}")
    print("-" * 97)
    for fila in filas:
        periodo = fila["periodo"] if fila["periodo"] is not None else "no se cierra"
        print(
            f"{fila['etiqueta']:<28} | {fila['a']:>10} | {fila['c']:>10} | "
            f"{fila['m']:>10} | {'sí' if fila['hull_dobell'] else 'no':>11} | {periodo!s:>10}"
        )


def imprimir_comparacion(semilla: int, filas: list[dict], coinciden: int, total: int) -> None:
    print(f"\nPython vs Java (semilla={semilla})")
    print(f"{'n':>4} | {'X Python':>12} | {'X Java':>12} | {'U(n)':>10} | Igual")
    print("-" * 56)
    for f in filas:
        igual = "sí" if f["python"] == f["java"] else "NO"
        print(f"{f['n']:>4} | {f['python']:>12} | {f['java']:>12} | {f['u']:>10.8f} | {igual}")
    print(f"Coinciden {coinciden} de {total} valores.")

"""Práctica 08: variables aleatorias por Transformada Inversa.

Uso: python main.py [--semilla 42] [--mostrar]
"""

import argparse
from pathlib import Path

import matplotlib


def main() -> None:
    parser = argparse.ArgumentParser(description="Transformada Inversa exponencial")
    parser.add_argument("--semilla", type=int, default=42, help="semilla del generador (42)")
    parser.add_argument("--mostrar", action="store_true", help="abrir las gráficas en ventanas")
    args = parser.parse_args()

    if not args.mostrar:
        matplotlib.use("Agg")  # debe fijarse antes de importar las gráficas
    from controlador.controlador import ejecutar

    ejecutar(Path(__file__).resolve().parent / "resultados", args.semilla, args.mostrar)


if __name__ == "__main__":
    main()

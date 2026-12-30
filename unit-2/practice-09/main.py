"""Práctica 09: aceptación-rechazo de Von Neumann. Uso: python main.py"""

from pathlib import Path

from controlador.controlador import ejecutar

if __name__ == "__main__":
    ejecutar(Path(__file__).resolve().parent / "resultados")

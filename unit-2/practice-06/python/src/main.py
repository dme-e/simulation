"""Práctica 06. Uso, desde unit-2/practice-06/python: python -m src.main"""

from pathlib import Path

from src.controlador.controlador import ejecutar

if __name__ == "__main__":
    ejecutar(Path(__file__).resolve().parents[2] / "resultados")

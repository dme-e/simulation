"""Lectura y escritura de los CSV compartidos entre Python y Java."""

import csv

COLUMNAS = ("configuracion", "n", "chi2", "p_chi2", "d", "p_ks", "tiempo")


def guardar_numeros(numeros, ruta):
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo, lineterminator="\n")
        escritor.writerow(["indice", "u"])
        escritor.writerows(enumerate(numeros, start=1))


def guardar_resumen(filas, ruta):
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, COLUMNAS, lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(filas)


def leer_resumen(ruta):
    with ruta.open(encoding="utf-8") as archivo:
        return [
            {k: v if k == "configuracion" else int(v) if k == "n" else float(v)
             for k, v in fila.items()}
            for fila in csv.DictReader(archivo)
        ]

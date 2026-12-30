"""Tablas en la terminal y en CSV."""

import csv


def mostrar_eficiencias(titulo, resultados):
    print(f"\n=== {titulo} ===")
    print(f"{'Objetivo':<12} {'Propuesta':<10} {'M':>4} {'Candidatos':>10} {'Aceptados':>10} "
          f"{'Rechazados':>10} {'Eficiencia':>10} {'Teórica':>8} {'Media exp.':>10} {'Media teó.':>10}")
    for r in resultados:
        p = r.problema
        print(f"{p.nombre:<12} {p.propuesta:<10} {p.m:>4} {r.n:>10} {r.aceptados:>10} "
              f"{r.rechazados:>10} {r.eficiencia:>8.2f} % {p.eficiencia_teorica:>6.2f} % "
              f"{r.aceptados_x.mean():>10.4f} {p.media_teorica:>10.4f}")


def guardar_csv(resultados, ruta):
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo, lineterminator="\n")
        escritor.writerow(["objetivo", "propuesta", "M", "candidatos", "aceptados", "rechazados",
                           "eficiencia", "eficiencia_teorica", "media_experimental", "media_teorica"])
        for r in resultados:
            p = r.problema
            escritor.writerow([p.nombre, p.propuesta, p.m, r.n, r.aceptados, r.rechazados,
                               round(r.eficiencia, 4), round(p.eficiencia_teorica, 4),
                               round(float(r.aceptados_x.mean()), 6), round(p.media_teorica, 6)])

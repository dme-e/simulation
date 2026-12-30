"""Tablas en la terminal."""

from src.modelo.pruebas import decision


def mostrar_detalle(nombre, numeros, chi, ks):
    print(f"\n=== {nombre} (n = {len(numeros)}) ===")
    print("Primeros 10 números:", " ".join(f"{u:.4f}" for u in numeros[:10]))

    print("\nPrueba Chi-cuadrado")
    print("Intervalo    Observada  Esperada")
    k = len(chi.observadas)
    for i, o in enumerate(chi.observadas):
        print(f"[{i / k:.1f}, {(i + 1) / k:.1f})  {o:>9}  {chi.esperada:>8.1f}")
    print(f"χ² = {chi.estadistico:.4f}   gl = {chi.grados_libertad}   "
          f"p = {chi.valor_p:.4f}   -> {decision(chi.valor_p)}")

    print("\nPrueba Kolmogorov-Smirnov")
    print(f"D+ = {ks.d_mas:.6f}   D- = {ks.d_menos:.6f}   D = {ks.estadistico:.6f}   "
          f"p = {ks.valor_p:.4f}   -> {decision(ks.valor_p)}")


def mostrar_resumen(titulo, filas):
    print(f"\n=== {titulo} ===")
    print(f"{'Configuración':<20} {'n':>8} {'χ²':>11} {'p (χ²)':>8} {'D':>9} {'p (KS)':>8} "
          f"{'Tiempo (s)':>11}  Decisión χ² / KS")
    for f in filas:
        print(f"{f['configuracion']:<20} {f['n']:>8} {f['chi2']:>11.4f} {f['p_chi2']:>8.4f} "
              f"{f['d']:>9.6f} {f['p_ks']:>8.4f} {f['tiempo']:>11.6f}  "
              f"{decision(f['p_chi2'])} / {decision(f['p_ks'])}")


def mostrar_comparacion(filas):
    print("\n=== Python vs Java (semilla 12345) ===")
    print(f"{'n':>8} {'χ² Python':>10} {'χ² Java':>10} {'D Python':>10} {'D Java':>10} "
          f"{'t Python (s)':>13} {'t Java (s)':>11}  Igual")
    for py, java in filas:
        igual = abs(py["chi2"] - java["chi2"]) < 1e-9 and abs(py["d"] - java["d"]) < 1e-12
        print(f"{py['n']:>8} {py['chi2']:>10.4f} {java['chi2']:>10.4f} {py['d']:>10.6f} "
              f"{java['d']:>10.6f} {py['tiempo']:>13.6f} {java['tiempo']:>11.6f}  "
              f"{'sí' if igual else 'NO'}")

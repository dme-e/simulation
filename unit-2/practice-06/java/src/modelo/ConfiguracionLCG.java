package modelo;

import java.util.List;

/** Parámetros del generador X(n+1) = (a * X(n) + c) mod m. Las mismas configuraciones que en Python. */
public record ConfiguracionLCG(String nombre, long a, long c, long m, long semilla) {

    public static final List<ConfiguracionLCG> CONFIGURACIONES = List.of(
            new ConfiguracionLCG("Guía, semilla 12345", 1664525L, 1013904223L, 1L << 32, 12345L),
            new ConfiguracionLCG("Guía, semilla 2026", 1664525L, 1013904223L, 1L << 32, 2026L),
            new ConfiguracionLCG("RANDU", 65539L, 0L, 1L << 31, 12345L),
            new ConfiguracionLCG("Período 64", 5L, 0L, 256L, 1L),
            new ConfiguracionLCG("Período 4", 5L, 0L, 16L, 1L));

    public double[] generar(int cantidad) {
        double[] numeros = new double[cantidad];
        long x = semilla;
        for (int i = 0; i < cantidad; i++) {
            x = (a * x + c) % m;
            numeros[i] = (double) x / m;
        }
        return numeros;
    }
}

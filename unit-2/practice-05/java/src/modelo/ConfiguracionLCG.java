package modelo;

/** Parámetros validados del generador: X(n+1) = (a * X(n) + c) mod m. */
public record ConfiguracionLCG(long a, long c, long m, long semilla) {

    public static final long MAX_MODULO = 1L << 32;

    public ConfiguracionLCG {
        if (m < 1 || m > MAX_MODULO) {
            throw new IllegalArgumentException("El módulo debe estar en [1, 2^32]");
        }
        if (semilla < 0 || semilla >= m) {
            throw new IllegalArgumentException("La semilla debe estar en [0, m)");
        }
        if (a < 0 || a >= MAX_MODULO || c < 0 || c >= MAX_MODULO) {
            throw new IllegalArgumentException("a y c deben estar en [0, 2^32)");
        }
    }
}

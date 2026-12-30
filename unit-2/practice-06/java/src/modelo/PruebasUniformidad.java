package modelo;

import java.util.Arrays;

/** Pruebas Chi-cuadrado y Kolmogorov-Smirnov programadas sin librerías externas. */
public final class PruebasUniformidad {

    public static final double ALFA = 0.05;

    private PruebasUniformidad() {
    }

    public static ResultadoChi chiCuadrado(double[] numeros, int k) {
        int[] observadas = new int[k];
        for (double u : numeros) {
            observadas[Math.min((int) (u * k), k - 1)]++;
        }
        double esperada = (double) numeros.length / k;
        double chi2 = 0;
        for (int o : observadas) {
            chi2 += (o - esperada) * (o - esperada) / esperada;
        }
        int gl = k - 1;
        return new ResultadoChi(observadas, esperada, chi2, gl, valorPChi(chi2, gl));
    }

    public static ResultadoKS kolmogorovSmirnov(double[] numeros) {
        double[] orden = numeros.clone();
        Arrays.sort(orden);
        int n = orden.length;
        double dMas = 0;
        double dMenos = 0;
        for (int i = 1; i <= n; i++) {
            dMas = Math.max(dMas, (double) i / n - orden[i - 1]);
            dMenos = Math.max(dMenos, orden[i - 1] - (double) (i - 1) / n);
        }
        double d = Math.max(dMas, dMenos);
        return new ResultadoKS(dMas, dMenos, d, valorPKS(Math.sqrt(n) * d));
    }

    public static String decision(double valorP) {
        return valorP >= ALFA ? "No se rechaza H0" : "Se rechaza H0";
    }

    /** P(X > chi2) = 1 - P(a, x), con la serie de la función gamma incompleta, a = gl/2 y x = chi2/2. */
    static double valorPChi(double chi2, int gl) {
        double a = gl / 2.0;
        double x = chi2 / 2.0;
        if (x > 700) {
            return 0;  // e^-x deja de ser representable y la probabilidad es despreciable
        }
        // termino inicial: x^a * e^-x / Gamma(a + 1)
        double termino = Math.exp(-x);
        for (double j = a; j > 0; j--) {
            termino *= x / j;
        }
        if (gl % 2 != 0) {
            termino *= 1 / Math.sqrt(x * Math.PI);  // Gamma(1/2) = raíz de pi
        }
        double suma = 0;
        for (int i = 1; termino > 1e-17 || i < x; i++) {
            suma += termino;
            termino *= x / (a + i);
        }
        return Math.max(0, Math.min(1, 1 - suma));
    }

    /** Serie de Kolmogorov: 2 * suma de (-1)^(j-1) * e^(-2 j² z²). */
    static double valorPKS(double z) {
        if (z < 0.2) {
            return 1;
        }
        double suma = 0;
        for (int j = 1; j <= 100; j++) {
            suma += (j % 2 == 1 ? 1 : -1) * Math.exp(-2.0 * j * j * z * z);
        }
        return Math.max(0, Math.min(1, 2 * suma));
    }
}

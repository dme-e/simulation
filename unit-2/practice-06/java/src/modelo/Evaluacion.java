package modelo;

/** Resultado de generar n números con una configuración y aplicarles las dos pruebas. */
public record Evaluacion(String configuracion, double[] numeros, ResultadoChi chi, ResultadoKS ks, double segundos) {

    public static Evaluacion de(ConfiguracionLCG config, int n) {
        long inicio = System.nanoTime();
        double[] numeros = config.generar(n);
        ResultadoChi chi = PruebasUniformidad.chiCuadrado(numeros, 10);
        ResultadoKS ks = PruebasUniformidad.kolmogorovSmirnov(numeros);
        return new Evaluacion(config.nombre(), numeros, chi, ks, (System.nanoTime() - inicio) / 1e9);
    }
}

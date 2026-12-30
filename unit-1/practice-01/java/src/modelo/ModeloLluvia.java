package modelo;

/** Modelo I = pesoH*H + pesoN*N + pesoT*Tf. Los pesos definen el modelo base o el ajustado. */
public record ModeloLluvia(String nombre, double pesoH, double pesoN, double pesoT) {

    public static final ModeloLluvia BASE = new ModeloLluvia("MODELO BASE", 0.5, 0.3, 0.2);
    public static final ModeloLluvia AJUSTADO = new ModeloLluvia("MODELO AJUSTADO", 0.4, 0.4, 0.2);

    public Resultado calcular(Lectura lectura) {
        double h = lectura.humedad() / 100.0;
        double n = lectura.nubosidad() / 100.0;
        double tf = factorTemperatura(lectura.temperatura());
        double indice = pesoH * h + pesoN * n + pesoT * tf;
        return new Resultado(lectura.hora(), h, n, tf, indice, clasificar(indice));
    }

    /** Tabla de la guía: 1.00 hasta 10 °C y baja 0.10 cada 2 °C hasta 0.10 en 28 °C. */
    static double factorTemperatura(double temperatura) {
        double[] factores = {1.00, 0.90, 0.80, 0.70, 0.60, 0.50, 0.40, 0.30, 0.20, 0.10};
        int fila = (int) Math.floor((temperatura - 10) / 2);
        return factores[Math.max(0, Math.min(fila, factores.length - 1))];
    }

    static String clasificar(double indice) {
        if (indice >= 0.75) return "Lluvia";
        if (indice >= 0.60) return "Lluvia probable";
        if (indice >= 0.40) return "Baja posibilidad";
        return "Sin lluvia";
    }
}

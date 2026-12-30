package modelo;

/** Lectura atmosférica de una hora: humedad y nubosidad en %, temperatura en °C. */
public record Lectura(String hora, double humedad, double nubosidad, double temperatura) {

    public Lectura {
        if (humedad < 0 || humedad > 100 || nubosidad < 0 || nubosidad > 100) {
            throw new IllegalArgumentException("La humedad y la nubosidad deben estar entre 0 y 100");
        }
    }
}

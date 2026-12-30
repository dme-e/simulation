import controlador.SimulacionControlador;
import java.io.IOException;
import modelo.ConfiguracionSIR;

public class Main {
    // Uso: java -cp build Main [gamma]. Sin argumento usa el valor de la guía (0.10).
    // Inicia el programa y comunica parámetros inválidos o errores de escritura.
    public static void main(String[] args) {
        try {
            ConfiguracionSIR config = ConfiguracionSIR.POR_DEFECTO;
            if (args.length > 0) {
                config = new ConfiguracionSIR(config.poblacion(), config.infectadosIniciales(),
                        config.beta(), Double.parseDouble(args[0]),
                        config.tiempoSimulacion(), config.semilla());
            }
            new SimulacionControlador(config).ejecutar();
        } catch (IllegalArgumentException e) {
            System.err.println("Parámetros inválidos: " + e.getMessage());
            System.exit(1);
        } catch (IOException e) {
            System.err.println("No se pudo guardar el CSV: " + e.getMessage());
            System.exit(1);
        }
    }
}

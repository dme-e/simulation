package controlador;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.stream.IntStream;
import modelo.ConfiguracionLCG;
import modelo.Evaluacion;
import vista.ExportadorCsv;
import vista.VistaConsola;

/** Coordina el generador, las pruebas y las vistas. */
public class PruebasControlador {

    private static final int CANTIDAD = 10_000;

    private final VistaConsola vista = new VistaConsola();
    private final ExportadorCsv exportador = new ExportadorCsv();

    public void ejecutar(Path carpeta) throws IOException {
        Files.createDirectories(carpeta);
        ConfiguracionLCG principal = ConfiguracionLCG.CONFIGURACIONES.get(0);

        Evaluacion detalle = Evaluacion.de(principal, CANTIDAD);
        vista.mostrarDetalle(detalle);
        exportador.guardarNumeros(detalle.numeros(), carpeta.resolve("numeros_java.csv"));

        List<Evaluacion> configuraciones = ConfiguracionLCG.CONFIGURACIONES.stream()
                .map(c -> Evaluacion.de(c, CANTIDAD)).toList();
        vista.mostrarResumen("Comparación de configuraciones", configuraciones);
        exportador.guardarResumen(configuraciones, carpeta.resolve("configuraciones_java.csv"));

        List<Evaluacion> tamanos = IntStream.of(1_000, 10_000, 100_000, 1_000_000)
                .mapToObj(n -> Evaluacion.de(principal, n)).toList();
        vista.mostrarResumen("Efecto del tamaño de muestra", tamanos);
        exportador.guardarResumen(tamanos, carpeta.resolve("tamanos_java.csv"));
        System.out.println("\nCSV guardados en: " + carpeta);
    }
}

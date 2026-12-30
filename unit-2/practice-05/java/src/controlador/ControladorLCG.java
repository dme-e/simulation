package controlador;

import java.io.IOException;
import java.nio.file.Path;
import java.util.List;
import modelo.ConfiguracionLCG;
import modelo.GeneradorLCG;
import modelo.ValorLCG;
import vista.ExportadorCsv;
import vista.VistaConsola;

/** Genera la secuencia de cada semilla, la muestra y la exporta. */
public class ControladorLCG {

    private static final long A = 1664525L;
    private static final long C = 1013904223L;
    private static final long M = 1L << 32;
    private static final int CANTIDAD = 10_000;

    private final VistaConsola vista = new VistaConsola();
    private final ExportadorCsv exportador = new ExportadorCsv();

    public void ejecutar(long[] semillas) throws IOException {
        for (long semilla : semillas) {
            GeneradorLCG generador = new GeneradorLCG(new ConfiguracionLCG(A, C, M, semilla));
            List<ValorLCG> valores = generador.generar(CANTIDAD);
            vista.mostrar(semilla, valores, 20);

            Path ruta = Path.of("resultados", "secuencia_java_semilla" + semilla + ".csv");
            exportador.guardar(valores, ruta);
            System.out.println("CSV guardado en: " + ruta);
        }
    }
}

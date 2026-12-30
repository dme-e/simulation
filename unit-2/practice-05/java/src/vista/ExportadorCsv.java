package vista;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import modelo.ValorLCG;

/** Guarda la secuencia con el mismo formato que usa Python: indice,x,u. */
public class ExportadorCsv {

    public void guardar(List<ValorLCG> valores, Path ruta) throws IOException {
        Files.createDirectories(ruta.getParent());
        try (PrintWriter salida = new PrintWriter(Files.newBufferedWriter(ruta))) {
            salida.println("indice,x,u");
            for (ValorLCG v : valores) {
                salida.println(v.indice() + "," + v.x() + "," + v.u());
            }
        }
    }
}

package vista;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import modelo.Evaluacion;

public class ExportadorCsv {

    public void guardarNumeros(double[] numeros, Path ruta) throws IOException {
        try (PrintWriter salida = new PrintWriter(Files.newBufferedWriter(ruta))) {
            salida.println("indice,u");
            for (int i = 0; i < numeros.length; i++) {
                salida.println((i + 1) + "," + numeros[i]);
            }
        }
    }

    public void guardarResumen(List<Evaluacion> evaluaciones, Path ruta) throws IOException {
        try (PrintWriter salida = new PrintWriter(Files.newBufferedWriter(ruta))) {
            salida.println("configuracion,n,chi2,p_chi2,d,p_ks,tiempo");
            for (Evaluacion e : evaluaciones) {
                salida.println("\"" + e.configuracion() + "\"," + e.numeros().length + ","
                        + e.chi().estadistico() + "," + e.chi().valorP() + ","
                        + e.ks().estadistico() + "," + e.ks().valorP() + "," + e.segundos());
            }
        }
    }
}

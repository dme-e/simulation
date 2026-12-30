import controlador.PruebasControlador;
import java.io.IOException;
import java.nio.file.Path;

/** Uso, desde la carpeta practice-06: java -cp java/build Main */
public class Main {
    public static void main(String[] args) throws IOException {
        new PruebasControlador().ejecutar(Path.of("resultados"));
    }
}

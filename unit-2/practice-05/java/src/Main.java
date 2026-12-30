import controlador.ControladorLCG;
import java.io.IOException;

/** Uso, desde la carpeta practice-05: java -cp java/build Main */
public class Main {
    public static void main(String[] args) throws IOException {
        new ControladorLCG().ejecutar(new long[] {12345L, 2026L});
    }
}

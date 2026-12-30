package vista;

import java.util.List;
import java.util.Locale;
import modelo.Resultado;

/** Muestra la tabla de resultados en la terminal. */
public class VistaConsola {

    public void mostrar(String titulo, List<Resultado> resultados) {
        System.out.println(titulo);
        System.out.println("Hora  |  H   |  N   |  Tf  |   I   | Estado");
        System.out.println("-".repeat(54));
        for (Resultado r : resultados) {
            System.out.printf(Locale.US, "%s | %.2f | %.2f | %.2f | %.3f | %s%n",
                    r.hora(), r.h(), r.n(), r.tf(), r.indice(), r.estado());
        }
        System.out.println();
    }
}

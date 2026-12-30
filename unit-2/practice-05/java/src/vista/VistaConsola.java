package vista;

import java.util.List;
import java.util.Locale;
import modelo.ValorLCG;

/** Muestra los primeros valores de la secuencia. */
public class VistaConsola {

    public void mostrar(long semilla, List<ValorLCG> valores, int cantidad) {
        System.out.printf("%nSecuencia Java (semilla=%d, n=%d)%n", semilla, valores.size());
        System.out.printf("%4s | %12s | %12s%n", "n", "X(n)", "U(n)");
        System.out.println("-".repeat(36));
        for (ValorLCG v : valores.subList(0, Math.min(cantidad, valores.size()))) {
            System.out.printf(Locale.US, "%4d | %12d | %12.8f%n", v.indice(), v.x(), v.u());
        }
    }
}

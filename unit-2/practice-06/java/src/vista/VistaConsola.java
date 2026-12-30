package vista;

import static modelo.PruebasUniformidad.decision;

import java.util.List;
import java.util.Locale;
import modelo.Evaluacion;
import modelo.ResultadoChi;
import modelo.ResultadoKS;

public class VistaConsola {

    public void mostrarDetalle(Evaluacion e) {
        ResultadoChi chi = e.chi();
        ResultadoKS ks = e.ks();
        System.out.printf("%n=== %s (n = %d) ===%n", e.configuracion(), e.numeros().length);
        System.out.println("Intervalo    Observada  Esperada");
        int k = chi.observadas().length;
        for (int i = 0; i < k; i++) {
            System.out.printf(Locale.US, "[%.1f, %.1f)  %9d  %8.1f%n",
                    (double) i / k, (i + 1.0) / k, chi.observadas()[i], chi.esperada());
        }
        System.out.printf(Locale.US, "χ² = %.4f   gl = %d   p = %.4f   -> %s%n",
                chi.estadistico(), chi.gradosLibertad(), chi.valorP(), decision(chi.valorP()));
        System.out.printf(Locale.US, "D+ = %.6f   D- = %.6f   D = %.6f   p = %.4f   -> %s%n",
                ks.dMas(), ks.dMenos(), ks.estadistico(), ks.valorP(), decision(ks.valorP()));
    }

    public void mostrarResumen(String titulo, List<Evaluacion> evaluaciones) {
        System.out.printf("%n=== %s ===%n", titulo);
        System.out.printf("%-20s %8s %11s %8s %9s %8s %11s  %s%n",
                "Configuración", "n", "χ²", "p (χ²)", "D", "p (KS)", "Tiempo (s)", "Decisión χ² / KS");
        for (Evaluacion e : evaluaciones) {
            System.out.printf(Locale.US, "%-20s %8d %11.4f %8.4f %9.6f %8.4f %11.6f  %s / %s%n",
                    e.configuracion(), e.numeros().length, e.chi().estadistico(), e.chi().valorP(),
                    e.ks().estadistico(), e.ks().valorP(), e.segundos(),
                    decision(e.chi().valorP()), decision(e.ks().valorP()));
        }
    }
}

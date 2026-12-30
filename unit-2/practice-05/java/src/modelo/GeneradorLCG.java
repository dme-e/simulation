package modelo;

import java.util.ArrayList;
import java.util.List;

/** Generador congruencial lineal. */
public class GeneradorLCG {

    private final ConfiguracionLCG config;
    private long estado;
    private int indice = 0;

    public GeneradorLCG(ConfiguracionLCG config) {
        this.config = config;
        this.estado = config.semilla();
    }

    public ValorLCG siguiente() {
        // El producto puede pasar de 2^63, por eso el residuo se calcula sin signo.
        estado = Long.remainderUnsigned(config.a() * estado + config.c(), config.m());
        indice++;
        return new ValorLCG(indice, estado, (double) estado / config.m());
    }

    public List<ValorLCG> generar(int cantidad) {
        List<ValorLCG> valores = new ArrayList<>(cantidad);
        for (int i = 0; i < cantidad; i++) {
            valores.add(siguiente());
        }
        return valores;
    }
}

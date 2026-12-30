package controlador;

import java.util.List;
import modelo.Datos;
import modelo.ModeloLluvia;
import modelo.Resultado;
import vista.VistaConsola;

/** Aplica cada modelo a los datos de la guía y entrega los resultados a la vista. */
public class SimulacionControlador {

    private final VistaConsola vista = new VistaConsola();

    public void ejecutar() {
        for (ModeloLluvia modelo : List.of(ModeloLluvia.BASE, ModeloLluvia.AJUSTADO)) {
            List<Resultado> resultados = Datos.LECTURAS.stream().map(modelo::calcular).toList();
            vista.mostrar(modelo.nombre(), resultados);
        }
    }
}

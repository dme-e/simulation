package modelo;

import java.util.List;

/** Datos horarios de la guía. */
public final class Datos {

    public static final List<Lectura> LECTURAS = List.of(
            new Lectura("06:00", 65, 40, 14),
            new Lectura("08:00", 70, 50, 16),
            new Lectura("10:00", 68, 45, 18),
            new Lectura("12:00", 60, 30, 22),
            new Lectura("14:00", 75, 70, 20),
            new Lectura("16:00", 85, 85, 18),
            new Lectura("18:00", 92, 95, 16),
            new Lectura("20:00", 88, 90, 17),
            new Lectura("22:00", 80, 75, 15));

    private Datos() {
    }
}

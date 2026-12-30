package modelo;

public record ResultadoChi(int[] observadas, double esperada, double estadistico, int gradosLibertad, double valorP) {
}

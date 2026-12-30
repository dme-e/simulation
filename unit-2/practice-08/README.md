# Práctica 08: Transformada Inversa

**Informe:** [APE_08_DOMENICA_ROJAS.pdf](APE_08_DOMENICA_ROJAS.pdf)

Genera variables aleatorias exponenciales a partir de números uniformes y las compara con la distribución teórica. Está programado en **Python**.

## Modelo

Si `U` es uniforme en (0, 1), entonces `X = F⁻¹(U)` sigue la distribución `F`. Para la exponencial:

```text
F(x) = 1 − e^(−λx)     →     X = −ln(1 − U) / λ
```

La media teórica es `1/λ` y la varianza `1/λ²`.

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-2/practice-08`:

```bash
python main.py                  # resultados en consola y archivos en resultados/
python main.py --semilla 123    # otra semilla
python main.py --mostrar        # abre las gráficas en ventanas
python -m pytest                # pruebas
```

## Estructura

```text
practice-08/
├── main.py
├── modelo/          uniformes, transformada inversa y estadísticas
├── vista/           consola y gráficas
├── controlador/     ejecuta las cinco actividades
├── tests/
├── docs/            preguntas de control con más detalle
└── resultados/      CSV y gráficas
```

## Resultados (N = 10 000, semilla 42)

| λ | Media teórica | Media experimental | Varianza teórica | Varianza experimental |
|---|---|---|---|---|
| 0.5 | 2.00 | 1.9877 | 4.00 | 4.0647 |
| 1.0 | 1.00 | 0.9939 | 1.00 | 1.0162 |
| 2.0 | 0.50 | 0.4969 | 0.25 | 0.2540 |

![Exponencial](resultados/histograma_exponencial.png)

![Comparación de λ](resultados/comparacion_lambda.png)

El error es de 0.61 % en la media y 1.62 % en la varianza. Es igual para los tres λ porque se usa la misma muestra uniforme. Al aumentar λ, los valores se concentran cerca de cero.

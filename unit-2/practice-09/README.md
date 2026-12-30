# Práctica 09: Aceptación-rechazo de Von Neumann

**Informe:** [APE_09_DOMENICA_ROJAS.pdf](APE_09_DOMENICA_ROJAS.pdf)

Genera muestras de una distribución objetivo aceptando o rechazando candidatos de otra más sencilla, y mide la eficiencia del método. Está programado en **Python**.

## Modelo

Se genera un candidato `X` con la propuesta `g` y un número uniforme `U`. Se acepta `X` si:

```text
U ≤ f(X) / (M·g(X))
```

`M` es una constante que cumple `f(x) ≤ M·g(x)`. La eficiencia teórica es `100/M` %.

| Objetivo | Propuesta | M | Eficiencia teórica |
|---|---|---|---|
| `f(x) = 2x` | `g(x) = 1` | 2 | 50.00 % |
| `f(x) = 3x²` | `g(x) = 1` | 3 | 33.33 % |
| `f(x) = 3x²` | `g(x) = 2x` | 1.5 | 66.67 % |

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-2/practice-09`:

```bash
python main.py          # tablas en consola y archivos en resultados/
python -m pytest        # pruebas
```

La semilla y los tamaños se cambian en `controlador/controlador.py`.

## Estructura

```text
practice-09/
├── main.py
├── modelo/          distribuciones y algoritmo
├── vista/           tablas, CSV y gráficas
├── controlador/     ejecuta las simulaciones
├── tests/
└── resultados/      CSV y gráficas
```

## Resultados para f(x) = 2x (semilla 42)

| Candidatos | Aceptados | Rechazados | Eficiencia |
|---|---|---|---|
| 1 000 | 503 | 497 | 50.30 % |
| 5 000 | 2446 | 2554 | 48.92 % |
| 10 000 | 4979 | 5021 | 49.79 % |

![f(x) = 2x](resultados/lineal_2x.png)

Con 10 000 candidatos, `f(x) = 3x²` da 33.07 % con la propuesta uniforme y 66.90 % con `g(x) = 2x`: una propuesta más parecida al objetivo desperdicia menos candidatos.

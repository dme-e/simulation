# Práctica 10: Distribuciones de probabilidad

**Informe:** [APE_10_DOMENICA_ROJAS.pdf](APE_10_DOMENICA_ROJAS.pdf)  
**Trabajo grupal:** [Jaimewww/ape10-simulacion](https://github.com/Jaimewww/ape10-simulacion)

Genera 10 000 muestras de nueve distribuciones, compara sus medidas con las teóricas y crea un gráfico de cada una. Está programado en **Python**.

## Distribuciones

| Distribución | Parámetros | Método |
|---|---|---|
| Uniforme | [0, 1) | Directo |
| Beta | α = 2, β = 3 | Aceptación-rechazo, M = 2 |
| Triangular | mín 0, moda 0.5, máx 1 | Aceptación-rechazo, M = 2 |
| Exponencial | escala 2 | Directo |
| Erlang | forma 3, escala 2 | Suma de tres exponenciales |
| Gamma | forma 2.5, escala 2 | Directo |
| Poisson | media 4 | Directo |
| Johnson SU | a = 1, b = 2 | Transformación de una normal |
| Normal | media 0, desviación 1 | Directo |

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-2/practice-10`:

```bash
python main.py                # tabla, resultados.csv y nueve gráficos
python -m unittest discover   # pruebas
```

La semilla (12345) y el tamaño de muestra están en `modelo/__init__.py`.

## Estructura

```text
practice-10/
├── main.py
├── modelo/          muestreo de cada distribución y tabla comparativa
├── vista/           tabla en consola y gráficos
├── controlador/     genera las muestras y las entrega a la tabla y los gráficos
├── tests/
├── docs/            explicación de cada módulo
├── graficos/        un gráfico por distribución
└── resultados.csv
```

## Resultados

| Distribución | Media teórica | Media exp. | Varianza teórica | Varianza exp. |
|---|---|---|---|---|
| Uniforme | 0.5000 | 0.4959 | 0.0833 | 0.0820 |
| Beta | 0.4000 | 0.3981 | 0.0400 | 0.0391 |
| Triangular | 0.5000 | 0.4963 | 0.0417 | 0.0430 |
| Exponencial | 2.0000 | 1.9894 | 4.0000 | 3.9675 |
| Erlang | 6.0000 | 5.9722 | 12.0000 | 12.1284 |
| Gamma | 5.0000 | 4.9894 | 10.0000 | 9.6958 |
| Poisson | 4.0000 | 4.0129 | 4.0000 | 3.9611 |
| Johnson SU | −0.5905 | −0.5848 | 0.4234 | 0.4102 |
| Normal | 0.0000 | −0.0066 | 1.0000 | 1.0136 |

La tasa de aceptación fue 49.47 % en Beta y 49.20 % en Triangular, frente al 50 % teórico.

![Beta](graficos/02.png)

## Autoría

El código se desarrolló en grupo en el repositorio enlazado arriba; su historial muestra el aporte de cada integrante. Esta copia conserva los cálculos y reorganiza las carpetas en modelo, vista y controlador. El informe describe la organización original.

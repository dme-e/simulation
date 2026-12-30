# Práctica 03: Simulación de una cola M/M/1 con SimPy

**Informe:** [APE_03_DOMENICA_ROJAS.pdf](APE_03_DOMENICA_ROJAS.pdf)  
**Integrantes del grupo:** Jaime Landazuri, Richard Chamba, Cael Soto y Domenica Rojas

Simula una fila con un solo servidor, como una caja con una cajera, y compara los resultados con los valores teóricos. Está programado en **Python** con SimPy.

## Modelo

Los clientes llegan al azar a una tasa `λ`, el servidor atiende a una tasa `μ` y se respeta el orden de llegada. Para que la cola no crezca sin límite debe cumplirse `λ < μ`.

| Medida | Significado | Fórmula |
|---|---|---|
| ρ | Utilización del servidor | `λ / μ` |
| L | Clientes en el sistema | `λ / (μ − λ)` |
| Lq | Clientes en la cola | `λ² / (μ(μ − λ))` |
| W | Tiempo en el sistema | `1 / (μ − λ)` |
| Wq | Tiempo de espera en la cola | `λ / (μ(μ − λ))` |

> El texto de la guía dice `ρ = μ / λ`, pero su pseudocódigo y la condición `λ < μ` corresponden a `ρ = λ / μ`, que es lo que usa el programa.

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-1/practice-03`:

```bash
python main.py
```

Muestra dos tablas y abre tres gráficas, una por una: hay que cerrar cada ventana para ver la siguiente. Para ejecutarlo sin ventanas:

```bash
MPLBACKEND=Agg python main.py
```

En ambos casos las imágenes se guardan en `graficas/`.

## Configuración

- **Escenarios** (`λ` y `μ`): `modelo/escenarios.py`.
- **Tiempo simulado (5000), repeticiones (10) y semilla (42):** inicio de `controlador/controlador.py`.

Si en un escenario `λ ≥ μ`, el programa avisa que no es estable y pasa al siguiente.

## Estructura

```text
practice-03/
├── main.py
├── modelo/          escenarios, fórmulas teóricas y simulación con SimPy
├── vista/           tablas y gráficas
├── controlador/     simula cada escenario y une modelo y vista
└── graficas/        imágenes generadas
```

## Resultados

| Escenario | λ | μ | Wq teórico | Wq simulado | Lq teórico | Lq simulado |
|---|---|---|---|---|---|---|
| 1. Estable | 2.0 | 3.0 | 0.667 | 0.669 | 1.333 | 1.335 |
| 2. Mayor utilización | 2.5 | 3.0 | 1.667 | 1.814 | 4.167 | 4.550 |
| 3. Cerca de saturación | 2.9 | 3.0 | 9.667 | 8.573 | 28.033 | 24.800 |

![Teoría y simulación](graficas/teoria_vs_simulacion.png)

La diferencia con la teoría aumenta cuando `λ` se acerca a `μ`, porque el sistema se vuelve más variable y tarda más en estabilizarse.

## Uso de IA

Se usó IA como apoyo para mejorar la redacción del informe y para redactar este README. No se usó para escribir el código ni para ejecutar la simulación.

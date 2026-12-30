# Práctica 01: Modelo matemático de predicción de lluvia

**Informe:** [APE_01_DOMENICA_ROJAS.pdf](APE_01_DOMENICA_ROJAS.pdf)

Calcula un índice de lluvia para nueve horas del día a partir de la humedad, la nubosidad y la temperatura, y lo traduce a un estado. Está programado en **Python** y en **Java**.

## Modelo

```text
I = 0.5·H + 0.3·N + 0.2·Tf      modelo base (guía)
I = 0.4·H + 0.4·N + 0.2·Tf      modelo ajustado
```

`H` y `N` son la humedad y la nubosidad divididas para 100. `Tf` es el factor de temperatura de la guía: 1.00 hasta 10 °C y baja 0.10 cada 2 °C, hasta 0.10 desde 28 °C.

| Índice | Estado |
|---|---|
| I < 0.40 | Sin lluvia |
| 0.40 ≤ I < 0.60 | Baja posibilidad |
| 0.60 ≤ I < 0.75 | Lluvia probable |
| I ≥ 0.75 | Lluvia |

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Los comandos se ejecutan desde `unit-1/practice-01`.

**Python** (muestra las tablas y guarda las gráficas en `output/`):

```bash
python -m src.main
```

**Java** (muestra las mismas tablas):

```bash
javac -encoding UTF-8 -d java/build $(find java/src -name "*.java")
java -cp java/build Main
```

**Pruebas:**

```bash
python -m pytest
```

## Estructura

```text
practice-01/
├── src/                  Python
│   ├── model/            datos, fórmula, factor de temperatura y clasificación
│   ├── view/             gráficas
│   ├── controller/       aplica el modelo a cada hora
│   └── main.py
├── java/src/             Java: modelo, vista, controlador y Main
├── tests/                pruebas del modelo en Python
└── output/               gráficas generadas
```

## Resultados

| Hora | Índice base | Estado | Índice ajustado | Estado |
|---|---|---|---|---|
| 06:00 | 0.605 | Lluvia probable | 0.580 | Baja posibilidad |
| 08:00 | 0.640 | Lluvia probable | 0.620 | Lluvia probable |
| 10:00 | 0.595 | Baja posibilidad | 0.572 | Baja posibilidad |
| 12:00 | 0.470 | Baja posibilidad | 0.440 | Baja posibilidad |
| 14:00 | 0.685 | Lluvia probable | 0.680 | Lluvia probable |
| 16:00 | 0.800 | Lluvia | 0.800 | Lluvia |
| 18:00 | 0.885 | Lluvia | 0.888 | Lluvia |
| 20:00 | 0.850 | Lluvia | 0.852 | Lluvia |
| 22:00 | 0.785 | Lluvia | 0.780 | Lluvia |

![Modelo base](output/rain_index_base.png)

Ambos modelos indican lluvia desde las 16:00. El ajuste solo cambia el estado de las 06:00. Las preguntas de control están en el informe.

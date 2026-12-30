# Práctica 07: Estimación de π con Monte Carlo

**Informe:** [APE_07_DOMENICA_ROJAS.pdf](APE_07_DOMENICA_ROJAS.pdf)

Estima el valor de π con puntos aleatorios y estudia cómo cambia el error según la cantidad de puntos. Está programado en **Python** y en **Java**.

## Modelo

Se generan `N` puntos uniformes en el cuadrado [−1, 1] × [−1, 1] y se cuentan los que caen dentro del círculo de radio 1 (`x² + y² ≤ 1`):

```text
π ≈ 4 · Nc / N
```

Python incluye una réplica del generador `java.util.Random`. Con la misma semilla (2026), ambos programas generan los mismos puntos.

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-2/practice-07`:

```bash
# Java
cd java
javac -encoding UTF-8 -d build $(find src -name "*.java")
java -cp build Main

# Python
cd ../python
python -m src.main --grafico ../resultados/error_vs_n.png
python -m pytest        # pruebas

# Tabla comparativa de ambos lenguajes
cd ..
python scripts/comparar_resultados.py
```

Los dos programas aceptan `--tamanos 1000 10000` y `--semilla 2026`.

## Estructura

```text
practice-07/
├── python/
│   ├── src/        modelo.py, vista.py, controlador.py y main.py
│   └── tests/
├── java/src/       modelo, vista, controlador, verificacion y Main
├── scripts/        une los resultados de Python y Java
└── resultados/     CSV, tabla comparativa y gráfica
```

## Resultados

| N | π estimado | Error absoluto | Python (s) | Java (s) |
|---|---|---|---|---|
| 1 000 | 3.088000 | 0.053593 | 0.0007 | 0.00004 |
| 10 000 | 3.141200 | 0.000393 | 0.0075 | 0.0004 |
| 100 000 | 3.134360 | 0.007233 | 0.0746 | 0.0042 |
| 1 000 000 | 3.140140 | 0.001453 | 0.7543 | 0.0395 |

![Error según N](resultados/error_vs_n.png)

Las estimaciones son iguales en ambos lenguajes. Los tiempos son los registrados en el informe y cambian en cada ejecución. El error tiende a bajar al aumentar `N`, pero puede subir en una ejecución concreta, como con 100 000 puntos.

> La rúbrica de la guía menciona un modelo M/M/1 por error; esta práctica trata sobre Monte Carlo.

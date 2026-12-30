# Práctica 05: Generador Congruencial Lineal (LCG)

**Informe:** [APE_05_DOMENICA_ROJAS.pdf](APE_05_DOMENICA_ROJAS.pdf)

Genera números pseudoaleatorios con el método congruencial lineal en **Python** y en **Java**, comprueba que ambas secuencias sean iguales y analiza su período.

## Modelo

```text
X(n+1) = (a·X(n) + c) mod m        U(n) = X(n) / m
```

Parámetros de la guía: `a = 1664525`, `c = 1013904223`, `m = 2^32`, semilla `12345` y 10 000 valores. También se usa la semilla `2026` para comparar.

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-2/practice-05`, primero Java y después Python, porque Python lee los CSV de Java para compararlos:

```bash
javac -encoding UTF-8 -d java/build $(find java/src -name "*.java")
java -cp java/build Main

cd python
python -m src.main
python -m pytest        # pruebas
```

## Estructura

```text
practice-05/
├── python/
│   ├── src/
│   │   ├── modelo/          generador y cálculo del período
│   │   ├── vista/           tablas y gráficas
│   │   ├── controlador/     genera, exporta y compara con Java
│   │   └── main.py
│   └── tests/
├── java/src/                modelo, vista, controlador y Main
└── resultados/              CSV de ambos lenguajes y gráficas
```

## Resultados

| n | X(n) Python | X(n) Java | U(n) |
|---|---|---|---|
| 1 | 87628868 | 87628868 | 0.02040269 |
| 2 | 71072467 | 71072467 | 0.01654785 |
| 3 | 2332836374 | 2332836374 | 0.54315579 |
| 4 | 2726892157 | 2726892157 | 0.63490406 |
| 5 | 3908547000 | 3908547000 | 0.91002951 |

Coinciden los 10 000 valores con las dos semillas. Las primeras 20 observaciones se muestran al ejecutar y están en el informe.

![Secuencia](resultados/secuencia_semilla12345.png)

Los parámetros cumplen las condiciones de Hull-Dobell, así que el período es completo: 4 294 967 296 valores. Con parámetros inadecuados (`a = 5, c = 0, m = 16`) la secuencia se repite cada 4.

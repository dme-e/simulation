# Práctica 06: Pruebas Chi-cuadrado y Kolmogorov-Smirnov

**Informe:** [APE_06_DOMENICA_ROJAS.pdf](APE_06_DOMENICA_ROJAS.pdf)

Comprueba si los números de un generador congruencial lineal siguen una distribución uniforme en [0, 1]. Las dos pruebas están programadas paso a paso en **Python** y en **Java**.

## Modelo

- **H0:** los números siguen U(0, 1). **H1:** no la siguen. Significancia: `α = 0.05`.
- **Chi-cuadrado:** `χ² = Σ (O − E)² / E`, con 10 intervalos y 9 grados de libertad.
- **Kolmogorov-Smirnov:** `D = máx |Fn(x) − x|`, la mayor distancia entre la acumulada empírica y la teórica.
- Si `p ≥ 0.05` no se rechaza H0; si `p < 0.05` se rechaza.

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Desde `unit-2/practice-06`, primero Java y después Python, porque Python lee los resultados de Java para compararlos:

```bash
javac -encoding UTF-8 -d java/build $(find java/src -name "*.java")
java -cp java/build Main

cd python
python -m src.main
python -m pytest        # pruebas
```

## Estructura

```text
practice-06/
├── python/
│   ├── src/
│   │   ├── modelo/          generador y las dos pruebas
│   │   ├── vista/           tablas, CSV y gráficas
│   │   ├── controlador/     coordina los experimentos
│   │   └── main.py
│   └── tests/               compara las pruebas con SciPy
├── java/src/                modelo, vista, controlador y Main
└── resultados/              CSV y gráficas
```

## Resultados con n = 10 000

| Configuración | χ² | p (χ²) | D | p (KS) | Decisión χ² / KS |
|---|---|---|---|---|---|
| Guía, semilla 12345 | 14.16 | 0.1167 | 0.005960 | 0.8695 | No se rechaza / No se rechaza |
| Guía, semilla 2026 | 7.52 | 0.5831 | 0.008520 | 0.4623 | No se rechaza / No se rechaza |
| RANDU | 2.53 | 0.9802 | 0.006231 | 0.8323 | No se rechaza / No se rechaza |
| Período 64 | 59.22 | < 0.0001 | 0.011869 | 0.1195 | Se rechaza / No se rechaza |
| Período 4 | 15000.00 | < 0.0001 | 0.187500 | < 0.0001 | Se rechaza / Se rechaza |

![Chi-cuadrado](resultados/chi_cuadrado.png)

![Kolmogorov-Smirnov](resultados/kolmogorov_smirnov.png)

El generador de la guía es compatible con la distribución uniforme, y Python y Java dan los mismos estadísticos. RANDU pasa las dos pruebas aunque es un mal generador: estas pruebas miden uniformidad, no independencia.

> La tabla de la guía pide «π estimado» y «Error», que son de la práctica de Monte Carlo. Se reemplazaron por los estadísticos de estas pruebas. Los tiempos cambian en cada ejecución.

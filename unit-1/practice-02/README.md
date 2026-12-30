# Práctica 02: Comparación de modelos de crecimiento poblacional

**Informe:** [APE_02_DOMENICA_ROJAS.pdf](APE_02_DOMENICA_ROJAS.pdf)

Simula el crecimiento de una población con cuatro modelos y los compara con los datos de la guía. También muestra cómo influye la tasa `r`. Está programado en **Python**.

## Modelos

| Modelo | Ecuación |
|---|---|
| Determinístico | `P(t) = P0 · e^(r·t)` |
| Discreto | `P(n+1) = P(n) + r·P(n)` |
| Estocástico | `P(n+1) = P(n) + r·P(n) + ruido`, con ruido Normal(0, σ) |
| Continuo (Euler) | `P(t+dt) = P(t) + dt·r·P(t)` |

Parámetros: `P0 = 1000`, `r = 0.15`, `σ = 20`, `dt = 0.1`, 6 períodos y semilla 42. Se cambian en `src/model/config.py`.

## Ejecución

Antes de empezar, activa el entorno e instala las dependencias como indica el [README principal](../../README.md#instalación). Los comandos se ejecutan desde `unit-1/practice-02`.

```bash
python -m src.main     # resultados en consola y gráficas en output/
python -m pytest       # pruebas
```

## Estructura

```text
practice-02/
├── src/
│   ├── model/        configuración, datos y los cuatro modelos
│   ├── view/         gráficas
│   ├── controller/   ejecuta los modelos y las tasas
│   └── main.py
├── tests/
└── output/           gráficas generadas
```

## Resultados

| Modelo | P(6) | Diferencia con el dato (2100) |
|---|---|---|
| Determinístico | 2459.60 | +17.1 % |
| Discreto | 2313.06 | +10.1 % |
| Estocástico | 2378.12 | +13.2 % |
| Continuo (Euler) | 2443.22 | +16.3 % |

![Comparación de modelos](output/comparacion_modelos.png)

Los cuatro modelos superan a los datos porque la tasa `r = 0.15` es algo alta para ellos.

![Influencia de r](output/influencia_r.png)

Con `r < 0` la población decrece, con `r = 0` se mantiene y con `r > 0` crece.

> La guía menciona NetLogo para visualizar. Aquí se usa Matplotlib y no se incluye un modelo de NetLogo.

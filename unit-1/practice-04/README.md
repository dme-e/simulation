# Práctica 04: Modelo epidemiológico SIR en Java y NetLogo

**Informe:** [APE_04_DOMENICA_ROJAS.pdf](APE_04_DOMENICA_ROJAS.pdf)

Simula cómo se propaga una infección en una población de 100 personas. **Java** calcula el modelo y exporta los datos; **NetLogo** los grafica y ejecuta además su propia simulación para compararlas.

## Modelo

Cada persona está en un estado: susceptible (S), infectada (I) o recuperada (R). En cada paso, un infectado contacta al azar a otra persona, la contagia con probabilidad `beta` si es susceptible, y se recupera con probabilidad `gamma`.

| Parámetro | Valor |
|---|---|
| Población | 100 |
| Infectados iniciales | 5 |
| Beta (contagio) | 0.30 |
| Gamma (recuperación) | 0.10 |
| Pasos | 100 |
| Semilla | 42 |

## Requisitos

- JDK 11 o posterior. No necesita Python ni librerías.
- NetLogo 7.0.4 para la parte visual.

## Ejecución en Java

Desde `unit-1/practice-04`:

```bash
javac -encoding UTF-8 --release 11 -d build $(find src -name "*.java")
java -cp build Main
```

Muestra la evolución cada diez pasos y guarda los CSV en `resultados/` y `netlogo/`. Para probar otra tasa de recuperación se escribe al final:

```bash
java -cp build Main 0.40
```

Cada ejecución reemplaza los CSV; `java -cp build Main` restaura los valores de la guía.

**Verificación automática** (población constante, conteos no negativos y estado inicial correcto):

```bash
java -ea -cp build verificacion.VerificacionSIR
```

## Ejecución en NetLogo

1. Ejecuta primero la versión de Java.
2. Abre `netlogo/modelo_sir_netlogo.nlogox` con NetLogo 7.
3. Pulsa **ACTUALIZAR JAVA** para cargar los parámetros y resultados de Java.
4. Pulsa **go** para iniciar la simulación, que se detiene en el paso 100.

Azul es susceptible, rojo es infectado y verde es recuperado. `P0` marca al paciente cero. El control **PAUSA** permite verla más despacio. El movimiento es solo ilustrativo: los contactos se eligen al azar entre toda la población.

## Estructura

```text
practice-04/
├── src/
│   ├── modelo/          persona, configuración y simulación SIR
│   ├── vista/           salida en consola
│   ├── controlador/     coordina la simulación y exporta los CSV
│   ├── verificacion/    comprobaciones automáticas
│   └── Main.java
├── netlogo/             modelo visual y copia de los CSV
├── resultados/          CSV generados por Java
├── reports/             datos y figuras usados en el informe
└── scripts/             script que genera las figuras del informe
```

## Resultados

| Medida (gamma = 0.10) | Java | NetLogo |
|---|---|---|
| Máximo de infectados | 29 | 44 |
| Paso del máximo | 31 | 11 |
| Susceptibles al final | 13 | 8 |
| Recuperados al final | 87 | 92 |

![Comparación de infectados](reports/figures/04_comparacion_infectados.png)

Las curvas no coinciden porque cada herramienta usa su propio generador de números aleatorios. Son resultados de una sola ejecución, no promedios.

> La guía menciona también Python con SimPy. Al grupo le correspondió la versión en Java, por lo que se entregan Java y NetLogo.

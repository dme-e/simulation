# Preguntas de control — Práctica 08: Transformada Inversa

Respuestas a las preguntas de control sobre la generación de variables
aleatorias mediante el método de la Transformada Inversa.

---

## 1. ¿Por qué es necesario generar primero números aleatorios uniformes para aplicar el método de la Transformada Inversa?

Porque el método de la Transformada Inversa parte de una única fuente de
aleatoriedad estandarizada: la distribución uniforme U(0,1). Su fundamento
teórico es el **teorema de la transformada inversa**: si *U* es una variable
aleatoria uniforme en (0,1) y *F* es la función de distribución acumulada de
la distribución deseada, entonces la variable

```text
X = F⁻¹(U)
```

tiene exactamente la distribución *F*. En efecto:

```text
P(X ≤ x) = P(F⁻¹(U) ≤ x) = P(U ≤ F(x)) = F(x)
```

La última igualdad se cumple porque *U* es uniforme: la probabilidad de que
caiga por debajo de cualquier valor *p* ∈ (0,1) es exactamente *p*.

En la práctica, los generadores pseudoaleatorios (como el de NumPy) producen
uniformes de alta calidad, rápidos y reproducibles con semilla. Esa muestra
uniforme es la "materia prima" que luego se transforma para obtener cualquier
otra distribución. Sin ella no habría un punto de partida común y verificable
para la generación.

## 2. ¿Qué relación existe entre la función de distribución acumulada y su función inversa?

La función de distribución acumulada *F(x)* indica la probabilidad de que la
variable sea menor o igual que *x*; es una función creciente que va de 0 a 1.
Su función inversa *F⁻¹(u)* —también llamada función cuantílica— hace el
camino contrario: dado un valor *u* ∈ (0,1), devuelve el valor *x* tal que
*F(x) = u*. Es decir, son operaciones recíprocas:

```text
x = F⁻¹(u)   ⟺   F(x) = u
```

Para la distribución exponencial, se despeja *x* de la acumulada:

```text
F(x) = 1 - e⁻λˣ  = u
    e⁻λˣ = 1 - u
    -λx  = ln(1 - u)
     x   = -ln(1 - u) / λ
```

que es exactamente la fórmula implementada en este proyecto. La uniformidad de
*U* "rellana" el intervalo de probabilidad (0,1) y la inversa lo reparte según
la forma de la distribución deseada.

## 3. ¿Por qué la distribución exponencial presenta una mayor concentración de valores cerca de cero?

Porque su densidad *f(x) = λ·e⁻λˣ* es máxima en *x = 0* (donde vale *λ*) y
decrece exponencialmente a medida que *x* crece. Los intervalos pequeños cerca
de cero son, por tanto, los más probables, y la probabilidad de valores grandes
cae rápidamente:

```text
P(X > x) = e⁻λˣ
```

Esto produce una distribución asimétrica a la derecha: la mayoría de las
esperas son cortas y solo unas pocas son largas. Por ejemplo, con λ = 0.5 la
mediana es ln(2)/λ ≈ 1.39, inferior a la media 1/λ = 2, lo que confirma la
concentración de valores pequeños junto a una cola extendida.

## 4. ¿Qué sucede con la media y la varianza cuando aumenta el parámetro λ?

Ambas disminuyen. La media es 1/λ y la varianza es 1/λ²:

| λ | Media (1/λ) | Varianza (1/λ²) |
|---|---|---|
| 0.5 | 2.00 | 4.00 |
| 1.0 | 1.00 | 1.00 |
| 2.0 | 0.50 | 0.25 |

λ representa la tasa de ocurrencia de los eventos: a mayor λ, más eventos por
unidad de tiempo y, en consecuencia, esperas más cortas y menos dispersas. Si
λ se duplica, la media se reduce a la mitad y la varianza se reduce a la
cuarta parte. La experimentación de esta práctica lo confirma: para λ = 2 las
observaciones se concentran en un rango mucho más estrecho cerca de cero que
para λ = 0.5.

## 5. ¿Por qué existen diferencias entre las medidas estadísticas experimentales y teóricas?

Porque las medidas experimentales son **estimadores** calculados a partir de
una muestra de tamaño finito (N = 10000), mientras que las teóricas son los
parámetros exactos de la distribución poblacional. La variabilidad natural de
cualquier muestra hace que los estimadores oscilen alrededor del valor teórico:
por la ley de los grandes números se acercan a él a medida que crece *N*, pero
coincidir exactamente sería una coincidencia improbable.

Por ejemplo, el error estándar de la media es σ/√N; con N = 10000 es unas 100
veces menor que la desviación típica de un solo dato. En las ejecuciones de
este proyecto los errores porcentuales suelen quedar en el orden del 1 %, algo
totalmente esperable estadísticamente. Estas diferencias no indican un error
del método, sino la variabilidad de muestreo.

## 6. ¿Qué ventajas ofrece el método de la Transformada Inversa frente a la generación directa de variables aleatorias?

- **Generalidad**: funciona para cualquier distribución cuya acumulada tenga
  (o se pueda calcular) inversa, sin diseñar un algoritmo distinto para cada
  caso.
- **Un único origen de aleatoriedad**: todo se deriva de una sola muestra
  uniforme bien estudiada y reproducible con semilla.
- **Corrección exacta**: la muestra transformada sigue teóricamente la
  distribución deseada sin descartar valores (a diferencia de los métodos de
  aceptación-rechazo, que generan y desechan candidatos).
- **Simplicidad y bajo costo**: la transformación es una evaluación de una
  fórmula por dato, como `-ln(1 - U) / λ`.
- **Trazabilidad**: el camino desde el número aleatorio original hasta la
  variable final es explícito, lo que facilita verificar, depurar y explicar
  el procedimiento.

Su limitación es que requiere una inversa manejable: para distribuciones sin
inversa cerrada (por ejemplo, la normal) se prefieren otros métodos.

## 7. ¿En qué situaciones reales podría utilizarse una distribución exponencial para modelar tiempos de espera?

La distribución exponencial modela el tiempo entre eventos independientes que
ocurren a una tasa promedio constante (procesos de Poisson). Ejemplos:

- Tiempo entre llegadas de clientes a un negocio o de peticiones a un servidor
  web.
- Tiempo entre llamadas telefónicas en un centro de atención.
- Tiempo de vida hasta la falla de un componente electrónico con tasa de falla
  constante.
- Tiempo entre desintegraciones radiactivas o entre llegadas de paquetes de
  datos a un router.
- Tiempo de espera para el próximo autobús cuando la frecuencia es alta y las
  llegadas son azarosas.

Por ejemplo, si un servidor recibe peticiones a razón de λ = 2 por minuto, el
tiempo entre peticiones se modela como Exponencial(2) con espera media de
0.5 minutos. La propiedad de no memoria del modelo (el tiempo restante no
depende del ya transcurrido) es válida solo si la tasa es constante y los
eventos son independientes; si la demanda varía con la hora, conviene otro
modelo.

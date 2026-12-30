# Portafolio de Simulación

Prácticas (APE) de la asignatura **Simulación**, quinto ciclo, Carrera de Computación, Universidad Nacional de Loja.

**Estudiante:** Doménica Anahí Rojas Curimilma  
**Docente:** José O. Guamán Q.

## Prácticas

Cada carpeta contiene el código, un README con las instrucciones y el informe en PDF.

| N.º | Tema | Lenguaje | Informe |
|---|---|---|---|
| [01](unit-1/practice-01) | Modelo matemático de predicción de lluvia | Python, Java | [PDF](unit-1/practice-01/APE_01_DOMENICA_ROJAS.pdf) |
| [02](unit-1/practice-02) | Modelos determinístico, discreto, estocástico y continuo | Python | [PDF](unit-1/practice-02/APE_02_DOMENICA_ROJAS.pdf) |
| [03](unit-1/practice-03) | Cola M/M/1 con SimPy | Python | [PDF](unit-1/practice-03/APE_03_DOMENICA_ROJAS.pdf) |
| [04](unit-1/practice-04) | Modelo epidemiológico SIR | Java, NetLogo | [PDF](unit-1/practice-04/APE_04_DOMENICA_ROJAS.pdf) |
| [05](unit-2/practice-05) | Generador Congruencial Lineal | Python, Java | [PDF](unit-2/practice-05/APE_05_DOMENICA_ROJAS.pdf) |
| [06](unit-2/practice-06) | Pruebas Chi-cuadrado y Kolmogorov-Smirnov | Python, Java | [PDF](unit-2/practice-06/APE_06_DOMENICA_ROJAS.pdf) |
| [07](unit-2/practice-07) | Estimación de π con Monte Carlo | Python, Java | [PDF](unit-2/practice-07/APE_07_DOMENICA_ROJAS.pdf) |
| [08](unit-2/practice-08) | Transformada Inversa | Python | [PDF](unit-2/practice-08/APE_08_DOMENICA_ROJAS.pdf) |
| [09](unit-2/practice-09) | Aceptación-rechazo de Von Neumann | Python | [PDF](unit-2/practice-09/APE_09_DOMENICA_ROJAS.pdf) |
| [10](unit-2/practice-10) | Distribuciones de probabilidad | Python | [PDF](unit-2/practice-10/APE_10_DOMENICA_ROJAS.pdf) |

## Instalación

Se necesita Python 3.11 o superior y, para las prácticas con Java, un JDK 21 (la 04 funciona desde el JDK 11). Un solo entorno virtual sirve para todas las prácticas en Python.

```bash
git clone https://github.com/dme-e/simulation.git
cd simulation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows el entorno se activa con `.venv\Scripts\activate`. Los comandos `javac` de los README usan `find`, así que ahí conviene ejecutarlos en Git Bash.

## Ejecución rápida

Con el entorno activado y desde la raíz del repositorio. Los paréntesis hacen que la terminal vuelva a la raíz al terminar.

```bash
(cd unit-1/practice-01 && python -m src.main)
(cd unit-1/practice-02 && python -m src.main)
(cd unit-1/practice-03 && python main.py)
(cd unit-1/practice-04 && javac -encoding UTF-8 -d build $(find src -name "*.java") && java -cp build Main)
(cd unit-2/practice-05/python && python -m src.main)
(cd unit-2/practice-06/python && python -m src.main)
(cd unit-2/practice-07/python && python -m src.main)
(cd unit-2/practice-08 && python main.py)
(cd unit-2/practice-09 && python main.py)
(cd unit-2/practice-10 && python main.py)
```

Las prácticas 01, 05, 06 y 07 tienen también una versión en Java; sus comandos están en el README de cada una.

## Organización del código

Todas las prácticas siguen la arquitectura **modelo-vista-controlador**:

- **Modelo:** datos, fórmulas y simulación.
- **Vista:** tablas, gráficas y archivos de salida.
- **Controlador:** ejecuta el modelo y entrega los resultados a la vista.

Los experimentos usan semillas fijas, por lo que los resultados numéricos se pueden repetir. Solo cambian los tiempos de ejecución.

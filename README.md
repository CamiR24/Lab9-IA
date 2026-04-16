# Laboratorio 9 - Inteligencia Artificial

Este repositorio contiene la implementación en Python de inferencia probabilística sobre una red bayesiana sencilla, basada en el clásico problema de la alarma (Robo, Terremoto, Alarma).

## Contenido del Laboratorio

El laboratorio está dividido en tres scripts principales que construyen el modelo paso a paso:

### 1. `task2_1.py` - Probabilidades Base y Conjunta
Define los parámetros iniciales y las dependencias del modelo.
- Establece el parámetro base marginal `epsilon`.
- **`P_B(b)`**: Probabilidad de robo (Burglary).
- **`P_E(e)`**: Probabilidad de terremoto (Earthquake).
- **`P_A_given_BE(a, b, e)`**: Probabilidad condicional determinista de que la alarma suene si ocurre un robo o un terremoto.
- **`prob_conjunta(b, e, a)`**: Calcula la probabilidad conjunta de los eventos.

### 2. `tasl2_2.py` - Inferencia Marginal
Importa las funciones del script anterior para calcular la probabilidad previa o marginal de que la alarma suene `P(A=1)` y de que no suene `P(A=0)`.
- Suma (o "marginaliza") las probabilidades conjuntas de todas las combinaciones posibles de las otras variables (B y E).

**Para ejecutar:**
```bash
python tasl2_2.py
```

### 3. `task2_3.py` - El Efecto "Explaining Away"
Demuestra un concepto importante en redes bayesianas ("explicar para descartar"). Calcula:
- **P(B=1 | A=1)**: Probabilidad de que el motivo de la alarma sea un robo.
- **P(B=1 | A=1, E=1)**: Probabilidad de robo dado que la alarma sonó, pero **también** sabemos que hubo un terremoto. 

Esto demuestra que al tener evidencia confirmada de otra causa de la alarma (el terremoto), esta "explica" el evento, y la probabilidad de la causa alternativa (el robo) disminuye.

**Para ejecutar:**
```bash
python task2_3.py
```

## Requisitos
- Python 3.x
- No requiere librerías externas.

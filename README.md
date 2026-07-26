# Comparación: Separación de Variables vs Método de Euler

Este proyecto resuelve una ecuación diferencial separable de dos formas y las compara: primero de manera **analítica** (exacta) usando separación de variables, y luego de manera **numérica** aproximando con el **método de Euler**.

## El problema

La ecuación elegida es:

```
dy/dt = t * y ,   con y(0) = 1
```

Es **separable** porque el lado derecho se puede escribir como un producto de una función de `t` por una función de `y`, así que se agrupa cada variable de su lado.

## Solución analítica

Separando variables e integrando:

```
dy/y = t dt
ln|y| = t²/2 + C
y = e^(t²/2)
```

Con la condición inicial `y(0) = 1` sale `C = 0`, así que la solución exacta es:

```
y(t) = e^(t²/2)
```

## Aproximación numérica (Euler)

Se aplica el método de Euler en el intervalo `t ∈ [0, 1]` con paso `h = 0.2`, usando la fórmula:

```
y_{n+1} = y_n + h * f(t_n, y_n)
```

## Resultados

El programa imprime una tabla comparando el valor de Euler contra el exacto en cada paso, junto con el error, y genera una gráfica (`comparacion.png`) con las dos curvas encimadas.

Se observa que Euler queda por debajo de la solución exacta y el error crece conforme avanza el tiempo, lo cual es esperado en este método porque solo usa la pendiente del punto actual para dar el siguiente paso. Con un paso `h` más chico la aproximación mejoraría.

## Cómo correrlo

```
pip install matplotlib
python comparacion_euler.py
```

## Archivos

- `comparacion_euler.py` — código principal
- `comparacion.png` — gráfica generada al correr el script

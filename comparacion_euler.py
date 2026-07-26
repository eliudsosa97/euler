# Comparacion: Solucion analitica (separacion de variables) vs Metodo de Euler
#
# Ecuacion separable elegida:  dy/dt = t * y,  con  y(0) = 1
#
# Es separable porque el lado derecho es un producto de una funcion de t (t)
# por una funcion de y (y), asi que puedo agrupar cada variable de su lado.
#
# Solucion analitica:
#   dy/y = t dt
#   integral de dy/y = integral de t dt
#   ln|y| = t^2 / 2 + C
#   y = e^(t^2 / 2)      (usando y(0) = 1, sale C = 0)
#
# Luego aproximo con Euler en t de [0, 1] con paso h = 0.2

import math
import matplotlib.pyplot as plt

# ---- Datos del problema ----
def f(t, y):
    return t * y          # dy/dt = t*y

y0 = 1.0                  # condicion inicial y(0) = 1
t0, tf = 0.0, 1.0         # intervalo
h = 0.2                   # paso

# ---- Solucion exacta (analitica) ----
def exacta(t):
    return math.exp(t**2 / 2)

# ---- Metodo de Euler ----
t_vals = [t0]
y_vals = [y0]

t, y = t0, y0
while t < tf - 1e-9:
    y = y + h * f(t, y)   # y_{n+1} = y_n + h * f(t_n, y_n)
    t = t + h
    t_vals.append(round(t, 5))
    y_vals.append(y)

# ---- Tabla comparativa ----
print("  t      Euler      Exacta     Error")
for tv, yv in zip(t_vals, y_vals):
    ex = exacta(tv)
    print(f"{tv:4.1f}   {yv:8.5f}  {ex:8.5f}  {abs(yv-ex):7.5f}")

# ---- Grafica ----
t_fino = [t0 + i*0.01 for i in range(int((tf - t0)/0.01) + 1)]
y_fino = [exacta(tv) for tv in t_fino]

plt.figure(figsize=(8, 5))
plt.plot(t_fino, y_fino, 'b-', label='Solucion exacta  y = e^(t^2/2)')
plt.plot(t_vals, y_vals, 'ro--', label='Euler (h = 0.2)')
plt.xlabel('t')
plt.ylabel('y')
plt.title('Separacion de variables vs Metodo de Euler')
plt.legend()
plt.grid(alpha=0.3)
plt.savefig('comparacion.png', dpi=120)
plt.show()
## La tecla que siempre lleva al mismo lugar
Pon la calculadora en radianes. Escribe cualquier número y oprime **cos**. Otra vez. Y otra. Después de unas cuarenta veces verás 0.739085… No importa si empezaste en 5 o en −300. Acabas de recorrer una **órbita** y de llegar a un **punto fijo**: el número que cumple cos x = x.

## Repetir una función
f¹ = f, f² = f∘f, f³ = f∘f∘f. El exponente pequeño aquí indica *repeticiones*, no potencia. Con f(x) = 2x + 1: f²(x) = 2(2x + 1) + 1 = 4x + 3. En cambio, (f(x))² = 4x² + 4x + 1.

## El diagrama de telaraña
Dibuja y = f(x) y la diagonal y = x. Desde x₀ sube a la curva, ve horizontal a la diagonal, sube o baja a la curva… Donde se cruzan curva y diagonal hay un punto fijo.

!fn 0 8 0 8 1 1 x/2+3 x .P,6,6 | f(x) = x/2 + 3 y la diagonal: se cruzan en 6

## ¿Atrae o expulsa?
Prueba cerca del punto fijo:
- f(x) = {x/2} + 3: desde 7 → 6.5 → 6.25. **Atrae**.
- g(x) = 2x − 6: el 6 también es fijo, pero desde 6.1 → 6.2 → 6.4 → 6.8. **Repele**.

La clave es la pendiente en el punto: si |f′| < 1, atrae; si |f′| > 1, repele. Para el coseno, −sen(0.739) ≈ −0.67: atrae y va brincando de un lado al otro.

::: Un medicamento
? Cada 8 horas el cuerpo elimina 60 % y tomas 30 mg. ¿A qué cantidad tiende, justo después de la toma?
xₙ₊₁ = 0.4xₙ + 30.
x = 0.4x + 30 → 0.6x = 30.
= 50 mg, empieces como empieces
:::

Duplicar la primera dosis no cambia el destino, solo el camino (y puede ser peligroso: eso lo decide quien receta).

## Ciclos
f(x) = 1 − x, desde 0.2: 0.8, 0.2, 0.8… período 2. f(x) = x² − 1 desde 0: −1, 0, −1… Un punto tiene período 2 si f(f(x)) = x pero f(x) ≠ x.

## La casa de campaña
T(x) = 2x si x < {1/2}; T(x) = 2 − 2x si x ≥ {1/2}. Su gráfica es una tienda. Desde {2/7}: {4/7}, {6/7}, {2/7}: período 3. Desde 0.2: 0.4, 0.8, 0.4… ¿Y desde 0.2001? Las diferencias se **duplican** en cada paso: en diez pasos, mil veces más grandes.

## Caos no es azar
El modelo logístico xₙ₊₁ = r xₙ(1 − xₙ):
| r | Destino |
| 0.8 | 0: se extingue |
| 2.5 | 0.6: estable |
| 3.2 | oscila entre dos valores |
| 3.5 | entre cuatro |
| 4 | caos |

La regla no tiene nada aleatorio, y aun así no puedes predecir lejos, porque nunca conoces x₀ con infinitas cifras. Por esta sensibilidad, dos calculadoras que redondean distinto dan resultados distintos después de unas cincuenta iteraciones con r = 4. **Ninguna** tiene la razón.

## Laboratorio de iteraciones
En una hoja de cálculo pongan r y x₀ en dos celdas y calculen 100 iteraciones con su gráfica. Exploren r de 2.8 a 4 en pasos de 0.1: anoten el comportamiento. Busquen con más detalle el valor en que el período pasa de 1 a 2 (cerca de 3). Luego usen dos columnas con x₀ = 0.4 y 0.4001, r = 3.9: ¿en qué paso la diferencia supera 0.1? Expliquen qué enseña esto sobre los pronósticos del tiempo.

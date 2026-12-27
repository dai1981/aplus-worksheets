## Dividir polinomios es dividir
947 : 23 y (x² + 5x + 9) : (x + 2) siguen los mismos pasos: divido lo primero entre lo primero, multiplico, resto y bajo.

El resto tiene siempre **menos grado** que el divisor. Dividendo = divisor · cociente + resto, como en Primaria.

## Ruffini, casilla a casilla
Divido 2x³ − 5x² + 7 entre x − 3. ¡Falta la x! Su coeficiente es **0**.

| | 2 | −5 | 0 | 7 |
| 3 | | 6 | 3 | 9 |
| | **2** | **1** | **3** | **16** |

1. Bajo el 2.
2. 2 · 3 = 6, lo escribo bajo el −5 y sumo: 1.
3. 1 · 3 = 3, sumo con 0: 3.
4. 3 · 3 = 9, sumo con 7: 16.

Cociente 2x² + x + 3 y resto 16. El grado baja **uno**.

Si divides entre x + 3, el número de la izquierda es **−3**. Es el valor que anula el divisor.

## El teorema del resto
Si P(x) = (x − 3) · C(x) + R, al poner x = 3 el primer trozo vale 0. Queda P(3) = R. Comprueba: 2 · 27 − 5 · 9 + 7 = 54 − 45 + 7 = **16**. ¡Sin dividir!

Aún más útil: si P(a) = 0, la división es exacta y (x − a) es un **factor**.

## Factorizar en orden
::: x³ − 7x + 6
? 1.º Factor común: no hay. 2.º Identidad notable: no. 3.º Ruffini.
Pruebo con divisores de 6: 1, −1, 2, −2, 3…
P(1) = 1 − 7 + 6 = 0. Sirve el 1.
Cociente: x² + x − 6
Raíces: 2 y −3
= (x − 1)(x − 2)(x + 3)
:::

Las raíces enteras son divisores del término independiente. Si no hay término independiente, saca **x** antes de nada: x³ − 4x = x(x² − 4) = x(x − 2)(x + 2).

## Que no se queden a medias
| Polinomio | A medias | Terminado |
| 2x² − 18 | 2(x² − 9) | 2(x + 3)(x − 3) |
| x³ + 2x² + x | x(x² + 2x + 1) | x(x + 1)² |
| x⁴ − 1 | (x² + 1)(x² − 1) | (x² + 1)(x + 1)(x − 1) |

x² + 1 no se descompone: no tiene raíces reales. Es como un número **primo**.

## Para qué tanto factor
- *Resolver* x³ − 7x + 6 = 0: 1, 2 y −3, sin fórmula.
- *Simplificar* {(x² − 9)//(x − 3)} = x + 3, si x no es 3.
- *Dibujar*: la gráfica corta el eje X justo en esos valores.

## Paolo Ruffini
Fue médico y matemático, en Módena, hacia 1800. Además de esta regla, dio un argumento para algo sorprendente: **no existe** una fórmula general, con operaciones y raíces, para las ecuaciones de grado 5. Abel completó la demostración poco después.

## Fabrica el examen
Inventa un polinomio de grado 3 con raíces enteras: multiplica (x − 2)(x + 1)(x − 4). Dáselo desarrollado a alguien para que lo factorice. ¿Cómo harías uno con una raíz **doble**? ¿Y uno con una sola raíz real?

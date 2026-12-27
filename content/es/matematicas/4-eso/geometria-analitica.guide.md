## Dibujar sin dibujar
Con coordenadas, preguntas de geometría se responden con cuentas. ¿Es rectángulo el triángulo A(0, 0), B(4, 2), C(3, 4)?

AB² = 20, BC² = 1 + 4 = 5, AC² = 25. 20 + 5 = 25: **sí**, en B. No hay regla torcida que lo discuta.

## Vectores y puntos
| Quiero | Hago |
| vector AB | B − A |
| punto B | A + AB |
| punto medio | media de coordenadas |
| simétrico de A respecto a M | 2M − A |
| ¿alineados A, B, C? | ¿AB y AC proporcionales? |

Un paralelogramo ABCD: AB = DC. Si A(1, 1), B(5, 2) y C(6, 5), entonces D = C − AB = **(2, 4)**.

## La pendiente y su perpendicular
Gira 90° un vector (a, b): obtienes (−b, a). Pendientes {b/a} y −{a/b}: inversa y con el signo cambiado. Su producto es **−1**.

Perpendicular a m = {2/3}: −{3/2}. No −{2/3} (solo cambia el signo) ni {3/2} (solo le da la vuelta).

## La mediatriz, un clásico
::: Mediatriz de A(1, 1) y B(5, 3)
? Pasa por el punto medio y es perpendicular.
Punto medio: (3, 2)
Pendiente de AB: 2 : 4 = {1/2}
Perpendicular: −2
y − 2 = −2(x − 3)
= y = −2x + 8
:::

Compruébalo: un punto suyo, (4, 0), está a √10 de A y a √10 de B.

!fn -1 7 -1 8 1 1 8-2*x@0.2:4.5 (x+1)/2@1:5 .A,1,1 .B,5,3 .M,3,2 | La mediatriz corta el segmento en ángulo recto.

## De una forma a otra
6x − 3y + 12 = 0 → 3y = 6x + 12 → y = 2x + 4. Con m = −A : B te ahorras el camino: −6 : (−3) = 2.

¿Dónde corta los ejes? Con x = 0, y = 4. Con y = 0, x = −2.

## Posición de dos rectas
Compara pendientes; si coinciden, compara n. 2x + y = 3 y 4x + 2y = 6 son **la misma** recta disfrazada.

## La circunferencia
Los puntos a distancia 5 de (2, 1) cumplen (x − 2)² + (y − 1)² = 25. Es Pitágoras con letras. ¿Está (5, 5)? 9 + 16 = 25. Sí. ¿Y (6, 3)? 16 + 4 = 20: está **dentro**.

## Rescate en el mar
Un barco averiado envía una señal. La estación A(0, 0) calcula que está a 5 millas; la B(6, 0), también a 5. ¿Dónde está? Resuelve x² + y² = 25 con (x − 6)² + y² = 25. Hay dos posiciones. ¿Qué dato más necesitas? El **GPS** funciona así, con esferas en lugar de circunferencias y al menos cuatro satélites. Representa la situación en GeoGebra y añade una tercera estación.

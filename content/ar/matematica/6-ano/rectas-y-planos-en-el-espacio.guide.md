## El láser del albañil
Un nivel láser proyecta un **plano** de luz: todo lo que toca está a la misma altura. Un puntero láser dibuja una **recta**. ¿Qué datos necesita una computadora para describir cada uno? Para la recta, un punto y hacia dónde va. Para el plano, un punto y qué dirección es perpendicular.

## La recta
Por P(1; 2; −1) con director (3; 0; 2): x = 1 + 3t, y = 2, z = −1 + 2t. Al dar valores a t aparecen puntos: t = 1, (4; 2; 1).

¿Está (7; 2; 4)? 1 + 3t = 7, t = 2; entonces z debería ser 3. **No está.** El mismo t tiene que servir para las tres coordenadas.

En el espacio, una sola ecuación como 2x + 3y − z = 5 **no** es una recta: es un plano. <!--wrong--> Una recta necesita dos ecuaciones: el cruce de dos planos.

## El plano
Si n = (a; b; c) es normal y P está en el plano, para cualquier X del plano, n · (X − P) = 0. Desarrollando: ax + by + cz + d = 0. **Los coeficientes son la normal.** Se lee de un vistazo.

::: Tres patas de un banquito
? A(1; 1; 0), B(3; 0; 1), C(0; 2; 2)
AB = (2; −1; 1), AC = (−1; 1; 2)
AB × AC = (−3; −5; 1)
−3x − 5y + z + d = 0; con A: d = 8
= 3x + 5y − z − 8 = 0
:::

Verificá con B: 9 + 0 − 1 − 8 = 0. Y con C: 0 + 10 − 2 − 8 = 0. Tres puntos siempre determinan un plano (si no están alineados): por eso los banquitos de **tres** patas no se tambalean.

## Traducciones frecuentes
| Me piden | Pienso |
| recta perpendicular a un plano | director = normal |
| plano perpendicular a una recta | normal = director |
| plano paralelo a otro | misma normal |
| plano que contiene dos rectas | normal = v₁ × v₂ |
| recta intersección de dos planos | director = n₁ × n₂ |

## Intersección de dos planos
x + y + z = 3 y x − y = 1. Con y = t: x = 1 + t, z = 2 − 2t. Recta por (1; 0; 2) con director (1; 1; −2). Control: es perpendicular a las dos normales.

## Planos especiales
z = 5 es horizontal. x = 0 es una pared. Si falta una letra, el plano es paralelo a ese eje: 2x + 3y = 6 es vertical.

Cortes con los ejes de 2x + 3y + z = 6: (3; 0; 0), (0; 2; 0), (0; 0; 6). Uniéndolos se dibuja.

## Tu cuarto con ecuaciones
Elegí un rincón como origen, el metro como unidad y los bordes como ejes. Escribí las ecuaciones de las seis paredes (incluidos piso y techo). Ubicá la lámpara. Atá un hilo de la lámpara a una esquina de la mesa y escribí esa recta. ¿Corta la puerta abierta? Resolvelo con números y después mirá el hilo.

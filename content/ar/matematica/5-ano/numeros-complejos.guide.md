## Un número para x² = −1
En el siglo XVI, Bombelli resolvía ecuaciones cúbicas con una fórmula que, en el medio, pasaba por raíces de negativos. Siguió adelante como si nada, y al final se cancelaban y quedaba una solución **real y correcta**. Los números «imposibles» funcionaban. Hoy, sin ellos no habría teoría de circuitos, ni señales de celular.

La unidad imaginaria i cumple i² = −1. √−9 = 3i.

## Operar: álgebra común más una regla
| Operación | Cuenta | Resultado |
| (3 + 2i) + (1 − 5i) | partes con partes | 4 − 3i |
| (3 + 2i)(1 − 5i) | 3 − 15i + 2i − 10i² | 13 − 13i |
| i⁴⁷ | 47 = 4 · 11 + 3 | i³ = −i |

−10i² es **+10**. Quien lo deja como −10 obtiene −7 en la parte real. <!--wrong-->

Las potencias de i se repiten cada cuatro: i, −1, −i, 1. Mirá el resto de dividir por 4.

## Dividir es quitar la i de abajo
::: {5 + i//2 − 3i}
? Multiplico por el conjugado, 2 + 3i.
Abajo: 4 + 9 = 13
Arriba: 10 + 15i + 2i − 3 = 7 + 17i
= {7/13} + {17/13}i
:::

z · z̄ es siempre un real positivo: a² + b². Es el cuadrado del módulo.

## Un punto y una flecha
!draw 320 180 ; > 30,150 290,150 K ; > 60,170 60,10 K ; > 60,150 220,40 R ; ~ 220,40 220,150 N 1 ; ~ 220,40 60,40 N 1 ; c B 3 "M100 150A40 40 0 0 0 93 127" ; t 115 134 "α" 15 B ; t 220 168 "a" 14 K ; t 46 44 "b" 14 K ; t 128 82 "r" 16 R ; t 254 36 "a + bi" 14 R | El mismo número: dos coordenadas, o largo y ángulo

3 + 4i está en (3; 4). Su módulo es 5 y su argumento, 53,1°. El argumento sale de tg α = b : a, pero **mirá el cuadrante**: −3 − 4i tiene la misma tangente y está del otro lado, en 233,1°.

## Multiplicar es girar y estirar
En forma polar, r_α · s_β = (rs) con ángulo α + β. Multiplicar por i gira 90°. Multiplicar por −1, 180°. ¡Por eso menos por menos es más: dos medias vueltas!

(1 + i)⁸: módulo √2, argumento 45°. (√2)⁸ = 16 y 8 · 45° = 360°. Resultado: **16**.

## Raíces: un polígono
Las raíces cúbicas de 8 son tres: módulo 2 y ángulos 0°, 120° y 240°. Forman un triángulo equilátero. Todo número (no nulo) tiene exactamente n raíces de índice n, en los vértices de un polígono regular.

## Cuadráticas sin excepciones
x² − 4x + 13 = 0: Δ = −36. x = (4 ± 6i) : 2 = 2 ± 3i. Las soluciones vienen en pareja conjugada, si los coeficientes son reales. Con complejos, **toda** ecuación de grado n tiene n soluciones, contando repeticiones.

## Fractales con paciencia
Elegí c y calculá z → z² + c empezando en 0. Con c = −1: 0, −1, 0, −1… no se escapa. Con c = 1: 0, 1, 2, 5, 26… se escapa. Probá c = i, c = 0,3 y c = −0,5 + 0,5i con diez pasos cada uno. Pintá en una cuadrícula los que no se escapan de un color. Con suficientes puntos aparece el conjunto de Mandelbrot. ¿Podrías escribir un programa que lo haga?

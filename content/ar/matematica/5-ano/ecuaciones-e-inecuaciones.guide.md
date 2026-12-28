## Una caja con un litro
De una chapa de 30 × 20 cm se recortan cuadrados de lado x en las esquinas y se dobla para hacer una caja de 1000 cm³. V = x(30 − 2x)(20 − 2x) = 1000. Desarrollada: 4x³ − 100x² + 600x − 1000 = 0, o x³ − 25x² + 150x − 250 = 0.

¿Cómo se resuelve una de tercer grado? Probando divisores de 250: con x = 5, 125 − 625 + 750 − 250 = 0. ¡Sirve! Queda x² − 20x + 50 = 0, que da 17,07 y **2,93**. La primera es imposible: 20 − 2x sería negativo. Hay dos cajas distintas de un litro.

## Un plan general
1. Todo de un lado, cero del otro.
2. Factorizar.
3. Cada factor igualado a cero.
4. Volver al problema y descartar.

| Tipo | Llave |
| polinómica | Ruffini |
| con denominador | multiplicar y controlar |
| con raíz | aislar, elevar, comprobar |
| con módulo | dos casos |

## Con módulo
|2x − 3| = x: caso 1, 2x − 3 = x, x = 3. Caso 2, 2x − 3 = −x, x = 1. Las dos hay que probarlas: |3| = 3 y |−1| = 1. Bien las dos. En |2x − 3| = x − 5 ninguna sirve.

## Inecuaciones: ordenar y mirar signos
::: {x² − 4//x − 1} ≤ 0
? Valores clave: −2, 1, 2.
Antes de −2: + sobre −, negativo
Entre −2 y 1: − sobre −, positivo
Entre 1 y 2: − sobre +, negativo
Después de 2: positivo
= (−∞; −2] ∪ (1; 2]
:::

El 1 **no** entra nunca: divide por cero. −2 y 2 sí, por el «o igual».

## No multipliques por x a ciegas
{3//x} > 1. Si multiplicás por x como si fuera positiva, obtenés x < 3, y eso incluye a los negativos, que no cumplen. <!--wrong--> Lo correcto: {3 − x//x} > 0, entre 0 y 3.

## Raíces dobles no cambian el signo
(x − 2)²(x + 1) > 0: el cuadrado nunca es negativo. Solo importa x + 1 > 0, sacando el 2, donde da 0. Solución: (−1; +∞) menos el 2. Escribir los signos alternados sin mirar los exponentes lleva a equivocarse.

!fn -2 4 -4 8 1 2 (x-2)*(x-2)*(x+1) .A,-1,0 .B,2,0 | En −1 cruza; en 2 toca y rebota

## Teorema del resto en acción
Hallar a para que x³ + ax² − 4 tenga resto 8 al dividir por x − 2: P(2) = 8 + 4a − 4 = 8. a = 1. No hizo falta dividir.

## Aproximar una raíz: Bolzano
x³ + x − 5 = 0 no tiene raíz racional. En 1 vale −3 y en 2 vale 5. Cambia de signo: hay una raíz en el medio. En 1,5: −0,125. En 1,55: 0,27. Está entre 1,5 y 1,55. Partiendo por la mitad una y otra vez se llega a cuantas cifras quieras. Así trabajan las calculadoras.

## Diseño de envases
Repetí el problema de la caja con una hoja A4. Hacé una planilla con x de 0,5 en 0,5 y el volumen. ¿Para qué valores supera 1 litro? Ese es un intervalo: la solución de una inecuación cúbica. Construí las dos cajas de los extremos y la de volumen máximo. Llenalas de arroz para compararlas.

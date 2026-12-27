## ¿Qué quiere decir tocar?
En una circunferencia, la tangente toca en un solo punto. En otras curvas esa definición falla: la recta y = 1 toca a la onda del seno en infinitos puntos, y una vertical corta a la parábola una sola vez sin ser tangente. Buscamos algo mejor: **la recta que va en la misma dirección que la curva** en ese punto.

## Acércate con zoom
Abre GeoGebra, dibuja y = x² y haz zoom sobre (1, 1). A cada acercamiento la curva se endereza. Con mucho aumento parece una recta. Esa recta es la tangente. En la punta de y = |x|, en cambio, por más zoom, sigue habiendo una esquina: ahí **no** hay tangente.

## De secante a tangente
!fn -1 3 -2 9 1 1 x^2 3*x-2@0:3 2*x-1@-0.4:3 .P,1,1 .Q,2,4 | Secante por P y Q (naranja) y tangente en P (azul)

Mueve Q hacia P. Pendientes con f(x) = x² desde x = 1:

| h | Pendiente de la secante |
| 1 | 3 |
| 0.5 | 2.5 |
| 0.1 | 2.1 |
| −0.1 | 1.9 |

¿Ves el patrón? 2 + h. Al llevar h a 0 queda 2.

## La cuenta general, en cuatro pasos
f(x) = x² en un punto cualquiera a:
1. f(a + h) = a² + 2ah + h²
2. Resta f(a): 2ah + h²
3. Divide entre h: 2a + h
4. Lleva h a 0: **2a**

El paso 3 es legal porque h todavía no es 0. Si reemplazas h = 0 antes, obtienes {0/0} y te quedas sin información.

::: Ecuación de la tangente
? f(x) = x² − 4x en x = 3
f(3) = 9 − 12 = −3. Punto (3, −3).
Pendiente: 2 × 3 − 4 = 2.
y + 3 = 2(x − 3).
= y = 2x − 9
:::

Revisa: en x = 3 la recta vale −3. Bien.

## La tangente puede volver a cruzar
y = x³ en x = 1: pendiente 3; tangente y = 3x − 2. En x = −2 la recta vale −8 y la curva también: se cortan. Ser tangente es asunto **local**.

En (0, 0), la tangente a x³ es el eje x, y ¡la curva la atraviesa!

## Usarla para calcular a mano
Cerca del punto, curva y tangente casi coinciden. √x en x = 25 tiene pendiente {1/10}. Entonces √26 ≈ 5 + 0.1 = 5.1. El valor real es 5.0990. Error: una milésima. Las calculadoras y los físicos viven de esta idea, la *aproximación lineal*.

## Normal
La recta perpendicular a la tangente en el punto se llama **normal**. Si la tangente tiene pendiente 2, la normal −{1/2}. La luz rebota en un espejo curvo con ángulos iguales respecto de la normal: así funciona un faro parabólico.

## Pendientes en la calle
Una señal que dice 8 % indica subir 8 m por cada 100 horizontales: pendiente 0.08. En una carretera con curva vertical, esa cifra cambia en cada punto: es la tangente.

## Tangentes con espejo
Dibujen a mano una curva suave en papel milimétrico. Coloquen un espejo pequeño, de pie, sobre un punto y gírenlo hasta que la curva y su reflejo se continúen sin quiebre: el borde del espejo es la **normal**. Tracen la perpendicular y obtendrán la tangente. Midan su pendiente. Repitan con y = x² impresa y comparen con 2a en tres puntos. ¿Cuánto fue su error?

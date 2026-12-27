## Tres maneras de ver un vector
Una flecha, una pareja de números, un desplazamiento. Las tres conviven. u = (3, −2) no está en ningún sitio: es «3 a la derecha y 2 abajo» desde donde quieras.

## Combinar
2u − v con u = (1, 3) y v = (4, −1): (2, 6) − (4, −1) = (−2, 7).

Escribir w = (7, 0) como combinación de u y v: a(1, 3) + b(4, −1) = (7, 0) → a + 4b = 7, 3a − b = 0 → a = {7/13}, b = {21/13}. Siempre se puede si u y v **no** son paralelos. Eso es una base.

## Producto escalar: cuánto van en la misma dirección
| u · v | Ángulo |
| positivo | agudo |
| cero | recto |
| negativo | obtuso |

Es un **número**, no un vector. (3, 4) · (2, −1) = 6 − 4 = 2.

En física es el trabajo: fuerza por desplazamiento. Si empujas perpendicular al movimiento, trabajo 0.

::: Ángulo entre u = (2, 1) y v = (−1, 3)
? Despejo el coseno.
u · v = −2 + 3 = 1
|u| = √5, |v| = √10
cos α = {1//√50} ≈ 0,1414
= α ≈ 81,9°
:::

## Un perpendicular al instante
De (a, b), el perpendicular es (−b, a): cambio el orden y un signo. Comprueba: −ab + ab = 0. Uno de longitud 1 se obtiene dividiendo entre el módulo. Para (3, 4): (−{4/5}, {3/5}).

## Proyección: la sombra
!draw 340 170 ; - 40,140 300,140 B 3 ; - 40,140 200,40 G 4 ; ~ 200,40 200,140 R 2 ; - 40,146 200,146 R 4 ; t 110 80 "u" 17 G ; t 286 128 "v" 17 B ; t 120 164 "proyección de u sobre v" 13 R | La sombra de u cuando la luz cae perpendicular a v.

Su longitud es {(u · v)//|v|}. Con signo: negativa si el ángulo es obtuso.

## Demostrar geometría con vectores
Las diagonales de un rombo son perpendiculares. Lados u y v con |u| = |v|. Diagonales: u + v y u − v. (u + v) · (u − v) = |u|² − |v|² = 0. **Una línea.**

El teorema del coseno sale igual: |u − v|² = |u|² + |v|² − 2 u · v.

## Un avión con viento
El piloto pone rumbo norte a 200 km/h. Sopla viento del oeste (empuja hacia el este) a 50 km/h. Velocidad real: (50, 200). Módulo √42 500 ≈ **206 km/h**, desviado unos 14° hacia el este. Para ir de verdad al norte, tendría que apuntar un poco al oeste: su primera componente debe ser −50.

## Parecidos entre personas
Puntuad de −5 a 5 cinco películas. Cada persona es un vector de cinco coordenadas. El coseno entre dos vectores mide cuánto se **parecen** vuestros gustos: cerca de 1, almas gemelas; cerca de −1, opuestos. Calculadlo en una hoja de cálculo para toda la clase. Los recomendadores de series y música parten de esta idea, con miles de dimensiones.

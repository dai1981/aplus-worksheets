## Una recta, seis escrituras
Por P(1, 4) con dirección (2, −3):

| Ecuación | |
| vectorial | (x, y) = (1, 4) + t(2, −3) |
| paramétricas | x = 1 + 2t, y = 4 − 3t |
| continua | {(x − 1)//2} = {(y − 4)//−3} |
| general | 3x + 2y − 11 = 0 |
| punto-pendiente | y − 4 = −{3/2}(x − 1) |
| explícita | y = −{3/2}x + {11/2} |

No son seis rectas. Elige la que te dé hecho el trabajo: la *general* para distancias, las *paramétricas* para «un punto cualquiera de la recta», la *explícita* para dibujar.

## Normal y director
En Ax + By + C = 0, (A, B) es **perpendicular** a la recta. Confundirlo con el director es el fallo número uno. Director: (−B, A).

Así, la perpendicular a 3x + 2y − 11 = 0 por el origen es 2x − 3y = 0: intercambio, cambio un signo y ajusto C.

## Distancias
::: Área del triángulo A(1, 1), B(5, 4), C(2, 7)
? Base AB y altura desde C.
AB = (4, 3), longitud 5
Recta AB: 3x − 4y + 1 = 0
Altura: |6 − 28 + 1| : 5 = 21 : 5
Área: 5 · {21/5} : 2
= 10,5
:::

El valor absoluto importa: sin él, el **signo** te diría a qué lado de la recta está el punto. Dos puntos con signos distintos están en lados opuestos.

Entre dos paralelas: toma un punto de una y mide a la otra. Si no son paralelas, la distancia es 0.

## Rectas notables, por definición
- **Mediatriz** de AB: puntos con d(P, A) = d(P, B).
- **Altura** desde C: pasa por C y su normal es AB.
- **Mediana** desde C: pasa por C y por el punto medio de AB.
- **Bisectriz** de r y s: puntos con d(P, r) = d(P, s). Salen **dos**, perpendiculares entre sí.

Traducir la definición a ecuación evita memorizar recetas.

## Simétrico de un punto
De P(6, 5) respecto a r: x + y − 3 = 0.

1. Perpendicular a r por P: x − y − 1 = 0.
2. Corte con r: M(2, 1).
3. M es el punto medio: P′ = 2M − P = **(−2, −3)**.

## El camino más corto rebotando
Un rayo de luz va de A(1, 4) a B(7, 2) rebotando en el eje X. ¿Dónde toca? Refleja B: B′(7, −2). La recta AB′ corta el eje en x = 5. Ahí. La luz elige el camino **mínimo**, y el ángulo de entrada es igual al de salida.

!draw 340 200 ; - 20,120 330,120 K 3 ; - 60,40 220,120 B 3 ; - 220,120 300,80 B 3 ; ~ 220,120 300,160 R 2 ; o 60 40 5 B ; o 300 80 5 B ; o 300 160 5 R ; t 46 34 "A" 16 B ; t 316 80 "B" 16 B ; t 318 165 "B′" 16 R ; t 212 142 "(5, 0)" 14 K | El reflejo convierte un camino quebrado en una recta.

## Billar con coordenadas
Dibuja una mesa de 10 × 5 en GeoGebra con dos bolas. Calcula adónde apuntar para dar a la segunda tras tocar **una** banda; después, tras tocar **dos**. Pista: refleja dos veces. Comprueba arrastrando los puntos. ¿Qué cosas de un billar de verdad no tiene en cuenta el modelo?

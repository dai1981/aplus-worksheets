## Trazar una ruta en un videojuego
Un personaje está en P(1; 4) y se mueve con velocidad (3; −1) por segundo. ¿Dónde estará a los t segundos? (1 + 3t; 4 − t). ¿Chocará con la pared 2x + y = 20? 2(1 + 3t) + 4 − t = 20. De ahí, t = 2,8 s. Los programadores escriben las rectas así, con **punto y vector director**: no hay pendiente infinita ni casos especiales.

## De una forma a otra
| Forma | Ecuación |
| vectorial | (x; y) = (1; 4) + t(3; −1) |
| paramétrica | x = 1 + 3t, y = 4 − t |
| continua | {x − 1//3} = {y − 4//−1} |
| general | x + 3y − 13 = 0 |
| explícita | y = −{1/3}x + {13/3} |

En la general, (A; B) = (1; 3) es **normal**: perpendicular a la recta. El director es (−B; A) = (−3; 1), paralelo a (3; −1). Tomar (A; B) como director da la recta perpendicular. <!--wrong-->

## Ángulos y posiciones
Dos rectas forman el mismo ángulo que sus directores. Para compararlas mirá A, B y C: si A y B son proporcionales y C no, paralelas; si los tres, la misma; si no, se cortan.

::: Paralela y perpendicular a 2x − 5y + 1 = 0 por (3; 2)
? Paralela: mismos A y B.
2 · 3 − 5 · 2 + C = 0, C = 4
Perpendicular: cambio a 5x + 2y + D = 0
15 + 4 + D = 0
= 2x − 5y + 4 = 0 y 5x + 2y − 19 = 0
:::

## La distancia, deducida
Desde P bajo una perpendicular a la recta. La longitud es la proyección de cualquier vector que vaya de la recta a P sobre la normal. De ahí sale |Ax₀ + By₀ + C| : √(A² + B²). No es una fórmula caída del cielo.

De (4; 1) a 3x − 4y + 7 = 0: |12 − 4 + 7| : 5 = 3.

Entre dos paralelas: tomá un punto de una y calculá su distancia a la otra.

## Puntos notables
En un triángulo, medianas (al punto medio), alturas (perpendiculares al lado opuesto) y mediatrices son *rectas distintas*. El baricentro es el promedio de los tres vértices: para (0; 0), (6; 0) y (3; 9), (3; 3). Recortá el triángulo en cartón: se equilibra justo ahí.

## Simétrico de un punto
Para reflejar P en una recta: 1) perpendicular por P; 2) intersección M; 3) M es el punto medio, entonces P′ = 2M − P. Con P(5; 0) y la recta y = x: M(2,5; 2,5) y P′(0; 5). Se intercambiaron las coordenadas.

## Área con coordenadas
Vértices A, B, C. Con AB = (a; b) y AC = (c; d), área = |ad − bc| : 2. Para AB = (4; 1) y AC = (2; 5): (20 − 2) : 2 = 9.

## Billar
En una mesa de 200 × 100, una bola está en (40; 30) y otra en (150; 60). Querés tocar una banda larga (y = 0) antes de pegarle. ¿Dónde apuntar? Reflejá el objetivo: (150; −60). Uní con una recta y buscá el corte con y = 0. Sale x ≈ 76,7. Comprobalo dibujando a escala que el ángulo de entrada y el de salida son iguales. Probá ahora con **dos** bandas.

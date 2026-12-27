## Saber algo cambia la probabilidad
Tiro un dado y lo tapo. P(6) = {1/6}. Te digo: «es par». Ahora solo quedan 2, 4 y 6: P(6) = {1/3}. El dado no se ha movido. Ha cambiado lo que **sabes**.

P(A | B) = P(A ∩ B) : P(B). La barra se lee «sabiendo que ha ocurrido». Es encoger el espacio muestral a B.

## Dos condicionadas que no son iguales
| | Gafas | Sin gafas | Total |
| 1.º | 9 | 21 | 30 |
| 2.º | 6 | 14 | 20 |
| Total | 15 | 35 | 50 |

- P(gafas | 1.º) = {9/30} = 0,3
- P(1.º | gafas) = {9/15} = 0,6

Confundirlas es un error grave: «la mayoría de los que tienen accidentes conducen de día» no quiere decir que conducir de día sea más peligroso. Hay más gente conduciendo de día.

## ¿Independientes?
En esta tabla, P(gafas) = {15/50} = 0,3, igual que P(gafas | 1.º). Saber el curso no aporta nada: son **independientes**. Comprobación equivalente: P(1.º ∩ gafas) = {9/50} = 0,18 = 0,6 · 0,3.

## Árboles con historia
::: Dos máquinas
? La máquina A hace el 70 % de las piezas y falla en un 2 %. La B, el 30 % y falla en un 5 %. ¿Probabilidad de que una pieza salga mal?
Por A: 0,7 · 0,02 = 0,014
Por B: 0,3 · 0,05 = 0,015
0,014 + 0,015 = 0,029
= Un 2,9 %
:::

Es la **probabilidad total**: sumar todos los caminos que llevan al suceso.

## Dar la vuelta al árbol
He encontrado una pieza mala. ¿De qué máquina viene? P(B | mala) = 0,015 : 0,029 ≈ **0,52**. La B fabrica menos de la mitad, pero causa más de la mitad de los fallos. Este razonamiento se llama *teorema de Bayes* y lo verás en Bachillerato. Los filtros de correo basura lo usan con palabras en vez de máquinas.

## Con o sin devolución
6 rojas y 7 azules. Dos rojas:

- sin devolver: {6/13} · {5/12} = {5/26} ≈ 0,19
- devolviendo: {6/13} · {6/13} = {36/169} ≈ 0,21

Si la urna tuviera 6000 y 7000 bolas, casi no habría diferencia. Por eso en una encuesta a 1000 personas de un país da igual.

## Combinatoria y Laplace juntas
¿Probabilidad de que en una mano de 3 cartas de una baraja de 40 salgan tres reyes? C(4, 3) : C(40, 3) = 4 : 9880 ≈ 0,0004. Una vez cada 2470 manos.

## El juego de los hermanos
Una familia tiene dos hijos. Sabes que **al menos uno** es niña. ¿Probabilidad de que las dos sean niñas? Escribe los cuatro casos posibles y tacha el imposible. ¿Sale {1/2} o {1/3}? ¿Y si te dicen que **la mayor** es niña? Simula 200 familias con dos monedas y comprueba las dos respuestas. Explica por qué son distintas.

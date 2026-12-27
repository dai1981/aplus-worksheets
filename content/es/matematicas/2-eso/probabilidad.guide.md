## Unión e intersección
De una baraja española de 40 cartas:

- A = «copas»: 10 cartas
- B = «figura»: 12 cartas
- A ∩ B = «figura de copas»: 3
- A ∪ B = «copas o figura»: 10 + 12 − 3 = **19**

!draw 340 160 ; c #2f7fc4 3 "M192 80A62 62 0 0 1 68 80A62 62 0 0 1 192 80" ; c #2f8f57 3 "M272 80A62 62 0 0 1 148 80A62 62 0 0 1 272 80" ; t 105 85 "7" 19 K ; t 170 86 "3" 19 K ; t 237 85 "9" 19 K ; t 92 15 "copas" 14 B ; t 250 15 "figuras" 14 G ; t 310 145 "21 fuera" 13 K | 7 + 3 + 9 = 19. Con los de fuera, 40.

En matemáticas, «o» significa «una, la otra o las dos». Si no quieres las dos, hay que decirlo.

## ¿Cuándo basta con sumar?
Cuando no pueden ocurrir a la vez: son **incompatibles**. «Rey» y «sota» en una carta. En cambio, «rey» y «oros» sí coinciden.

Un aviso útil: si al sumar te sale más de 1, eran compatibles y has contado algo dos veces.

## Dos dados, 36 casillas
| Suma | 2 y 12 | 3 y 11 | 4 y 10 | 5 y 9 | 6 y 8 | 7 |
| Casos | 1 | 2 | 3 | 4 | 5 | 6 |

P(suma 8) = {5/36}: (2, 6), (3, 5), (4, 4), (5, 3), (6, 2). El (4, 4) se cuenta una vez; (3, 5) y (5, 3) son distintos: imagina un dado rojo y otro azul.

::: Suma mayor que 9
? Son 10, 11 y 12, incompatibles entre sí.
3 + 2 + 1 = 6 casos
{6/36} = {1/6}
= {1/6}
:::

## Tres monedas
2 · 2 · 2 = 8 resultados. P(exactamente dos caras) = {3/8}: CCX, CXC, XCC. P(al menos una cara) = 1 − P(ninguna) = 1 − {1/8} = **{7/8}**.

## Teoría y realidad
Con 600 lanzamientos de un dado esperas 100 seises. Si salen 108, normal. Si salen 160, revisa el dado. La probabilidad no dice qué **va a pasar**, sino qué es razonable esperar a la larga.

## El problema de Monty Hall
Tres puertas: detrás de una hay un coche; detrás de las otras, cabras. Eliges la 1. El presentador, que **sabe** dónde está, abre otra con cabra y te ofrece cambiar. ¿Cambias?

Sí. Al elegir acertaste {1/3} de las veces; en las otras {2/3}, el coche está en la que queda. Cambiar gana el **doble** de veces. Mucha gente, incluidos matemáticos, se negó a creerlo. Juega 50 partidas con tres vasos, 25 cambiando y 25 sin cambiar, y anota.

## Diseña una tómbola
Inventa un juego de feria con dos dados: coste de la partida, premios y sumas ganadoras. Calcula cuánto paga de media cada partida. Ajústalo para que la clase gane un poco, pero la gente siga queriendo jugar. Explica por qué las tómbolas de verdad hacen lo mismo.

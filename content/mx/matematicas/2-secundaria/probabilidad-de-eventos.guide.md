## Tres vestidos para un número
{1/4}, 0.25 y 25 % son la misma probabilidad. En los pronósticos se usa el porcentaje; en los cálculos, la fracción. Lo que nunca verás bien escrito es “1.4 de probabilidad” ni “−10 %”.

## Lo contrario, casi gratis
P(no A) = 1 − P(A). ¿Probabilidad de que en dos volados salga **al menos** un águila? Contar casos: AA, AS, SA. O mejor: lo contrario es “ningún águila”, SS, {1/4}. Respuesta: {3/4}. La frase “al menos uno” casi siempre pide este atajo.

## ¿Se pueden sumar?
!draw 330 130 ; r 10 10 140 100 L ; o 50 60 28 G ; o 112 60 28 O ; t 50 65 "1" 16 W ; t 112 65 "6" 16 W ; t 80 125 "excluyentes" 13 K ; r 180 10 140 100 L ; o 228 60 38 G ; o 275 60 38 Y ; t 208 65 "2" 15 W ; t 251 65 "4, 6" 14 K ; t 295 65 "5" 15 K ; t 250 125 "se traslapan" 13 K | Par y “mayor que 3” comparten el 4 y el 6

Con un dado, “1 o 6”: no ocurren juntos, {1/6} + {1/6} = {2/6}. Pero “par o mayor que 3”: {3/6} + {3/6} daría 1, como si fuera seguro. Falso: ni 1 ni 3 cumplen. El 4 y el 6 se contaron **dos veces**. Lo correcto: 2, 4, 5, 6 → {4/6}.

Regla completa: P(A o B) = P(A) + P(B) − P(A y B).

## Complementarios contra excluyentes
| Pareja (un dado) | ¿Excluyentes? | ¿Complementarios? |
| par / impar | sí | sí |
| 1 / 6 | sí | no |
| par / mayor que 3 | no | no |

Todos los complementarios son excluyentes; no al revés.

::: Tabla de un grupo
? De 30 estudiantes, 18 juegan futbol, 10 ajedrez y 4 las dos cosas. Se elige uno al azar. ¿Probabilidad de que juegue al menos una?
18 + 10 − 4 = 24.
= {24/30} = 0.8. Los que no juegan nada: 0.2
:::

## De la frecuencia a la teoría
Gira un clip en una ruleta de tres sectores iguales 90 veces. Teoría: 30 cada uno. Si salen 41, 27 y 22, quizá la mesa está inclinada. Los experimentos también sirven para **detectar** que algo no es parejo.

## Contar sin olvidar
Dos dados: 36 casos. Suma 7: 6 casos. Suma 7 u 11: 6 + 2 = 8, {8/36} = {2/9}. Son excluyentes: una tirada no puede sumar 7 y 11.

## Leer un pronóstico
“70 % de probabilidad de lluvia”. No significa que lloverá el 70 % del día ni en el 70 % de la ciudad. Quiere decir que, en días con condiciones parecidas, llueve en 7 de cada 10. Si no llovió, el pronóstico **no** falló necesariamente.

## Diseña un dado de eventos
Cada pareja recibe una bolsa con 12 papeles numerados del 1 al 12. Inventen un juego con dos eventos, A para una persona y B para la otra, que **no** se traslapen y sean justos: por ejemplo, múltiplos de 3 contra… ¿cuál? Escriban las probabilidades y jueguen 36 veces con reposición. Luego diseñen uno injusto que *parezca* justo. ¿Quién del grupo descubre la trampa usando cuentas y no corazonadas?

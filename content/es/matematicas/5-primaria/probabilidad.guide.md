## Del «quizás» al número
La probabilidad mide lo posible con un número del **0 al 1**.

!scale imposible:0 llueve_hoy:30 cara:50 seguro:100 | 0 es imposible, 1 es seguro. En medio, todo lo demás.

También se escribe con fracción, decimal o porcentaje: {1/4} = 0,25 = 25 %.

## La regla de Laplace
Si todos los resultados tienen **las mismas oportunidades**:

P = casos favorables : casos posibles

::: La palabra ESPAÑA
? Escribo cada letra en una tarjeta y saco una. ¿Probabilidad de A?
Casos posibles: 6 letras.
Favorables: hay 2 aes.
{2/6} = {1/3}
= {1/3}, un 33 % más o menos.
:::

La condición importa. «Mañana nieva o no nieva: dos casos, {1/2}.» Falso: no son igual de probables.

## Lo contrario
Si la probabilidad de lluvia es del 30 %, la de que **no** llueva es del 70 %. Entre las dos suman siempre 1. A veces es más fácil contar lo que *no* quieres: «no sacar un 6» es 1 − {1/6} = {5/6}.

## Árboles para no olvidar nada
!draw 340 170 ; - 30,85 110,40 K 3 ; - 30,85 110,130 K 3 ; - 150,40 230,20 K 3 ; - 150,40 230,60 K 3 ; - 150,130 230,110 K 3 ; - 150,130 230,150 K 3 ; t 130 45 "cara" 14 B ; t 130 135 "cruz" 14 R ; t 270 25 "C C" 15 K ; t 270 65 "C X" 15 K ; t 270 115 "X C" 15 K ; t 270 155 "X X" 15 K | Dos monedas: cada camino es un resultado.

Lanzo una moneda y un dado: 2 × 6 = **12** resultados. Dos monedas: 2 × 2 = 4. Tres monedas: 8. Con tres camisetas, dos pantalones y dos pares de zapatos: 3 × 2 × 2 = 12 conjuntos.

## Dos monedas, un malentendido
Hasta un gran matemático francés, D’Alembert, pensó que había tres casos: dos caras, una y una, dos cruces. Hay **cuatro**: CC, CX, XC y XX. Por eso «una de cada» tiene probabilidad {2/4}, y «dos caras», {1/4}.

## La frecuencia se acerca
Si una ruleta para en rojo con probabilidad {1/5}, en 40 giros *esperamos* unos 8 rojos. Pueden salir 6 u 11. En 4000 giros, el porcentaje estará muy cerca del 20 %. Cuantas más pruebas, más se nota la probabilidad.

| Lanzamientos | Caras que salieron | Frecuencia relativa |
| 10 | 7 | 0,7 |
| 100 | 54 | 0,54 |
| 1000 | 508 | 0,508 |

(Son datos de ejemplo. Los tuyos serán otros.)

## Sin memoria
Salen seis caras seguidas. La siguiente sigue siendo {1/2}. La moneda no lleva la cuenta. Pensar que «ya toca» se llama **falacia del jugador** y ha hecho perder mucho dinero en juegos de azar. Todos ellos están pensados para que, a la larga, gane quien los organiza.

## Laboratorio de chinchetas
Lanza una chincheta 50 veces. ¿Cae con la punta hacia arriba o de lado? Aquí Laplace **no** sirve: los dos casos no son iguales. La única forma de saber la probabilidad es experimentar. Junta tus datos con los de tres compañeros.

## Antes de contar, haz la lista
El **espacio muestral** es la lista de todos los resultados. Para una carta de baraja española de 40: diez cartas de cada palo (del 1 al 7, sota, caballo y rey).

| Suceso | Casos | Probabilidad |
| oros | 10 | {10/40} = {1/4} |
| un rey | 4 | {4/40} = {1/10} |
| una figura | 12 | {12/40} = {3/10} |
| figura de copas | 3 | {3/40} |
| oros o rey | 13 | {13/40} |

La última: 10 + 4 = 14, pero el rey de oros está contado **dos veces**. Son 13.

## Lo contrario
P(no A) = 1 − P(A). Úsalo cuando veas «**al menos** uno».

::: Dos dados
? ¿Probabilidad de sacar al menos un 6?
Lo contrario es no sacar ninguno: 5 · 5 = 25 casos de 36.
1 − {25/36} = {11/36}
= {11/36}, casi un 31 %
:::

Contar los favorables uno por uno también vale: (6, 1), (6, 2)… Muchos dicen 12 porque repiten el (6, 6).

## Dos pasos: el árbol
Una urna con 4 rojas y 3 azules. Saco dos **sin devolver**.

!draw 340 190 ; - 20,95 100,45 R 3 ; - 20,95 100,145 B 3 ; - 125,45 235,20 R 3 ; - 125,45 235,70 B 3 ; - 125,145 235,120 R 3 ; - 125,145 235,170 B 3 ; t 113 50 "R" 16 R ; t 113 150 "A" 16 B ; t 48 58 "4/7" 14 K ; t 48 140 "3/7" 14 K ; t 175 22 "3/6" 14 K ; t 175 74 "3/6" 14 K ; t 175 122 "4/6" 14 K ; t 175 174 "2/6" 14 K ; t 280 25 "RR 12/42" 13 K ; t 280 75 "RA 12/42" 13 K ; t 280 125 "AR 12/42" 13 K ; t 280 175 "AA 6/42" 13 K | En cada camino se multiplica. Entre caminos distintos se suma.

P(una de cada) = {12/42} + {12/42} = {24/42} = {4/7}. Y las cuatro ramas suman {42/42} = 1: buena manera de comprobar.

Si **devuelves** la bola, los números de la segunda parte no cambian: {4/7} y {3/7} otra vez.

## Frecuencia y probabilidad
Una moneda sale cara 7 de 10 veces. ¿Está trucada? No se puede saber: con una moneda normal pasa algo así bastante a menudo. ¿Y si sale 700 de 1000? Entonces sí hay que sospechar.

Es la **ley de los grandes números**: la frecuencia *relativa* se acerca a la probabilidad. No significa que las caras y las cruces se «compensen»: la diferencia en número puede incluso crecer.

## Tres ideas falsas
- «Llevo cinco cruces, ahora toca cara.» La moneda no tiene memoria.
- «1, 2, 3, 4, 5, 6 en la Primitiva es imposible.» Es tan improbable como cualquier **otra** combinación concreta.
- «O me toca o no me toca: 50 %.» Dos casos, pero nada iguales.

## Juegos de azar
La esperanza de un juego es lo que ganas de media. Una rifa vende 500 papeletas de 2 € y sortea un premio de 600 €. Recauda 1000 €. De media, cada papeleta devuelve 1,20 € de los 2 €. **Todos** los juegos comerciales devuelven menos de lo que cobran. Por eso no son una manera de ganar dinero, y son solo para mayores de edad.

## Compruébalo
Lanzad dos dados 100 veces entre varios y anotad la suma. Comparad con la teoría: el 7 debería salir unas 17 veces; el 2, unas 3. Después, simuladlo 10 000 veces en una hoja de cálculo. ¿Qué gráfico se parece más al teórico?

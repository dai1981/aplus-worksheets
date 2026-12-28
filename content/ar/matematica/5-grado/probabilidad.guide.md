## El juego de los dos dados
Tres amigos eligen un número cada uno: Abril el 7, Thiago el 5 y Ciro el 12. Tiran dos dados y suman. El que acierta gana un punto. ¿Quién va a ganar más?

Para saberlo hay que ver **todo lo que puede pasar**.

| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |

Son 36 casilleros, todos igual de probables. El 7 aparece 6 veces, el 5 aparece 4 y el 12, una sola.

## La fracción de la suerte
probabilidad = casos favorables sobre casos posibles

- Abril: {6/36} = {1/6}
- Thiago: {4/36} = {1/9}
- Ciro: {1/36}

Es un número entre 0 y 1. También se puede decir en porcentaje: {1/6} es casi 17 %.

## Igual de probables, o no vale
La regla funciona solo si todos los casos tienen la misma posibilidad. «O llueve o no llueve, entonces es 50 %». <!--wrong--> Hay dos resultados, pero no son igual de probables. Del mismo modo, «salen sumas del 2 al 12, son 11, entonces cada una tiene {1/11}» es falso, como muestra la tabla.

## Lo contrario
La probabilidad de que *no* salga 7 es {30/36} = {5/6}. Sumadas, dan 1. A veces es mucho más fácil contar lo contrario.

::: Al menos una cara
? Tiro tres monedas. ¿Probabilidad de que salga al menos una cara?
Casos posibles: 2 × 2 × 2 = 8.
Lo contrario es «ninguna cara»: solo ceca, ceca, ceca. 1 caso.
8 − 1 = 7
= {7/8}
:::

## Contar combinaciones
Dos remeras y tres pantalones: 2 × 3 = 6 conjuntos. ¿Por qué se multiplica? Porque para **cada** remera hay tres pantalones.

!tree ropa(blanca(jean,gris,negro),azul(jean,gris,negro)) | Seis caminos, seis conjuntos

## Lo que se espera y lo que sale
Si tirás un dado 120 veces, esperás unas 20 veces cada número. La **frecuencia relativa** es lo que salió de verdad sobre el total. Con pocas tiradas puede estar lejos; con muchas, se acerca a la probabilidad calculada.

## Diseñá un juego justo
Inventá un juego con dos dados para dos personas. Una gana si la suma es par y la otra si es impar. ¿Es justo? Contá en la tabla: 18 y 18. Ahora cambiá: una gana si el **producto** es par. Contá otra vez. ¿Seguirías jugando del lado impar? Inventá una regla nueva que sea justa y no sea tan evidente.

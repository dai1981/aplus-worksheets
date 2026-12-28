## El problema del reparto
Dos personas apuestan a quién saca primero 3 caras. Van 2 a 1 y tienen que irse. ¿Cómo repartir el premio? Este problema ocupó a Pascal y a Fermat en 1654 y dio origen a la teoría de la probabilidad.

Mirá lo que podría pasar en dos tiros más: CC, CX, XC, XX. En tres de los cuatro gana la que va 2 a 1. Reparto justo: **{3/4} y {1/4}**.

## Espacio muestral
Es la lista completa de resultados **igual de probables**. Hacerla bien es casi todo el trabajo.

Con dos dados son 36, no 21 ni 11. El (2, 5) y el (5, 2) son resultados distintos: pintá un dado de cada color y lo vas a ver.

| Suma | 2 | 3 | 4 | 5 | 6 | 7 |
| Formas | 1 | 2 | 3 | 4 | 5 | 6 |

## Unir sucesos
::: Un naipe de un mazo español de 40
? ¿Probabilidad de que sea una copa o un rey?
Copas: 10. Reyes: 4. El rey de copas está en los dos.
10 + 4 − 1 = 13
= {13/40}
:::

Si no restás el repetido, lo contás dos veces. <!--wrong--> Cuando los sucesos no pueden pasar a la vez (copa u oro), no hay nada que restar.

## Uno y después otro
Multiplicá a lo largo de las ramas.

!ptree R:3/5 A:2/5 ; R:3/5 A:2/5 ; R:3/5 A:2/5 | Con reposición: la urna vuelve a quedar igual

Con reposición, P(dos rojas) = {9/25} = 36 %. Sin reposición, {3/5} · {2/4} = {3/10} = 30 %. Antes de calcular, preguntate: ¿vuelve la bolita a la urna?

Suceso «una de cada color»: hay **dos** caminos, RA y AR. Sumalos.

## El camino corto del complemento
¿Probabilidad de sacar al menos un 6 en cuatro tiros de dado? Lo contrario es ninguno: ({5/6})⁴ ≈ 0,48. Entonces, 1 − 0,48 = **0,52**. Más de la mitad. Contar directamente los casos «al menos uno» sería larguísimo.

## La frecuencia se acerca, no se corrige
Después de 1000 monedas, la proporción de caras ronda 0,5. Eso no pasa porque las cecas «compensen» a las caras de más. Pasa porque una diferencia de 10 pesa mucho en 50 tiros y casi nada en 1000. La moneda no tiene memoria.

## Esperanza de una rifa
500 números a $1.000, un premio de $200.000. Lo recaudado: 500.000. En promedio, cada número «devuelve» 200.000 : 500 = $400. De los 1000 que pagás, 600 son una donación. Está bien si es para el viaje de egresados. Está bien saberlo.

## Simulación
En un paquete de galletitas viene uno de seis imanes, al azar. ¿Cuántos paquetes hay que comprar para juntar los seis? Simulalo con un dado: tirá hasta que salgan todos los números y anotá cuántos tiros hiciste. Repetilo 20 veces y promediá. Vas a rondar los 15. ¿Por qué el último cuesta tanto más que el primero?

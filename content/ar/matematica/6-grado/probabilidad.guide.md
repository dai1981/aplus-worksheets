## Una moneda y un dado
En un juego se tira una moneda y un dado. Ganás si sale cara **y** un número mayor que 4. ¿Qué tan difícil es?

Por cada lado de la moneda hay 6 resultados del dado: 2 × 6 = 12 casos. Los que ganan: cara con 5 y cara con 6. **{2/12} = {1/6}**.

| | 1 | 2 | 3 | 4 | 5 | 6 |
| cara | no | no | no | no | sí | sí |
| ceca | no | no | no | no | no | no |

Una tabla de doble entrada muestra todo de un vistazo.

## Una escala de 0 a 1
La probabilidad se puede dar como fracción, decimal o porcentaje: {1/4} = 0,25 = 25 %. Si te da 1,3 o −0,2, hay un error en la cuenta.

La suma de las probabilidades de *todos* los resultados es 1. En una ruleta con rojo 0,5, azul 0,3 y verde ▢, el verde tiene 0,2.

## Con y sin devolver
!ptree R:3/5 A:2/5 ; R:2/4 A:2/4 ; R:3/4 A:1/4 | Saco dos bolitas sin devolver la primera

En una bolsa hay 3 rojas y 2 azules. Saco una y **no** la devuelvo. Para la segunda quedan 4. Los números de la segunda rama cambian según lo que salió.

::: Dos rojas seguidas
? Sin devolver.
Primera: {3/5}. Segunda, si la primera fue roja: {2/4}.
{3/5} × {2/4} = {6/20}
= {3/10}, 30 %
:::

Seguir usando {3/5} en la segunda es como si la bolita hubiera vuelto sola. <!--wrong-->

## Lo contrario
P(no pasa) = 1 − P(pasa). ¿Probabilidad de que en una familia con 3 hijos haya al menos una nena? Lo contrario: tres varones, {1/8}. Entonces, {7/8}. (Suponemos que nena y varón son igual de probables.)

## Calculada y experimental
Tirás una chinche al aire. ¿Cae de punta o de costado? No hay simetría: no se puede calcular contando casos. Hay que **probar**. Si en 200 tiradas cayó 126 veces de punta, la frecuencia relativa es 0,63. Esa es la mejor estimación que tenés.

Para un dado, en cambio, podés calcular y además probar. Cuanto más tirás, más se acerca la frecuencia al valor calculado.

## La falacia del que espera
«El 17 no sale hace meses, ya le toca». Cada sorteo empieza de cero. Los números no se enteran de lo que pasó. Muchos negocios de apuestas viven de que la gente crea lo contrario, y están armados para que a la larga gane siempre la casa.

## Piedra, papel o tijera
Hacé el árbol de los 9 resultados posibles entre dos jugadores. ¿Es justo? En 3 gana uno, en 3 el otro y en 3 empatan. Ahora agregá dos gestos inventados. ¿Quién le gana a quién para que **siga siendo justo**? Cada gesto tiene que ganarle a dos y perder con dos. Jugalo 50 veces, anotá y compará las frecuencias con lo que calculaste. ¿Hay alguien que no juega al azar?

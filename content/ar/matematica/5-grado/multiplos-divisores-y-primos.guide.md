## Armar bolsitas iguales
Para una feria del plato hay 24 empanaditas y 36 pastelitos. Se quieren hacer bandejas todas iguales, sin que sobre nada. ¿Cuántas bandejas, como máximo?

El número de bandejas tiene que dividir a 24 y también a 36.

- Divisores de 24: 1, 2, 3, 4, 6, 8, **12**, 24
- Divisores de 36: 1, 2, 3, 4, 6, 9, **12**, 18, 36

El más grande que está en las dos listas es 12. Salen **12 bandejas** con 2 empanaditas y 3 pastelitos. Ese es el *divisor común mayor*, el **m.c.d.**

## Volver a encontrarse
Un colectivo pasa cada 12 minutos y otro cada 18. Salieron juntos a las 8:00. ¿Cuándo vuelven a salir juntos?

Múltiplos de 12: 12, 24, **36**. De 18: 18, **36**. A los 36 minutos, a las 8:36. Es el *múltiplo común menor*, el **m.c.m.**

## ¿Cuál de los dos necesito?
| Pista del problema | Busco |
| repartir, cortar en partes iguales lo más grandes posible | m.c.d. |
| coincidir, volver a pasar juntos | m.c.m. |

Otra pista: el m.c.d. nunca es mayor que los números. El m.c.m. nunca es menor.

## Los átomos de los números
Un número **primo** tiene exactamente dos divisores: 1 y él mismo. 2, 3, 5, 7, 11, 13, 17, 19, 23… El 2 es el único par.

El **1 no es primo**: tiene un solo divisor. Y 9 no es primo aunque sea impar: 3 × 3.

Cualquier número mayor que 1 se arma multiplicando primos. Para 60:

!tree 60(6(2,3),10(2,5)) | 60 = 2 × 2 × 3 × 5

Si empezás con 4 × 15 en lugar de 6 × 10, llegás a los mismos primos. Probalo.

## Criterios para no dividir
::: ¿Por qué números se puede dividir 4095?
? Probamos 2, 3, 5, 9 y 10.
Termina en 5: por 5, sí. Por 2 y por 10, no.
Suma de cifras: 4 + 0 + 9 + 5 = 18.
18 está en la tabla del 3 y en la del 9.
= por 3, por 5 y por 9
:::

Mirar la última cifra **no** sirve para el 3. 13 termina en 3 y no es múltiplo de 3. <!--wrong-->

## ¿97 es primo?
Probá con los primos chicos: 2 no, 3 no (9 + 7 = 16), 5 no, 7 no (7 × 13 = 91, 7 × 14 = 98). ¿Hay que seguir con 11? No: 11 × 11 = 121 ya se pasa. **Es primo.**

## La criba
Escribí los números del 2 al 100. Dejá el 2 y tachá todos sus múltiplos. Dejá el 3 y tachá los suyos. Seguí con el 5 y el 7. Los que sobreviven son los 25 primos menores que 100. ¿Ves parejas que se llevan 2, como 11 y 13? Se llaman *primos gemelos*. ¿Cuántas encontrás?

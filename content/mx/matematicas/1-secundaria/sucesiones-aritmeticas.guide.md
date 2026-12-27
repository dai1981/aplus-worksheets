## Fila de mesas
En una kermés juntan mesas cuadradas en fila. En una mesa caben 4 personas; en dos juntas, 6; en tres, 8. ¿Y en 25?

!draw 330 90 ; r 30 30 34 34 Y ; o 47 18 6 B ; o 47 76 6 B ; o 18 47 6 B ; o 76 47 6 B ; r 150 30 34 34 Y ; r 184 30 34 34 Y ; o 167 18 6 B ; o 201 18 6 B ; o 167 76 6 B ; o 201 76 6 B ; o 138 47 6 B ; o 230 47 6 B | Cada mesa aporta 2 lugares; las puntas, otros 2

Arriba y abajo hay 2 por mesa; en las puntas, siempre 2. Regla: **2n + 2**. Con 25 mesas, 52. La fórmula salió de *mirar*, no de una receta.

## Dos personas, dos fórmulas
Alguien más dice: “la primera tiene 4 y cada nueva agrega 2”: 4 + 2(n − 1). ¿Quién tiene razón? Quita el paréntesis: 4 + 2n − 2 = 2n + 2. Las dos. Son expresiones **equivalentes**.

## Leer la regla
En dn + b, d es el tamaño del salto y b es lo que habría en el lugar 0. Para 5, 8, 11, 14: salto 3 y antes del 5 iría un 2. Regla 3n + 2.

| Sucesión | Salto | Lugar 0 | Regla |
| 7, 12, 17 | 5 | 2 | 5n + 2 |
| 1, 5, 9 | 4 | −3 | 4n − 3 |
| 20, 17, 14 | −3 | 23 | −3n + 23 |

Las que bajan también son aritméticas: su salto es negativo.

## Preguntas hacia atrás
::: ¿Está el 200?
? ¿200 pertenece a la sucesión 4n − 3?
4n − 3 = 200.
4n = 203 y 203 ÷ 4 no es entero.
= No pertenece. El más cercano es 201, en el lugar 51
:::

Una posición no puede ser 50.75. Si n no sale entera, el número no está.

## La gráfica son puntos en fila
!xy 12 2 A,1,4 B,2,6 C,3,8 D,4,10 | Los puntos de 2n + 2: suben 2 por cada paso

Los puntos quedan alineados. No los unimos: no existe la mesa 2.5.

## Lo que no es aritmético
1, 2, 4, 8 duplica: los saltos son 1, 2, 4. 1, 4, 9, 16 tiene saltos 3, 5, 7. Para decidir, calcula **todas** las diferencias, no solo la primera.

## Sumar cien números en segundos
¿Cuánto es 1 + 2 + … + 100? Empareja 1 con 100, 2 con 99… Hay 50 parejas de 101: 5 050. Una anécdota muy repetida cuenta que Gauss lo hizo de niño.

## Fábrica de patrones
Diseñen con palitos una figura que crezca (casitas unidas, triángulos en fila, hexágonos). Dibujen los tres primeros pasos y escondan la regla. Otro equipo debe encontrarla y explicar **en el dibujo** de dónde sale cada número: “el 5 son los palitos nuevos, el 1 es el de la orilla”. ¿Con 200 palitos hasta qué figura se llega y cuántos sobran?

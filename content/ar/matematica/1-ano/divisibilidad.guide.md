## Tres boyas y un faro
En la entrada de un puerto, una boya titila cada 6 segundos, otra cada 10 y el faro cada 15. Acaban de encenderse los tres. ¿Cuándo vuelve a pasar?

Se puede hacer la lista de cada uno. Con números más grandes, sería eterno. La herramienta de este año es mirar los números **por dentro**: 6 = 2 · 3, 10 = 2 · 5, 15 = 3 · 5. Un número que contenga a los tres necesita un 2, un 3 y un 5. Son **30 segundos**.

## La factorización es única
!tree 360(36(4(2,2),9(3,3)),10(2,5)) | 360 = 2³ · 3² · 5

Empezá por 18 · 20, por 8 · 45 o por donde quieras: siempre terminás con los mismos primos. Es una propiedad tan importante que tiene nombre, *teorema fundamental de la aritmética*. Por eso el 1 no se cuenta como primo: si lo fuera, podrías agregar unos sin fin y la descomposición dejaría de ser única.

## Leer divisores sin dividir
Con 360 = 2³ · 3² · 5 a la vista:

- ¿12 es divisor? 12 = 2² · 3. Sí, está adentro.
- ¿16? 16 = 2⁴. No alcanza: solo hay tres doses.
- ¿Cuántos divisores tiene? Para el 2 puedo elegir 0, 1, 2 o 3 veces; para el 3: 0, 1 o 2; para el 5: 0 o 1. 4 · 3 · 2 = **24**.

## m.c.d. y m.c.m. con exponentes
::: 360 y 84
? 84 = 2² · 3 · 7
Comunes, con el menor exponente: 2² · 3 = 12
Todos, con el mayor: 2³ · 3² · 5 · 7 = 2520
= m.c.d. 12 y m.c.m. 2520
:::

¿Por qué el menor exponente? Porque un divisor común no puede tener *más* doses que el que menos tiene.

## Un camino antiguo: Euclides
Para números difíciles de factorizar, dividí y quedate con los restos. 391 y 221: 391 = 1 · 221 + 170; 221 = 1 · 170 + 51; 170 = 3 · 51 + 17; 51 = 3 · 17 + 0. El último resto distinto de cero, **17**, es el m.c.d.

## Restos en la vida real
D = d · c + r, con r menor que d. Si hoy es miércoles, ¿qué día será dentro de 100? 100 = 7 · 14 + 2. Dos días después: viernes. El dígito verificador de los códigos de barras y del CUIL también se calcula con restos.

## Afirmaciones para discutir
| Afirmación | ¿Vale siempre? |
| Si un número es múltiplo de 6, es par | sí |
| Si es múltiplo de 4 y de 6, lo es de 24 | no: 12 |
| La suma de dos impares es par | sí |
| Todo impar es primo | no: 9 |

Para mostrar que es falsa alcanza **un** contraejemplo. Para mostrar que es verdadera, ni mil ejemplos: hace falta una razón. ¿Por qué la suma de dos impares es par? Cada impar es un par más 1; los dos unos forman otro par.

## Conjetura de sobremesa
Goldbach sospechó en 1742 que todo número par mayor que 2 es suma de dos primos. 28 = 11 + 17. 100 = 3 + 97. Nadie encontró un contraejemplo y nadie lo pudo demostrar. Probá con todos los pares hasta 60 y contá de cuántas maneras se puede. ¿Ves alguna tendencia?

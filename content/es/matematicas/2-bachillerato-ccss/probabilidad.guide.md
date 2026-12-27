## Elige el soporte adecuado
| El enunciado da… | Dibuja |
| «y», «o», «ninguno» | diagrama de Venn |
| porcentajes dentro de grupos | árbol |
| recuentos de dos cualidades | tabla |

Muchos ejercicios admiten los tres. El árbol y la tabla son la **misma** información colocada de otra manera.

## Un árbol completo
::: Tres proveedores de fruta
? El 50 % viene de Murcia, el 30 % de Lleida y el 20 % de Huelva. Llega en mal estado el 2 %, el 3 % y el 6 %.
Total: 0,5 · 0,02 + 0,3 · 0,03 + 0,2 · 0,06
0,010 + 0,009 + 0,012 = 0,031
¿De Huelva, si está mala? 0,012 : 0,031
= 3,1 % en mal estado; Huelva, 38,7 %
:::

Huelva solo envía el 20 % de la fruta y causa casi el 39 % de los problemas. Esa es la información que da Bayes: cómo se **reparte la culpa**. (Datos inventados.)

Las ramas que salen de un mismo punto suman 1. Compruébalo antes de calcular.

## Leer con lupa
- «El 8 % de los clientes devuelve» → P(D).
- «El 8 % de los clientes *online* devuelve» → P(D | O).
- «El 8 % son clientes online que devuelven» → P(D ∩ O).

Tres frases parecidas, tres lugares distintos en el árbol: resultado, rama, camino.

## Con una incógnita
P(A) = 0,6, P(A ∪ B) = 0,8 y A, B independientes. ¿P(B)? Llamo x: 0,6 + x − 0,6x = 0,8 → 0,4x = 0,2 → x = **0,5**.

Si en cambio fueran incompatibles, x = 0,2. La palabra lo cambia todo.

## Independientes contra incompatibles
Incompatibles: si pasa uno, el otro **no puede** pasar. Eso es muchísima información, así que (con probabilidades no nulas) *nunca* son independientes.

Independientes: saber uno no cambia el otro. P(B | A) = P(B).

## De Morgan y diferencias
P(A) = 0,45, P(B) = 0,35, P(Ā ∩ B̄) = 0,4. Unión: 1 − 0,4 = 0,6. Intersección: 0,45 + 0,35 − 0,6 = 0,2. Solo A: 0,25. Exactamente uno: 0,25 + 0,15 = **0,4**.

Y P(Ā | B̄) = 0,4 : 0,65 ≈ 0,615. El contrario de una condicionada se calcula manteniendo la condición: P(Ā | B) = 1 − P(A | B). No sirve cambiar la barra de lado.

## Repetir intentos
Una persona aprueba el teórico de conducir con probabilidad 0,7 cada vez. ¿Aprobará en tres intentos como mucho? 1 − 0,3³ = **0,973**. Se supone independencia; en la vida real, estudiar entre medias lo cambia.

## El problema de Monty Hall
Tres puertas: un coche y dos cabras. Eliges una. El presentador, que sabe dónde está el coche, abre **otra** con una cabra y te deja cambiar. ¿Te conviene? Haz 40 partidas con tres cartas: 20 cambiando y 20 sin cambiar. Luego dibuja el árbol y explica el {2/3}. ¿Qué pasaría si el presentador abriera al azar y saliera cabra por casualidad?

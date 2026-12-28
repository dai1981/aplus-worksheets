## Contestar al azar
Un examen tiene 10 preguntas de 4 opciones y se aprueba con 6. ¿Se puede aprobar sin saber nada? Cada respuesta es un experimento con dos resultados: acierto (0,25) o no (0,75). Repetido 10 veces, sin que una influya en otra. Eso es una **binomial**: B(10; 0,25).

La probabilidad de 6 o más es de alrededor de 0,02. Una en cincuenta.

## Cuatro requisitos
1. Número **fijo** de intentos, n.
2. Dos resultados posibles.
3. La misma p en todos.
4. Independencia.

| Situación | ¿Binomial? |
| 20 dados, contar seises | sí |
| tirar hasta que salga un 6 | no: n no es fijo |
| sacar 5 cartas de un mazo sin reponer | no: p cambia |
| preguntar a 100 personas de un país | casi: cambia muy poco |

## La fórmula se construye
¿Exactamente 2 aciertos en 5? Un caso concreto: A A N N N, probabilidad 0,25² · 0,75³. ¿Cuántos ordenamientos hay? C(5; 2) = 10. Total: 10 · 0,0625 · 0,4219 ≈ 0,264.

Olvidar el número combinatorio es calcular **un solo** orden. <!--wrong-->

::: Penales
? Una jugadora convierte el 70 %. Patea 6. ¿Probabilidad de 5 o más?
P(5) = 6 · 0,7⁵ · 0,3 ≈ 0,3025
P(6) = 0,7⁶ ≈ 0,1176
= 0,42
:::

## Palabras que cambian la cuenta
- *al menos 2*: 2, 3, 4… Conviene 1 − P(0) − P(1).
- *como máximo 2*: 0, 1, 2.
- *más de 2*: 3, 4… No incluye el 2.
- *entre 2 y 4*: aclará si incluye los extremos.

## Media y desvío
μ = np. De 6 penales, 4,2 en promedio. σ = √(npq) = √1,26 ≈ 1,12. La media no tiene por qué ser un resultado posible.

Para que haya valores «raros», mirá más allá de μ ± 2σ.

## Forma
!graph 10 30 0:6 1:19 2:28 3:25 4:15 5:6 6:2 | B(10; 0,25), en porcentaje: el pico está cerca de np = 2,5

Con p = 0,5 es simétrica. Con p chica, se corre a la izquierda. Al crecer n, se parece cada vez más a una campana: la **normal**.

## Controlar un lote
Un proveedor dice que solo 5 % de sus piezas falla. Revisás 20 y encontrás 4. Si dijera la verdad, P(4 o más) ≈ 0,016. No es imposible, pero es muy sospechoso. Este razonamiento, *suponer algo y ver qué tan raro resulta lo observado*, es la base de los test de hipótesis.

## ¿Cuántas veces hay que intentar?
Probabilidad de éxito 0,1. ¿Cuántos intentos para tener más de 90 % de lograr al menos uno? 1 − 0,9ⁿ > 0,9, 0,9ⁿ < 0,1, n > 21,85: **22**. No 10.

## Máquina de Galton
Clavá chinches en un cartón en forma de triángulo y dejá caer bolitas. En cada chinche van a un lado o al otro. Contá en qué casillero terminan 100 bolitas. Con 5 filas, compará con 100 veces la B(5; 0,5): 3, 16, 31, 31, 16, 3. ¿Qué pasa si inclinás el cartón? ¿Qué parámetro cambiaste?

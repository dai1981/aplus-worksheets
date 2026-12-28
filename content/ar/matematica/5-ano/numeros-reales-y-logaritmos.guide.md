## Magnitud 7 contra magnitud 5
¿Cuántas veces más energía libera un sismo de magnitud 7 que uno de 5? No el 40 % más. Por cada punto, la energía se multiplica por 10^(1,5), unas 32 veces. Dos puntos: 10³ = **1000 veces**. Los sismólogos usan una escala *logarítmica* porque los fenómenos que miden abarcan muchísimos órdenes de magnitud.

## Un logaritmo es un exponente
logᵦ x = y quiere decir bʸ = x. Con eso solo se resuelve casi todo.

| Escrito así | Equivale a | Resultado |
| log₂ x = −3 | 2⁻³ = x | {1/8} |
| 2 = logₓ 49 | x² = 49 | 7 |
| log₉ 27 = y | 9ʸ = 27 | 1,5 |

En la segunda, −7 queda afuera: la base tiene que ser positiva y distinta de 1.

## Desarmar y armar
::: Con log a = 2 y log b = −1
? ¿Cuánto vale log de (a³√b : 100)?
3 · log a + 0,5 · log b − log 100
6 − 0,5 − 2
= 3,5
:::

Un producto se vuelve suma, un cociente resta, un exponente baja multiplicando. Pero log a · log b **no** es log(a · b), y (log a)² no es log a². <!--wrong-->

## Ecuaciones: comprobar es obligatorio
log(x − 1) + log(x + 2) = 1. Junto: (x − 1)(x + 2) = 10. x² + x − 12 = 0: x = 3 o x = −4. Con −4 habría que calcular log(−5). No existe. Solución: **3**.

¿Por qué apareció la falsa? Porque al juntar los logaritmos se perdió la condición de que cada argumento fuera positivo por separado.

## Exponenciales con bases distintas
3ˣ = 5ˣ⁻¹. Logaritmo a los dos lados: x · log 3 = (x − 1) · log 5. x = log 5 : (log 5 − log 3) ≈ 3,15. Reemplazá para comprobar: los dos lados dan casi 31,9.

## Racionalizar con conjugado
{4//√5 − 1} = {4(√5 + 1)//4} = √5 + 1. {√3 − √2//√3 + √2} = (√3 − √2)² = 5 − 2√6. Vale 0,101. El segundo es un buen ejercicio de cuadrado de una resta.

## El número e
Si $1 crece al 100 % anual, capitalizando una vez llega a $2; dos veces, a 1,5² = 2,25; doce, a 2,613; mil, a 2,717. No crece sin fin: se acerca a **e ≈ 2,71828**. Su logaritmo, ln, es el favorito del cálculo porque simplifica las derivadas.

## Carbono 14
La cantidad se reduce a la mitad cada 5730 años. Un hueso conserva el 30 %: 0,5^(t/5730) = 0,3. t = 5730 · log 0,3 : log 0,5 ≈ **9950 años**. En la Cueva de las Manos, en Santa Cruz, hay pinturas de más o menos esa época; se fecharon con esta idea aplicada a restos cercanos.

## Tu propia escala
Buscá la intensidad de diez sonidos en decibeles: un susurro, una clase, un recital, una turbina. Convertí las diferencias a «veces más intenso». ¿Cuántas veces más intenso es un recital de 110 dB que una charla de 60? Averiguá a partir de cuántos dB hay riesgo para el oído y por cuánto tiempo. Hacé un cartel con dos escalas, la común y la logarítmica. ¿En cuál se puede dibujar todo?

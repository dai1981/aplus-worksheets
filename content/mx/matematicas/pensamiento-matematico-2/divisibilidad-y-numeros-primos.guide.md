## El guardián de tu tarjeta
Si tecleas mal un dígito de una tarjeta, la página lo rechaza al instante, sin consultar al banco. ¿Cómo lo sabe? El último número es un **dígito verificador**: se calcula a partir de los demás. En los libros pasa igual. Un ISBN de 13 cifras cumple esto: suma las de lugar impar, más el triple de las de lugar par, y el total debe ser **múltiplo de 10**.

::: ¿ISBN válido?
? 978-607-0-00000-? Usemos 9 7 8 6 0 7 0 0 0 0 0 0 y falta el último.
Lugares impares: 9 + 8 + 0 + 0 + 0 + 0 = 17.
Lugares pares: 7 + 6 + 7 + 0 + 0 + 0 = 20; el triple son 60.
17 + 60 = 77; falta para 80.
= Dígito verificador 3
:::

El 978 inicial identifica a los libros y 607 es uno de los prefijos de México. Los medicamentos y muchos productos también llevan códigos con control.

## La criba: cazar primos
Escribe del 2 al 60. Tacha los múltiplos de 2 (menos el 2), de 3, de 5 y de 7. Lo que sobrevive es primo. ¿Por qué parar en 7? Porque √60 ≈ 7.7: si un número menor que 60 tuviera dos factores mayores que 7.7, su producto pasaría de 60.

Para saber si 157 es primo prueba 2, 3, 5, 7 y 11. Nada más: 13² = 169.

## Criterios con motivo
¿Por qué funciona el del 3? 471 = 4 × 100 + 7 × 10 + 1 = 4 × 99 + 7 × 9 + (4 + 7 + 1). Los primeros trozos son múltiplos de 9. Solo decide 4 + 7 + 1 = 12: múltiplo de 3, no de 9.

Para el 4, mira las dos últimas cifras; para el 8, las tres últimas; para el 11, resta sumas alternadas: 9 1 8 1 9 → (9 + 8 + 9) − (1 + 1) = 24, no es múltiplo.

## Nunca se acaban
Euclides lo demostró. Supón que la lista completa fuera 2, 3 y 5. Multiplica y suma uno: 31. Al dividir 31 entre 2, 3 o 5 siempre **sobra 1**. Entonces 31 tiene algún factor primo que no estaba en la lista. Con cualquier lista finita pasa lo mismo. Contradicción: son infinitos.

Ojo: el resultado no siempre es primo. 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30 031 = 59 × 509. Pero 59 y 509 son **nuevos**.

## ¿Cuántos divisores?
72 = 2³ × 3². Cada divisor elige cuántos 2 (de 0 a 3) y cuántos 3 (de 0 a 2): 4 × 3 = 12 divisores.

## Candados de internet
Multiplicar dos primos de trescientas cifras le toma un instante a una computadora. Hacer el camino contrario, encontrarlos a partir del producto, no se sabe hacer en un tiempo razonable. En esa diferencia se apoya el sistema RSA, que protege mensajes y compras. Inténtalo: 61 × 53 lo haces rápido; factorizar 3 233 cuesta mucho más.

## Preguntas abiertas
¿Hay infinitas parejas de primos que difieren en 2, como 11 y 13 o 59 y 61? Nadie lo sabe todavía. ¿Todo par mayor que 2 es suma de dos primos? Se cree, sin demostración: la conjetura de Goldbach.

## Laboratorio de códigos
Consigan cinco libros y comprueben su ISBN. Luego cambien una cifra a propósito: ¿lo detecta? Intercambien dos cifras vecinas: ¿siempre lo detecta? (Prueben con 1 y 6, que difieren en 5.) Diseñen después un dígito verificador para el número de control de su escuela y expliquen qué errores atrapa y cuáles se le escapan.

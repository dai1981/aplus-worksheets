## ¿Cuántos días faltan?
Un video tiene 1000 vistas y se duplican cada día. ¿Cuándo llega al millón? 1000 · 2ᵗ = 1.000.000, o sea 2ᵗ = 1000. ¿Qué exponente hay que ponerle al 2 para obtener 1000? 2⁹ = 512 y 2¹⁰ = 1024. Casi 10 días.

Esa pregunta, *¿qué exponente?*, tiene nombre: **logaritmo**. log₂ 1000 ≈ 9,97.

## Tres operaciones con los mismos números
| Busco | Se escribe | Vale |
| el resultado | 2⁵ | 32 |
| la base | ⁵√32 | 2 |
| el exponente | log₂ 32 | 5 |

Raíz y logaritmo son las dos inversas de la potencia. En la suma hay una sola, porque da igual el orden. Aquí no: 2⁵ no es 5².

## Calcular pensando
- log₃ 81 = 4
- log₅ 0,2 = −1, porque 5⁻¹ = 0,2
- log₄ 8 = 1,5: 4 = 2² y 8 = 2³, entonces 2y = 3
- log₇ 1 = 0
- log₂ (−8) no existe: ninguna potencia de 2 da negativo

## Las propiedades vienen de los exponentes
Si 10ᵃ · 10ᵇ = 10ᵃ⁺ᵇ, entonces al multiplicar números sus logaritmos **se suman**.

::: Con log 2 ≈ 0,30 y log 3 ≈ 0,48
? ¿Cuánto es log 12? ¿Y log 5?
12 = 2² · 3: 2 · 0,30 + 0,48 = 1,08
5 = 10 : 2: 1 − 0,30 = 0,70
= 1,08 y 0,70
:::

Lo que **no** existe es una regla para log(a + b). log(2 + 3) = 0,70 y log 2 + log 3 = 0,78. <!--wrong-->

## Cambio de base
La calculadora tiene log (base 10) y ln (base e). Para otra: log₂ 50 = log 50 : log 2 ≈ 1,699 : 0,301 ≈ 5,64. Control: 2⁵ = 32 y 2⁶ = 64. Está bien entre 5 y 6.

## Escalas que comprimen
**Sismos:** cada punto de magnitud equivale a una onda 10 veces mayor y a unas 32 veces más energía. **Sonido:** + 10 decibeles es 10 veces más intensidad. **pH:** un pH 4 es 10 veces más ácido que uno de 5. Sin logaritmos habría que hablar de millones a cada rato.

## Radicales: racionalizar
{12//√6} = {12√6//6} = 2√6. {3//√7 − 2} se multiplica por √7 + 2: {3(√7 + 2)//7 − 4} = √7 + 2. ¿Para qué? Para comparar y sumar expresiones exactas sin decimales.

## Exponentes fraccionarios
8^(2/3): primero la raíz cúbica (2) y después el cuadrado (4). Al revés, 64 y su raíz cúbica, también 4. Empezar por la raíz deja números más chicos. 16^(−3/4) = {1/8}.

## Regla de cálculo de papel
Antes de las calculadoras se multiplicaba con dos reglas. En dos tiras iguales de 20 cm marcá 1 al comienzo y cada número n a 20 · log n cm: el 2 a 6 cm, el 3 a 9,5, el 5 a 14, el 10 a 20. Corré una hasta que su 1 quede sobre el 2 de la otra. ¿Qué hay enfrente del 3? El 6. Explicá con una propiedad por qué funciona. Con esto se diseñaron puentes y cohetes.

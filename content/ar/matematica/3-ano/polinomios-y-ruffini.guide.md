## Un atajo para una cuenta larga
¿Cuánto vale P(x) = 2x³ − 5x² + 3x − 7 cuando x = 4? Se puede elevar, multiplicar y sumar. O anidar: ((2 · 4 − 5) · 4 + 3) · 4 − 7. Hacelo de adentro hacia afuera: 3, 15, 53. **P(4) = 53.** Tres multiplicaciones en vez de seis.

Mirá los números que fueron apareciendo: 2, 3, 15, 53. Son exactamente los de la regla de Ruffini.

## Ruffini paso a paso
| | x³ | x² | x | nro. |
| P | 2 | −5 | 3 | −7 |
| × 4 | | 8 | 12 | 60 |
| suma | 2 | 3 | 15 | 53 |

Cociente: 2x² + 3x + 15. Resto: 53. Que el resto coincida con P(4) no es casualidad: es el **teorema del resto**. Si P(x) = (x − 4) · C(x) + R, al poner x = 4 el paréntesis se anula y queda R.

## Cuidado con los huecos y con el signo
x³ − 2x + 5 tiene coeficientes 1, **0**, −2, 5. Sin el 0, la tabla entera se corre. <!--wrong-->

Para dividir por x + 3 se usa **−3**, porque x + 3 = x − (−3). Y Ruffini solo sirve para divisores de la forma x − a. Para dividir por x² + 1, hace falta la división larga.

## Factorizar es encontrar raíces
::: P(x) = x³ − 2x² − 5x + 6
? Las raíces enteras posibles dividen al 6: ± 1, ± 2, ± 3, ± 6.
P(1) = 1 − 2 − 5 + 6 = 0
Ruffini con 1: queda x² − x − 6
x² − x − 6 = (x − 3)(x + 2)
= (x − 1)(x − 3)(x + 2)
:::

¿Por qué dividen al término independiente? Porque al multiplicar los tres números sueltos, (−1) · (−3) · 2, tiene que dar 6.

!fn -3 4 -8 10 1 2 x*x*x-2*x*x-5*x+6 .A,-2,0 .B,1,0 .C,3,0 | Cada factor es un cruce con el eje x

## Antes que nada, factor común
2x³ − 18x: sacá 2x primero. 2x(x² − 9) = 2x(x − 3)(x + 3). Buscar raíces sin haber sacado factor común complica todo.

## Raíces dobles
(x − 2)² se anula en 2 dos veces. El gráfico toca el eje y rebota, en lugar de cruzarlo.

## Usar el teorema al revés
¿Para qué valor de k es divisible x³ + kx − 10 por x − 2? P(2) = 0: 8 + 2k − 10 = 0, k = 1. Sin dividir nada.

## Expresiones racionales
{x² − 9//x² + 3x} = {(x − 3)(x + 3)//x(x + 3)} = {x − 3//x}. Se simplifican **factores**. Y no hay que perder de vista que x no puede ser 0 ni −3.

## Diseñar un polinomio
Elegí tres raíces, por ejemplo −1, 2 y 5. Armá el producto y desarrollalo. Dibujalo en una app de gráficos: ¿corta donde esperabas? Multiplicá todo por −1 y por 3. ¿Qué cambia y qué no? Pasale a alguien solo la forma desarrollada y desafialo a encontrar tus raíces.

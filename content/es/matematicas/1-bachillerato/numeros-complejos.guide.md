## Una puerta que se abrió por necesidad
En el siglo XVI, Cardano y Bombelli resolvían ecuaciones de tercer grado. A veces, para llegar a una solución perfectamente **real** había que pasar por raíces de números negativos. Bombelli decidió seguir calculando como si nada. Funcionó.

El número i cumple i² = −1. Con él, *toda* ecuación polinómica de grado n tiene n soluciones, contando las repetidas. Es el teorema fundamental del álgebra.

## Un plano en lugar de una recta
!xy4 5 A,3,2 B,3,-2 C,-4,1 D,0,3 | A = 3 + 2i, B = 3 − 2i, C = −4 + i, D = 3i.

- El **conjugado** es el reflejo en el eje real: A y B.
- El **opuesto** es la media vuelta.
- El **módulo** es la distancia al origen.
- z · z̄ = a² + b², siempre real. Por eso el conjugado sirve para dividir.

## Dividir
::: {(3 + i)//(1 − 2i)}
? Multiplico arriba y abajo por 1 + 2i.
Arriba: 3 + 6i + i + 2i² = 1 + 7i
Abajo: 1² + 2² = 5
= {1/5} + {7/5}i
:::

El error frecuente es dejar el 2i² como +2. Sustituye i² por −1 **en cuanto** aparezca.

## Potencias de i: un reloj de cuatro horas
!cycle 1 ; i ; −1 ; −i | Multiplicar por i es girar 90°.

Divide el exponente entre 4 y mira el resto. i²⁰²⁷: 2027 = 4 · 506 + 3 → i³ = **−i**.

## Forma polar: girar y estirar
| Operación | Módulos | Argumentos |
| producto | se multiplican | se suman |
| cociente | se dividen | se restan |
| potencia n | elevado a n | por n |
| raíz n-ésima | raíz | entre n, más vueltas |

(1 + i)¹⁰ en binómica es un tormento. En polar: módulo (√2)¹⁰ = 32, argumento 10 · 45° = 450°, o sea 90°. Resultado, **32i**.

## Cuidado con el argumento
La calculadora da el arco tangente solo entre −90° y 90°. Para z = −1 + √3 i, tg α = −√3 y responde −60°. Pero el punto está en el **segundo** cuadrante: α = 120°. Dibuja siempre el afijo.

## Raíces: polígonos regulares
Las raíces cúbicas de 8 tienen módulo 2 y argumentos 0°, 120° y 240°. Son 2, −1 + √3 i y −1 − √3 i. Forman un **triángulo equilátero**. Las raíces cuartas, un cuadrado. Las n-ésimas, un polígono de n lados centrado en el origen.

Si tus tres raíces no están repartidas por igual, algo falla.

## Ecuaciones de segundo grado
x² − 4x + 13 = 0: Δ = 16 − 52 = −36. x = {(4 ± 6i)//2} = 2 ± 3i. Con coeficientes reales, las soluciones complejas van **siempre** por parejas conjugadas.

## El conjunto de Mandelbrot
Elige un complejo c. Empieza en z = 0 y repite: z → z² + c. Si el módulo pasa de 2, se escapa. Haz a mano cuatro pasos con c = 1, con c = −1 y con c = i. ¿Cuáles se quedan? Píntalos de negro. Con una hoja de cálculo o un programa corto y miles de valores de c aparece la figura fractal más famosa del mundo.

## Velocidad en un instante
Un coche recorre s(t) = 5t² metros. Entre 2 y 3 s: (45 − 20) : 1 = 25 m/s. Entre 2 y 2,1: 20,5. Entre 2 y 2,01: 20,05. En **t = 2**, justo 20 m/s.

Esa cifra a la que se acercan las medias es la derivada. El velocímetro del coche la enseña.

## La definición, al menos una vez
::: f(x) = x², en un punto cualquiera
? Cociente incremental.
{((x + h)² − x²)//h} = {(2xh + h²)//h}
Simplifico: 2x + h
Cuando h → 0, queda 2x
= f′(x) = 2x
:::

Hazla también con {1/x} y √x. Después usa las reglas con la conciencia tranquila.

## Antes de derivar, arregla
| Está así | Escríbelo así | Derivada |
| {5//x³} | 5x^−3 | −15x^−4 |
| √x | x^(1/2) | {1//(2√x)} |
| {(x² + 3x)//x} | x + 3 | 1 |
| ln(x⁵) | 5 ln x | {5/x} |

Un minuto de preparación convierte un cociente horrible en una potencia.

## Producto y cociente
(x² · eˣ)′ = 2x · eˣ + x² · eˣ = eˣ(x² + 2x). **No** es 2x · eˣ, el producto de las derivadas.

En el cociente hay una resta: primero la derivada de *arriba*. Si cambias el orden, cambia el signo.

## La cadena: de fuera hacia dentro
Piensa en muñecas rusas. sen(x² + 1): fuera, seno; dentro, x² + 1.

!flow derivo fuera: cos(x² + 1) ; por lo de dentro: 2x ; 2x · cos(x² + 1) | Lo de dentro no se toca al derivar lo de fuera.

Tres capas: ln(cos 3x) → {1//cos 3x} · (−sen 3x) · 3 = **−3 tg 3x**.

Olvidar el último factor (el 3) es el error más caro del curso. Pregunta siempre: «¿y la derivada de dentro?».

## La tangente
Para y = x³ − 2x en x = 2: punto (2, 4), pendiente 3 · 4 − 2 = 10. Recta: y = 10x − 16.

!fn -1 3 -6 14 1 4 x**3-2*x 10*x-16@1:3 .P,2,4 | Cerca de P, la curva y su tangente casi se confunden.

La tangente puede volver a cortar la curva en otra parte. Lo de «toca en un solo punto» solo vale para la circunferencia.

¿Dónde es la tangente paralela a y = x? Donde f′(x) = 1: 3x² = 3 → x = 1 y x = −1.

## Cuándo no hay derivada
Mira |x| en 0: por la izquierda la pendiente es −1; por la derecha, 1. Hay un **pico**. Continua, pero no derivable. Al revés sí: si es derivable, es continua.

## Estimar sin calculadora
√50 está cerca de √49 = 7. La derivada de √x en 49 es {1/14}. Al avanzar 1, sube más o menos {1/14} ≈ 0,071. √50 ≈ **7,071**. El valor real es 7,0711. La tangente es una máquina de aproximar: haz lo mismo con √101 y con 2,03⁵, y calcula el error.

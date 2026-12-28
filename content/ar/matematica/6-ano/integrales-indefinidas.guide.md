## Jugar al detective con las derivadas
La derivada de una función es 2x. ¿Cuál era la función? x². O x² + 7, o x² − 100. Todas tienen la misma derivada, porque las constantes desaparecen. Por eso la respuesta es una **familia**: x² + C.

!fn -3 3 -3 9 1 2 x^2 x^2+3 x^2-2 | Tres miembros de la familia: iguales, corridos en vertical

## Al revés de cada regla
| Integrando | Primitiva |
| xⁿ (n ≠ −1) | xⁿ⁺¹ : (n + 1) |
| 1 : x | ln x (con x en valor absoluto) |
| eˣ | eˣ |
| cos x | sen x |
| sen x | −cos x |
| 1 : (1 + x²) | arctg x |

Preparar antes de integrar: {3//√x} = 3x^(−1/2), primitiva 6√x. {x² + 1//x} = x + {1//x}, primitiva {x²//2} + ln |x|.

La integral de un producto **no** es el producto de las integrales. <!--wrong-->

## Comprobar es gratis
Derivá tu respuesta. Si vuelve el integrando, está bien. Ninguna otra parte del programa te da una verificación tan segura.

## Reconocer lo de adentro
Si aparece una función y, multiplicando, su derivada (o casi), es una cadena al revés.

::: ∫ x · (x² + 1)⁴ dx
? La derivada de x² + 1 es 2x. Tengo x: falta un 2.
Pongo el 2 y lo compenso con {1/2}.
{1/2} · {(x² + 1)⁵//5} + C
= {(x² + 1)⁵//10} + C
:::

Solo se compensan **constantes**. Si falta una x, no se puede agregar.

## Sustitución
∫ {eˣ//1 + eˣ} dx: u = 1 + eˣ, du = eˣ dx. Queda ∫ {1//u} du = ln(1 + eˣ) + C. No te olvides de cambiar el dx y de volver a x al final.

## Por partes
Sale de la derivada de un producto. ∫ u dv = uv − ∫ v du. Elegí como u lo que se simplifique al derivar: primero logaritmos, después potencias de x, y al final exponenciales o senos.

∫ ln x dx: u = ln x, dv = dx. x ln x − ∫ 1 dx = x ln x − x + C.

A veces hay que aplicarla dos veces (x² · eˣ), y a veces la integral original reaparece y se despeja (eˣ · cos x).

## Fracciones simples
{1//x² − 1} = {A//x − 1} + {B//x + 1}. Con x = 1, A = {1/2}; con x = −1, B = −{1/2}. Primitiva: {1/2} ln |x − 1| − {1/2} ln |x + 1| + C.

Si el grado de arriba es igual o mayor, primero dividí.

## Encontrar la C
F′(x) = 3x² − 4 y F(2) = 5: F = x³ − 4x + C, 8 − 8 + C = 5, C = 5. En física, C es la *posición inicial*. Una velocidad v = 10 − 9,8t dice cómo se mueve la piedra, pero no desde dónde salió.

## Inventar para entender
Escribí cinco funciones difíciles, derivalas y dale los resultados a otra persona para que integre. Marcá cuál método pide cada una. Buscá después e^(−x²): se demostró que su primitiva **no se puede escribir** con las funciones conocidas. ¿Cómo hacen entonces las tablas de la normal? Pista: áreas aproximadas.

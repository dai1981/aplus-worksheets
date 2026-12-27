## Las reglas ahorran límites
Calcular cada derivada con h → 0 sería eterno. Las reglas se demuestran una vez con el límite y se usan toda la vida. Conviene saber **por qué** son así, porque la intuición suele fallar.

## Producto: el rectángulo que crece por dos lados
Un cartel de base f y altura g. Si los dos crecen, el área gana una tira f′ × g y otra f × g′. La esquina es despreciable.

(f · g)′ = f′g + fg′. Prueba que f′ × g′ es falso: x · x² = x³, derivada 3x². Con la regla: 1 · x² + x · 2x = 3x². Con el atajo falso: 2x.

Ingreso = precio × cantidad. Si vendes 200 a $50, subes el precio $1 por mes y pierdes 3 clientes por mes: cambio del ingreso = 1 × 200 + 50 × (−3) = +50 pesos por mes.

## Cociente
{f′g − fg′//g²}. El signo menos toca a g′ porque, si el divisor crece, el resultado baja. Comprueba con {x³//x}, que es x²: {3x² · x − x³ · 1//x²} = 2x. Bien.

## Cadena: engranes
Si y cambia 3 veces más rápido que u, y u 4 veces más rápido que x, y cambia 12 veces más rápido que x. **Se multiplican**.

!flow x ; u: 4 veces más rápido ; y: 3 veces más que u ; y: 12 veces más que x | Engranes conectados

::: Paso a paso
? y = (x² + 3)⁵
Afuera: ( )⁵ → 5( )⁴, sin tocar lo de adentro.
Adentro: 2x.
= y′ = 10x(x² + 3)⁴
:::

La pista para usarla: hay un paréntesis, raíz o función con **algo más que x** adentro.

## Tabla mínima
| f | f′ | Nota |
| xⁿ | n·xⁿ⁻¹ | n puede ser −1 o {1/2} |
| sen x | cos x | en radianes |
| cos x | −sen x | cuidado con el signo |
| eˣ | eˣ | la única que se deriva y queda igual (salvo un factor) |
| ln x | {1/x} | x > 0 |

¿Por qué cos x es la derivada del seno? En 0 el seno sube con pendiente 1: cos 0 = 1. En la cima, pendiente 0: cos({π//2}) = 0. Después baja: coseno negativo.

## Reescribe antes de derivar
- {5//x²} = 5x⁻² → −10x⁻³. No hace falta cociente.
- √x = x^(1/2) → {1//2√x}.
- (x + 1)(x − 1) = x² − 1 → 2x. No hace falta producto.

Simplificar primero suele ser la mitad de la solución.

## Combinar reglas
y = x² · sen(3x). Producto por fuera, cadena dentro del segundo factor:
y′ = 2x · sen(3x) + x² · 3cos(3x).

Pregunta guía: *¿cuál es la última operación que harías al calcular?* Aquí, multiplicar: empieza con la regla del producto.

## Verifica con números
¿Dudas? Compara con {f(a + 0.001) − f(a)//0.001} en la calculadora. Para (x² + 3)⁵ en x = 1: la regla da 10 × 256 = 2 560; el cociente, cerca de 2 564. Buena señal.

## Torneo de reglas
Preparen 24 tarjetas con funciones y, sin derivar todavía, clasifíquenlas: potencia, producto, cociente, cadena, reescribir. Varias admiten dos caminos: hagan los dos y vean cuál es más corto. Después cada equipo inventa **una derivada con un error típico** para que otro lo encuentre y lo explique. Gana quien explique mejor, no quien termine antes.

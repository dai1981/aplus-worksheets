## Una palabra, tres miradas
La derivada es la pendiente de una tangente para el geómetra, la velocidad para el físico y la sensibilidad para el economista: *cuánto cambia el resultado si muevo un poquito la entrada*. Este año sumamos funciones más complicadas y una pregunta nueva: ¿dónde **no** existe?

## Elegir la regla antes de derivar
Preguntate cuál es la **última** operación que harías con la calculadora.

| Función | Última operación | Regla |
| x² · ln x | producto | producto |
| (x² + ln x)³ | potencia | cadena |
| ln(x²) | logaritmo | cadena (o simplificar) |
| {x²//ln x} | división | cociente |

ln(x²) = 2 ln x: derivada {2//x}. Simplificar antes evita la mitad de los errores.

## Cadena de tres eslabones
::: f(x) = e^(sen 2x)
? De afuera hacia adentro.
Exponencial: e^(sen 2x)
Seno: cos 2x
Lo de adentro: 2
= 2 cos 2x · e^(sen 2x)
:::

El exponente queda **intacto** en el primer paso. Escribir e^(cos 2x) es derivarlo donde no corresponde. <!--wrong-->

## Derivación logarítmica
xˣ no es una potencia (el exponente cambia) ni una exponencial (la base cambia). Tomá logaritmo: ln y = x ln x. Derivá: {y′//y} = ln x + 1. Entonces y′ = xˣ(ln x + 1).

## Derivación implícita
x² + y² = 25: 2x + 2y · y′ = 0, y′ = −{x//y}. En (3; 4), −{3/4}. Coincide con la geometría: la tangente es perpendicular al radio, cuya pendiente es {4/3}.

## Derivable y continua
Si es derivable, es continua. Al revés no: |x| es continua en 0 y tiene un pico.

Para que f(x) = ax² + 1 si x ≤ 1 y x³ + bx si x > 1 sea derivable: continuidad, a + 1 = 1 + b, o sea a = b. Derivadas laterales: 2a = 3 + b. De ahí, **a = b = 3**. Las dos condiciones hacen falta; igualar solo las derivadas podría dejar un salto.

## Recta tangente con condiciones
¿Dónde la tangente a y = x³ − 3x es paralela a y = 9x + 1? 3x² − 3 = 9, x = ± 2. Puntos (2; 2) y (−2; −2).

## Derivadas sucesivas y aproximación
Cerca de a, f(x) ≈ f(a) + f′(a)(x − a). √26 con a = 25: 5 + {1/10} = 5,1. El valor real, 5,099. Tres cifras exactas sin calculadora. Agregando la segunda derivada, mejor aún: es el comienzo de la serie de Taylor.

## Método de Newton
Para resolver f(x) = 0: elegí un x, trazá la tangente y mirá dónde corta el eje. Ese es tu nuevo x. Fórmula: x − f(x) : f′(x). Para √7, f(x) = x² − 7. Empezá en 3: 2,6667; 2,6458; 2,645751. **Cada paso duplica las cifras correctas.** Programalo en una planilla. Probalo con x³ − x − 2 y después empezá en un lugar donde f′ sea casi 0. ¿Qué pasa?

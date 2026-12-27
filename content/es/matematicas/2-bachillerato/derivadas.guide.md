## Derivable: sin saltos ni picos
Para que f sea derivable en a hacen falta dos cosas, en este orden:

1. Continua en a.
2. f′(a⁻) = f′(a⁺).

::: f(x) = x² + ax si x ≤ 1; bx − 2 si x > 1
? ¿Qué a y b la hacen derivable?
Continua en 1: 1 + a = b − 2
Derivadas: 2x + a por la izquierda, b por la derecha
2 + a = b
De la primera, b = a + 3; de la segunda, b = a + 2
= Imposible. No existe ningún par.
:::

¡También pasa! Si igualas solo las derivadas y olvidas la continuidad, darías una respuesta falsa. Con +1 en lugar de −2 en el segundo trozo saldría a = b y b = a + 2, otra vez imposible; prueba con bx − 1 y verás que funciona para **cualquier** a.

## Derivadas que caen en la PAU
| Función | Derivada |
| tg x | 1 + tg² x |
| arctg x | {1//(1 + x²)} |
| arcsen x | {1//√(1 − x²)} |
| aˣ | aˣ · ln a |
| logₐ x | {1//(x ln a)} |
| √u | {u′//(2√u)} |

Antes de derivar un logaritmo, **desármalo**: ln {(x²√(x + 1))//(x − 3)} = 2 ln x + {1/2} ln(x + 1) − ln(x − 3).

## Derivación logarítmica
y = xˣ. No es una potencia (exponente variable) ni una exponencial (base variable). Tomo logaritmos: ln y = x ln x → {y′//y} = ln x + 1 → y′ = xˣ(ln x + 1).

Escribir x · xˣ⁻¹ es el fallo clásico.

## Valores absolutos
|x − 2| · x: parte en dos trozos y estudia x = 2. Por la izquierda, (2 − x)x = 2x − x², derivada 2 − 2x → −2. Por la derecha, x² − 2x → 2x − 2 → 2. **No** derivable: un pico.

## Tangente desde fuera
¿Rectas tangentes a y = x² que pasan por P(1, −3)? P no está en la curva. Llamo (a, a²) al punto de tangencia: y − a² = 2a(x − a). Que pase por P: −3 − a² = 2a − 2a² → a² − 2a − 3 = 0 → a = 3 y a = −1. **Dos** tangentes: y = 6x − 9 e y = −2x − 1.

!fn -4 5 -8 14 1 2 x**2 6*x-9@0.2:3.8 -2*x-1@-4:3.4 .P,1,-3 | Desde P salen dos tangentes a la parábola.

Lee dos veces: «tangente *en* el punto» no es «tangente *que pasa por* el punto».

## Derivadas sucesivas
f(x) = e^(2x): f′ = 2e^(2x), f″ = 4e^(2x)… f⁽ⁿ⁾ = 2ⁿe^(2x). sen x repite cada cuatro. f⁽¹⁰⁰⁾ de sen x es sen x.

## Derivar sin fórmula
Si y depende de x por x² + y² = 25, deriva todo: 2x + 2y · y′ = 0 → y′ = −{x/y}. En (3, 4), pendiente −{3/4}: perpendicular al radio, como debe ser.

## Una curva suave para el tren
Dos vías rectas, y = 0 (para x < 0) e y = x − 1 (para x > 2), se unen con un tramo curvo. Busca una parábola en [0, 2] que haga la unión continua y **derivable**. ¿Notarían algo los pasajeros? Calcula la segunda derivada en los empalmes. Por eso los ingenieros usan curvas que igualan también f″.

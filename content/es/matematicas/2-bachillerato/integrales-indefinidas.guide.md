## Leer al revés
Derivar es seguir una receta. Integrar es encontrar **de qué receta** salió el plato. No siempre es posible: e^(−x²) no tiene primitiva con las funciones que conoces.

La ventaja: siempre puedes **comprobar**. Deriva tu resultado. Si no vuelve el integrando, no está bien.

Y la constante C no es un adorno: x² + 3 y x² − 7 tienen la misma derivada. Olvidarla se penaliza.

## ¿Qué método?
| Veo | Pruebo |
| una potencia, una raíz | inmediata: reescribe |
| una función **y su derivada** | casi inmediata |
| polinomio por eˣ, sen, ln | partes |
| polinomio entre polinomio | división y fracciones simples |
| √x por todas partes | cambio t = √x |

## Reescribir es la mitad
- ∫ {3//x²} dx = ∫ 3x^−2 dx = −{3/x} + C
- ∫ {(x + 1)²//x} dx = ∫ (x + 2 + {1/x}) dx = {x²//2} + 2x + ln|x| + C

No existe regla para la integral de un producto. ∫ x · x dx es {x³//3}, no {x²//2} · {x²//2}.

## Falta un número: ponlo y compénsalo
∫ x · e^(x²) dx. La derivada de x² es 2x; tengo x. Multiplico por 2 dentro y por {1/2} fuera: {1/2}e^(x²) + C.

Solo se pueden arreglar así **números**. Si falta una x, este camino no vale.

∫ {x//(x² + 9)} dx = {1/2} ln(x² + 9) + C. En cambio, ∫ {1//(x² + 9)} dx = {1/3} arctg {x/3} + C. Una x arriba lo cambia todo.

## Por partes
Regla para elegir u: **ALPES** — Arcotangente, Logaritmo, Polinomio, Exponencial, Seno. El primero que aparezca es u.

::: ∫ x² ln x dx
? L va antes que P: u = ln x.
u = ln x, du = {1/x} dx
dv = x² dx, v = {x³//3}
{x³//3} ln x − ∫ {x²//3} dx
= {x³//3} ln x − {x³//9} + C
:::

A veces hay que repetir (x²eˣ), y a veces la integral **reaparece** (eˣ sen x): entonces se despeja como en una ecuación.

∫ ln x dx también va por partes, con dv = dx: x ln x − x + C.

## Racionales
∫ {(3x + 5)//(x² − 1)} dx. {A//(x − 1)} + {B//(x + 1)}. Con x = 1: 8 = 2A, A = 4. Con x = −1: 2 = −2B, B = −1. Resultado: 4 ln|x − 1| − ln|x + 1| + C.

Si el grado de arriba es mayor o **igual**, divide antes. Es el paso que más se salta.

## Con una condición
Primitiva de 6x² − 2 que pase por (1, 5): F = 2x³ − 2x + C; 5 = 0 + C. F(x) = 2x³ − 2x + 5.

En física: conoces la aceleración −9,8, integras y aparece la velocidad con C = velocidad inicial; integras otra vez y tienes la posición. Las constantes **son** las condiciones iniciales.

## Campo de direcciones
Dibuja una cuadrícula. En cada punto (x, y) traza un trocito de recta de pendiente x. Verás aparecer curvas. Son las parábolas y = {x²//2} + C, todas las primitivas a la vez. Hazlo después con pendiente **y** en lugar de x. ¿Qué curvas aparecen ahora? Pista: ¿qué función es igual a su derivada?

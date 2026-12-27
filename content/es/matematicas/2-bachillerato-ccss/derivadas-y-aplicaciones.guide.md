## La derivada toma decisiones
¿A qué precio vendo? ¿Cuántas unidades fabrico? ¿Cuándo habrá más pacientes en urgencias? Son la misma pregunta: ¿dónde está el **máximo**?

## Un ejercicio modelo
::: Pacientes en urgencias t horas después de las 12:00
? N(t) = t³ − 12t² + 36t + 20, con 0 ≤ t ≤ 8
N′(t) = 3t² − 24t + 36 = 3(t − 2)(t − 6)
Crece en (0, 2), decrece en (2, 6), crece en (6, 8)
N(2) = 52 y N(6) = 20
Extremos del intervalo: N(0) = 20 y N(8) = 52
= Máximo 52, a las 14:00 y a las 20:00
:::

!fn 0 8 0 60 1 10 x**3-12*x**2+36*x+20 .A,2,52 .B,6,20 | Sin mirar los bordes, el máximo de las 20:00 se escaparía.

En un intervalo **cerrado**, los extremos absolutos pueden estar en los bordes. Evalúalos siempre. Y responde a lo que se pregunta: la **hora**, no solo t = 2.

## Ingreso, coste, beneficio
La demanda es q = 300 − 2p. El ingreso no es p: es **precio por cantidad**, I = p(300 − 2p) = 300p − 2p². I′ = 300 − 4p = 0 → p = 75 €.

Pero vender cuesta. Si cada unidad cuesta 30 €, B = (p − 30)(300 − 2p). B′ = 360 − 4p → p = **90 €**. El precio que da más ingresos no es el que da más beneficio.

## Marginales
Mientras el ingreso de la siguiente unidad supere su coste, interesa fabricarla. Se para cuando son **iguales**: I′ = C′.

El coste medio mínimo ocurre donde coincide con el marginal. Con C(x) = x² + 10x + 400: medio x + 10 + {400/x}; derivada 1 − {400//x²} = 0 → x = 20. Medio: 50 €. Marginal: 2 · 20 + 10 = 50 €. ¡Iguales!

## Parámetros
«f(x) = x³ + ax² + bx tiene extremos en x = 1 y x = 5.» f′ = 3x² + 2ax + b se anula en los dos: su suma, −{2a/3} = 6, a = **−9**; su producto, {b/3} = 5, b = **15**.

## Curvatura con sentido
f crece y f″ > 0: crece **cada vez más deprisa**. f crece y f″ < 0: sigue creciendo, pero se frena. El punto de inflexión es el momento en que la epidemia, la moda o las ventas cambian de ritmo.

| Titular | f′ | f″ |
| «los casos se disparan» | + | + |
| «se aplana la curva» | + | − |
| «caen con fuerza» | − | − |
| «la caída se modera» | − | + |

## Recta tangente
En f(x) = {4/x}, x = 2: punto (2, 2), f′(x) = −{4//x²}, pendiente −1. y = −x + 4. La pendiente se calcula con **f′**, la altura con f. Es la confusión clásica.

## Pon precio
Pregunta a 30 personas cuánto pagarían como máximo por un bocadillo especial del instituto. Para cada precio, cuenta cuántas lo comprarían. Ajusta una recta de demanda. Estima el coste de hacer uno. Escribe la función de beneficio y encuentra el mejor precio. ¿Es el mismo que habrías puesto a ojo?

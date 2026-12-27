## La segunda derivada habla de la forma
f′ dice si subes o bajas. f″, si la subida se **acelera** o se frena.

| | f″ > 0 | f″ < 0 |
| Forma | ∪ | ∩ |
| Tangente | por debajo | por encima |
| f′ | creciente | decreciente |

«Cóncava» y «convexa» significan cosas opuestas según el libro. Escribe siempre el dibujo, ∪ o ∩, y nadie te lo podrá discutir.

En un punto de **inflexión** cambia la forma. f″ = 0 no basta: x⁴ tiene f″(0) = 0 y no hay inflexión.

## Representar una función entera
::: f(x) = {x²//(x² − 4)}
? Voy por orden.
Dominio: x ≠ ±2. Par. Corta en (0, 0).
Asíntotas: x = 2, x = −2, y = 1
f′(x) = {−8x//(x² − 4)²}: crece para x < 0, decrece para x > 0
Máximo relativo en (0, 0)
= Tres ramas: dos por encima de y = 1 y una ∩ en el centro
:::

!fn -6 6 -6 6 2 2 x**2/(x**2-4)@-6:-2.18 x**2/(x**2-4)@-1.83:1.83 x**2/(x**2-4)@2.18:6 | El máximo relativo (0) es menor que cualquier valor de las ramas laterales.

Curioso: un máximo relativo puede estar por debajo de otros muchos valores. «Relativo» quiere decir solo «entre sus vecinos».

## Rolle y el valor medio
**Rolle:** continua en [a, b], derivable en (a, b), f(a) = f(b) → hay un punto con f′ = 0. Si subes y vuelves a la misma altura, en algún momento dejaste de subir.

**Valor medio:** en algún instante, la velocidad instantánea fue igual a la media. Es lo que hacen los radares **de tramo**: 10 km en 4 minutos son 150 km/h de media, así que en algún momento ibas a 150. No hace falta verte.

Rolle sirve para probar que hay **como mucho** una solución. x³ + 3x + 1 = 0: si hubiera dos, f′ = 3x² + 3 se anularía. Nunca lo hace. Junto a Bolzano: exactamente una.

## Hallar una función a partir de condiciones
f(x) = ax³ + bx² + cx + d con máximo en (0, 4) e inflexión en x = 1. f(0) = 4 → d = 4. f′(0) = 0 → c = 0. f″(1) = 0 → 6a + 2b = 0, b = −3a. Falta un dato. Si además f(2) = 0: 8a − 12a + 4 = 0 → a = **1**. f(x) = x³ − 3x² + 4.

Traducción: *pasa por* → f; *extremo* → f′; *inflexión* → f″.

## Optimizar con rigor
Comprueba que es máximo con f″, con el signo de f′ o comparando los extremos del intervalo. Sin esa línea se pierden puntos.

«Un triángulo isósceles inscrito en una circunferencia de radio 1, de área máxima.» Con altura h = 1 + x y media base √(1 − x²): A = (1 + x)√(1 − x²). Maximiza A² = (1 + x)³(1 − x): derivada (1 + x)²(2 − 4x) → x = {1/2}. Altura 1,5: el **equilátero**. Elevar al cuadrado quita la raíz y no cambia dónde está el máximo.

## El socorrista
Una bañista pide ayuda a 30 m de la orilla y a 80 m de costado del socorrista, que está justo en la orilla. Corre a 7 m/s y nada a 2 m/s. ¿En qué punto debe tirarse al agua? Escribe el tiempo en función de x, deriva y resuelve (con calculadora). Compara con ir en línea recta. La luz, al pasar del aire al agua, hace exactamente lo mismo.

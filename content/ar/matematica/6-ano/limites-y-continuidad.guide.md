## ¿Cuánto dura el café caliente?
Un modelo dice T(t) = 20 + 65 · e^(−0,05t). ¿Llega alguna vez a la temperatura del ambiente? Nunca *exactamente*. Pero el límite cuando t crece es **20**. El modelo tiene razón a su manera: a partir de cierto momento, ningún termómetro nota la diferencia.

## Siete indeterminaciones
{0/0}, {∞//∞}, ∞ − ∞, 0 · ∞, 1^∞, 0⁰ y ∞⁰. Ninguna tiene un valor fijo. En cambio, {1/0} no es indeterminada: tiende a infinito, y hay que mirar el signo de cada lado.

| Forma | Primer intento |
| {0/0} | factorizar o L’Hôpital |
| ∞ − ∞ | conjugado o denominador común |
| 0 · ∞ | escribir como cociente |
| 1^∞ | número e, o logaritmo |

## L’Hôpital
Si da {0/0} o {∞//∞}, el límite del cociente es el del cociente de las **derivadas**, por separado.

::: lím de {eˣ − 1 − x//x²} en 0
? Da {0/0}. Derivo arriba y abajo.
{eˣ − 1//2x}: otra vez {0/0}. Derivo de nuevo.
{eˣ//2}
= {1/2}
:::

Dos cuidados: no es la regla del cociente, y **solo** vale para esas dos formas. Aplicarla a {x + 1//x} en 0 da 1, y el límite ni siquiera existe. <!--wrong-->

## 1^∞ y el número e
(1 + {3//x})ˣ: el 1 gana y el exponente infinito también. ¿Quién? Tiende a e³. En general, lím f^g = e elevado al límite de g · (f − 1).

## Quién crece más rápido
ln x ≪ x² ≪ eˣ. Por eso {x¹⁰⁰//eˣ} tiende a 0: la exponencial le gana a cualquier potencia, aunque al principio no se note.

## Asíntotas
- **Vertical** en a: límite infinito al acercarse a a.
- **Horizontal** y = L: límite finito en el infinito.
- **Oblicua** y = mx + n: m = lím f : x, n = lím (f − mx).

Para {x² + 1//x − 1}: m = 1, n = 1. Oblicua y = x + 1. Con la división se ve igual: x + 1 + {2//x − 1}.

!fn -4 6 -8 12 2 4 (x*x+1)/(x-1)@-4:0.75 (x*x+1)/(x-1)@1.2:6 ~x+1 | La curva se pega a la recta y = x + 1

## Continuidad con parámetros
f(x) = {sen(ax)//x} si x < 0, y 2x + 3 si x ≥ 0. Por la izquierda, el límite es a. Por la derecha, 3. **a = 3**.

## Bolzano y Weierstrass
Bolzano: continua y con cambio de signo en [a; b], tiene una raíz. Para x = cos x: g(x) = x − cos x; g(0) = −1, g(1) ≈ 0,46. Hay solución. Weierstrass: continua en un intervalo **cerrado** alcanza máximo y mínimo. En un abierto puede no hacerlo.

## Apretar cos una y otra vez
Poné la calculadora en radianes, escribí cualquier número y apretá cos muchas veces. ¿A qué se acerca? 0,739085… Es la solución de x = cos x. Explicá por qué, usando continuidad. Probá lo mismo con otras funciones: raíz cuadrada, 1 + 1 : x. ¿Cuál lleva al número de oro? ¿Alguna no se estabiliza?

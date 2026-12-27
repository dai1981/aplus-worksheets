## Una ficha médica para la función
El signo de f′ dice si sube o baja. El de f″, cómo se curva. Con las dos puedes dibujar sin tabular decenas de puntos.

Caso: f(x) = x³ − 6x² + 9x + 1.

**Paso 1.** f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3). Ceros: 1 y 3.
**Paso 2.** Signos por zonas, con un valor de prueba:

| Zona | Prueba | f′ | f |
| x < 1 | f′(0) = 9 | + | sube |
| 1 a 3 | f′(2) = −3 | − | baja |
| x > 3 | f′(4) = 9 | + | sube |

**Paso 3.** + a −: máximo f(1) = 5. − a +: mínimo f(3) = 1.
**Paso 4.** f″(x) = 6x − 12 = 0 en x = 2. Antes, sombrero; después, tazón. Inflexión (2, 3).

!fn -0.5 4.5 -4 9 1 1 x^3-6*x^2+9*x+1 .M,1,5 .I,2,3 .m,3,1 | M máximo, I inflexión, m mínimo

La inflexión quedó exactamente a la mitad del máximo y el mínimo: pasa en **todas** las cúbicas.

## f′ = 0 es sospechoso, no culpable
x³ en 0: f′ = 0, pero antes y después es positiva. No hay extremo: es un descanso en la subida. Lo que decide es el **cambio de signo**.

Y al revés: |x| tiene mínimo en 0 y ahí f′ ni existe. Puntos críticos: donde f′ vale 0 **o no existe**.

## Dos pruebas
| | Primera derivada | Segunda derivada |
| Mira | cambio de signo de f′ | signo de f″(a) |
| Ventaja | siempre decide | rápida |
| Falla | — | si f″(a) = 0, no dice nada |

Truco para no confundirte: f″ **positiva**, tazón, carita contenta: abajo hay un mínimo.

::: Con segunda derivada
? f(x) = x⁴ − 8x²
f′ = 4x³ − 16x = 4x(x − 2)(x + 2): críticos −2, 0, 2.
f″ = 12x² − 16: f″(±2) = 32; f″(0) = −16.
= Mínimos (−2, −16) y (2, −16); máximo relativo (0, 0)
:::

f es par: con un lado bastaba.

## Inflexión: también exige cambio
x⁴ en 0 tiene f″ = 0, pero la curvatura no cambia. No es inflexión. En datos reales, la inflexión suele ser *el momento de mayor rapidez*: por ejemplo, cuando la gráfica de contagios acumulados deja de acelerarse.

## Leer f a partir de la gráfica de f′
Te dan f′, no f.
- f′ arriba del eje → f sube (aunque f′ venga bajando).
- f′ cruza el eje → extremo de f.
- f′ tiene un máximo → inflexión de f.

El error clásico es mirar f′ como si fuera f.

## Lista de control para graficar
1. Dominio y cortes sencillos.
2. Simetría.
3. f′: críticos y signos.
4. f″: concavidad e inflexión.
5. Comportamiento lejos (y asíntotas).
6. Dibuja primero los puntos especiales; une con la forma correcta.

## Función misteriosa
Cada equipo inventa una cúbica con extremos “bonitos”: elige sus críticos p y q, escribe f′ = 3(x − p)(x − q), desarrolla y busca f (invierte la regla de la potencia; para evitar fracciones, que p + q sea par). Entrega a otro equipo solo la **tabla de signos** de f′ y f″ y un punto. Ellos dibujan. Comparen con GeoGebra: ¿qué información habría hecho falta para que la altura coincidiera?

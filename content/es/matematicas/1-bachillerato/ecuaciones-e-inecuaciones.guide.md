## Leer la ecuación antes de atacarla
Hazte tres preguntas: ¿qué valores están **prohibidos**?, ¿se puede sacar factor común?, ¿algún paso puede añadir o perder soluciones?

| Paso | Riesgo |
| dividir entre x | pierde x = 0 |
| elevar al cuadrado | añade falsas |
| multiplicar por un denominador | añade valores prohibidos |
| factorizar | ninguno |

## Factorizar grado 4
::: x⁴ − x³ − 7x² + x + 6
? Divisores de 6: ±1, ±2, ±3, ±6.
P(1) = 1 − 1 − 7 + 1 + 6 = 0
Ruffini con 1: x³ − 7x − 6
P(−1) en el cociente: −1 + 7 − 6 = 0
Ruffini con −1: x² − x − 6 = (x − 3)(x + 2)
= (x − 1)(x + 1)(x − 3)(x + 2)
:::

Prueba con 1 sumando los coeficientes: es instantáneo. Y sigue sobre el **cociente**, no sobre el polinomio original.

Las raíces pueden ser fracciones. En 2x³ + …, el denominador divide al 2.

## Fracciones algebraicas con respeto
{(x² − 1)//(x² − 3x + 2)} = {((x − 1)(x + 1))//((x − 1)(x − 2))} = {(x + 1)//(x − 2)}, con x ≠ 1 y x ≠ 2. Escribe las dos condiciones, aunque una ya no se vea.

## Tabla de signos para cocientes
Resolver {(x² − 4)//(x − 5)} ≤ 0. Puntos críticos: −2, 2 y 5.

| Zona | x² − 4 | x − 5 | Cociente |
| x < −2 | + | − | − |
| (−2, 2) | − | − | + |
| (2, 5) | + | − | − |
| x > 5 | + | + | + |

Solución: (−∞, −2] ∪ [2, 5). El 2 entra; el 5, **jamás**.

Multiplicar en cruz sería un error: x − 5 cambia de signo según x.

## Pasar todo a un lado
{3//(x − 1)} > 1 no es 3 > x − 1. Resta: {(3 − x + 1)//(x − 1)} > 0 → {(4 − x)//(x − 1)} > 0 → **(1, 4)**. Comprueba con x = 0: {3//−1} = −3, que no es mayor que 1. Con la «solución» falsa x < 4, el 0 habría entrado.

## Raíces dobles
(x − 3)²(x + 1) > 0. Al pasar por 3 el signo **no cambia**, porque el factor está al cuadrado. Solución: (−1, 3) ∪ (3, +∞). El 3 se excluye porque ahí vale 0.

## Con dos radicales
√(x + 5) − √x = 1. Aísla: √(x + 5) = 1 + √x. Eleva: x + 5 = 1 + 2√x + x. Se van las x, queda √x igual a 2 y x = **4**. Comprueba: 3 − 2 = 1. Olvidar el doble producto 2√x es el fallo por excelencia.

## Teorema del resto con parámetros
¿Qué valor de k hace que x³ + kx² − 5x − 6 sea divisible por x + 1? P(−1) = −1 + k + 5 − 6 = k − 2 = 0. **k = 2**. Sin hacer ninguna división.

## Bisección: la fuerza bruta elegante
x³ + x − 5 = 0 no tiene raíces enteras. P(1) = −3 y P(2) = 5: entre 1 y 2 hay una. Prueba en 1,5: P = −0,125. Está entre 1,5 y 2. Parte otra vez por la mitad. Haz ocho pasos en una hoja de cálculo. ¿Cuántas cifras tienes seguras? ¿Cuántos pasos harían falta para seis decimales?

## L’Hôpital, con sus condiciones
Si sale {0/0} o {∞//∞}, puedes derivar arriba y abajo **por separado**:

lím x→0 {(eˣ − 1 − x)//x²} → {(eˣ − 1)//(2x)} → {eˣ//2} = {1/2}. Dos veces, porque la primera seguía siendo {0/0}.

Tres errores graves:

1. Usarla cuando **no** hay indeterminación. lím x→0 {(x + 1)//(x + 2)} = {1/2}, y no 1.
2. Derivar el cociente con la regla del cociente.
3. No comprobar en cada paso.

En la PAU, escribe «indeterminación {0/0}, aplico L’Hôpital».

## Convertir las otras indeterminaciones
| Sale | Transformo |
| 0 · ∞ | en cociente |
| ∞ − ∞ | común denominador o conjugado |
| 1^(∞) | número e |
| 0⁰, ∞⁰ | tomo logaritmos |

::: lím x→0⁺ de x · ln x
? 0 · (−∞). Lo escribo como cociente.
ln x : (1/x), que es {∞//∞}
L’Hôpital: (1/x) : (−1/x²) = −x
= 0
:::

El tipo 1^(∞) no vale 1. (1 + {3/x})ˣ → e³ ≈ 20. Fórmula: e elevado al límite de (base − 1) · exponente.

## Continuidad con dos parámetros
f(x) = ax + 1 si x < 1; x² + b si 1 ≤ x ≤ 2; 3x − a si x > 2. Dos puntos de unión, dos ecuaciones: a + 1 = 1 + b y 4 + b = 6 − a. a = b y 2a = 2 → a = b = **1**.

Los trozos son polinomios, continuos en su interior. **Dilo**: el corrector espera esa frase.

## Bolzano, bien redactado
Si f es **continua en [a, b]** y f(a), f(b) tienen signos distintos, hay al menos un c en (a, b) con f(c) = 0.

«Demuestra que cos x = x tiene solución.» f(x) = cos x − x. Es continua por ser resta de continuas. f(0) = 1 > 0 y f(1) ≈ −0,46 < 0. Por Bolzano, existe c en (0, 1).

Sin mencionar la continuidad, la demostración está **incompleta**. {1/x} pasa de −1 a 1 sin anularse nunca: no es continua en 0.

Para probar que es *única*, añade que f es monótona (derivada con signo fijo).

## Weierstrass
Una función continua en un intervalo **cerrado** alcanza un máximo y un mínimo absolutos. En (0, 1), {1/x} no tiene máximo. El corchete importa.

## Asíntotas completas
f(x) = {(x² + 1)//(x − 1)}. Vertical, x = 1. Horizontal, no. Oblicua: m = lím {f(x)//x} = 1; n = lím (f(x) − x) = lím {(x + 1)//(x − 1)} = 1. **y = x + 1**.

Cuidado con las exponenciales y las raíces: el límite en +∞ y en −∞ puede ser distinto. Estudia los dos.

## Una mesa que cojea
Una mesa cuadrada de cuatro patas cojea en un suelo irregular pero **continuo**. Gírala: en algún ángulo de menos de 90° dejará de cojear. Define f(α) como la diferencia de altura entre dos diagonales, mira qué signo tiene al girar 90° y usa Bolzano. Escríbelo en seis líneas y pruébalo en la terraza de un bar.

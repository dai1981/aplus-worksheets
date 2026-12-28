## La lata más barata
Una empresa necesita latas de 500 cm³. ¿Qué medidas usan menos chapa? Área: 2πr² + 2πrh. Pero πr²h = 500, así que h = 500 : (πr²). Entonces A = 2πr² + {1000//r}.

Ahora hay **una** variable. A′ = 4πr − {1000//r²} = 0. r³ = 250 : π, r ≈ 4,3 cm y h ≈ 8,6 cm. ¡El alto es igual al diámetro! Mirá las latas de tu cocina. ¿Por qué casi ninguna es así?

## La señal del signo
| f′ | f |
| positiva | crece |
| negativa | decrece |
| cambia de + a − | máximo |
| cambia de − a + | mínimo |

::: f(x) = x³ − 6x² + 9x
? f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3)
Antes de 1: +. Entre 1 y 3: −. Después: +
f(1) = 4, f(3) = 0
= máximo (1; 4), mínimo (3; 0)
:::

!fn -1 5 -4 8 1 2 x^3-6*x^2+9*x .M,1,4 .m,3,0 .I,2,2 | M, máximo; m, mínimo; I, punto de inflexión

## f′ = 0 no alcanza
x³ tiene derivada 0 en x = 0 y ahí no hay máximo ni mínimo: sigue creciendo. Hay que comprobar que el signo **cambie**. <!--wrong-->

## La curvatura: f″
Si f″ > 0, la curva es como una taza; si f″ < 0, como un paraguas. Donde cambia, hay un *punto de inflexión*. En el ejemplo, f″ = 6x − 12: cambia en x = 2.

También sirve para clasificar: f′ = 0 y f″ > 0, mínimo.

## Cómo optimizar, paso a paso
1. Dibujá y poné nombres.
2. Escribí lo que querés maximizar o minimizar.
3. Usá el dato fijo para dejar una sola variable.
4. Derivá e igualá a cero.
5. Comprobá que sea lo que buscabas, y mirá los **extremos** del intervalo.
6. Contestá la pregunta con unidades.

El paso 5 se saltea mucho. En un intervalo cerrado, el máximo puede estar en una punta donde la derivada no es cero.

## Cerco junto al río
Con 200 m de alambre se cerca un campo rectangular apoyado en un río. A = x(200 − 2x). A′ = 200 − 4x = 0, x = 50. Mide 50 por 100: 5000 m². Sin río, el mejor es un cuadrado de 2500. Tener un lado gratis duplica el área.

## Tasas relacionadas
Una mancha circular crece y su radio aumenta 2 m por minuto. ¿A qué ritmo crece el área cuando r = 10? A′ = 2πr · r′ = 2π · 10 · 2 ≈ 126 m² por minuto. Más tarde, con r = 20, crecerá al doble de ritmo.

## Ingresos y costos
El *costo marginal* es la derivada del costo: cuánto cuesta aproximadamente producir una unidad más. La ganancia es máxima cuando ingreso marginal y costo marginal **se igualan**. Producir más allá de eso hace perder.

## La caja del alfajor
Tomá una caja real de alfajores o de galletitas. Medila. Calculá su volumen y su área de cartón. Con el mismo volumen, buscá por derivadas la caja de base cuadrada con menos cartón. ¿Cuánto se ahorraría por millón de unidades? Enumerá razones por las que la empresa no la usa: estantes, transporte, diseño, forma del producto. La matemática optimiza *lo que le pedís*.

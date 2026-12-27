## Lo que cambia en Bachillerato
En la ESO bastaba con el número. Ahora se pide el resultado **exacto** y la justificación. 1,732 no es √3; es una aproximación. Deja los radicales y los logaritmos hasta el final y usa la calculadora solo si el enunciado pide decimales.

## Desigualdades con valor absoluto
La desigualdad |2x − 3| < 5 equivale a −5 < 2x − 3 < 5. Sumo 3 y divido entre 2 en las tres partes: −1 < x < 4.

En cambio, |2x − 3| ≥ 5 se **parte** en dos: 2x − 3 ≥ 5 o 2x − 3 ≤ −5. Solución: (−∞, −1] ∪ [4, +∞).

| Forma | Se convierte en |
| \|A\| < k | −k < A < k |
| \|A\| > k | A > k o A < −k |
| \|A\| < negativo | nada |
| \|A\| > negativo | todo ℝ |

## Racionalizar con dos términos
::: {(√3 + 1)//(√3 − 1)}
? El conjugado del denominador es √3 + 1.
Arriba: (√3 + 1)² = 4 + 2√3
Abajo: 3 − 1 = 2
= 2 + √3
:::

El signo que cambia es solo el del **medio**. Conjugado de −2 + √5: −2 − √5.

## Tres propiedades y una advertencia
Con a = log x y b = log y:

- log(x³y) = 3a + b
- log(100x) = 2 + a
- log √(x/y) = {(a − b)//2}

Y (log x)² **no** es log x². El primero es a²; el segundo, 2a.

El logaritmo neperiano, ln, usa la base e ≈ 2,71828. Aparecerá en cuanto derives.

## Ecuaciones: dos estrategias
*Misma base.* 9ˣ − 4 · 3ˣ + 3 = 0. Como 9ˣ = (3ˣ)², llamo t = 3ˣ: t² − 4t + 3 = 0 → t = 1 o t = 3 → x = **0** o x = **1**. Si una t saliera negativa, se descarta: 3ˣ siempre es positivo.

*Un solo logaritmo.* log(x + 3) − log x = log 4 → {(x + 3)//x} = 4 → x = 1.

Atención: log A + log B = 5 no permite «quitar logaritmos». El 5 es log 100 000.

## La comprobación tiene un motivo
log x + log(x − 3) solo existe si x > 3. Al juntarlo en log(x(x − 3)), el dominio se **agranda**: también admite x < 0. Por ese hueco se cuela la solución falsa. Escribe el dominio al principio y sabrás qué rechazar.

## Crecimientos reales
Una población de 2000 bacterias se triplica cada 4 horas: N = 2000 · 3^(t/4). ¿Cuándo llega a un millón? 3^(t/4) = 500 → t = 4 · log 500 : log 3 ≈ **22,6 horas**.

El exponente t/4 cuenta cuántas **veces** ha pasado el periodo. Es la clave para escribir estos modelos sin memorizarlos.

## Magnitud de un terremoto
La energía E (en julios) de un sismo de magnitud M cumple log E ≈ 4,8 + 1,5M. Calcula cuántas veces más energía libera uno de magnitud 7 que uno de 5. No necesitas hallar E: **resta** las dos igualdades y usa log(a/b). Busca después la magnitud del último terremoto sentido en España y compáralo con el de Lorca de 2011, de 5,1.

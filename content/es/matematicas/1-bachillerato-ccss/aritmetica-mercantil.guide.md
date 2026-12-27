## Piensa en índices, no en porcentajes
Un precio que sube un 8 % se multiplica por **1,08**. Uno que baja un 8 %, por **0,92**. A partir de ahí todo es multiplicar.

Un alquiler sube un 4 %, luego un 3 % y después baja un 2 %: 1,04 · 1,03 · 0,98 ≈ 1,0498. En total, casi un **5 % más**. Sumar 4 + 3 − 2 da 5 y se parece, pero con porcentajes grandes la diferencia es enorme.

Subir un 25 % y bajar un 25 % no te deja igual: 1,25 · 0,75 = 0,9375. Has perdido un 6,25 %.

## Deshacer un porcentaje
Una chaqueta cuesta 60,50 € con el IVA del 21 % incluido. ¿Y sin IVA?

- Correcto: 60,50 : 1,21 = **50 €**.
- Error habitual: quitarle el 21 % a 60,50. Salen 47,80 €, menos de lo debido.

El 21 % se calculó sobre 50, no sobre 60,50. En España también hay un tipo reducido del 10 % y uno superreducido del 4 %.

## Simple contra compuesto
!fn 0 30 0 5000 5 1000 1000+60*x 1000*1.06**x | 1000 € al 6 %. Verde: interés simple. Naranja: compuesto.

Al principio van casi juntos. A los 30 años, 2800 € frente a unos 5743 €. El tiempo pesa **más** que el tipo.

Un truco mental: para duplicar un capital a interés compuesto hacen falta unos 72 : tipo años. Al 6 %, unos 12.

## Periodos: el tipo y el tiempo se cambian a la vez
::: 8000 € al 3 % nominal, con liquidación mensual, durante 5 años
? Tipo por mes: 0,03 : 12 = 0,0025
Número de meses: 5 · 12 = 60
8000 · 1,0025⁶⁰
1,0025⁶⁰ ≈ 1,16162
= Unos 9292,93 €
:::

Dividir el tipo entre 12 y dejar el exponente en 5 es la equivocación más repetida.

## TAE: la que permite comparar
Un 3 % nominal mensual tiene una TAE de 1,0025¹² − 1 ≈ 3,04 %. Además, en los préstamos la TAE incluye ciertas **comisiones**. Por eso la ley obliga a publicarla. Entre dos ofertas, mira la TAE, no el TIN.

## Cuotas de un préstamo
Cada cuota paga primero los intereses del periodo y, con lo que queda, devuelve capital. Primer mes de 6000 € al 0,5 % mensual y cuota de 182,53 €:

| Concepto | Importe |
| intereses | 30 € |
| capital devuelto | 152,53 € |
| deuda que queda | 5847,47 € |

Al mes siguiente, los intereses ya son 29,24 €. Poco a poco se amortiza más.

## Ahorrar cada mes
Si guardas 50 € al mes al 0,2 % mensual, cada aportación crece durante un tiempo distinto. Es la suma de una progresión **geométrica**: 50 · {(1,002¹² − 1)//0,002} ≈ 606,64 € tras un año. Sin interés serían 600.

## Investiga
Busca en la web de tres bancos el TIN y la TAE de un préstamo de 10 000 € a 5 años. Haz en una hoja de cálculo la tabla de cuotas: número, intereses, capital, pendiente. ¿Cuánto pagas en total? ¿Cuánto ahorras si lo devuelves en 3 años? El simulador del Banco de España te sirve para comprobarlo.

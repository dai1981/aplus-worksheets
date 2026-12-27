## Dos modelos para casi todo
- ¿Cuento **cuántos** cumplen algo, de un número fijo? → *binomial*.
- ¿**Mido** algo que varía en torno a una media? → *normal*.

Cuántos de 12 clientes pagan con tarjeta: binomial. Cuánto gasta cada uno: quizá normal.

## Variable aleatoria: valores y probabilidades
Una tienda vende cada día 0, 1, 2 o 3 bicicletas con probabilidades 0,2; 0,4; 0,3 y 0,1. Suman 1, como debe ser. Media: 0 + 0,4 + 0,6 + 0,3 = **1,3 bicis** al día. No se vende 1,3 ningún día, pero en 100 días serán unas 130.

## Binomial con calma
::: El 30 % de los correos de una campaña se abren. Se envían 6.
? ¿Probabilidad de que se abran exactamente 2?
n = 6, p = 0,3, q = 0,7
C(6, 2) = 15
15 · 0,09 · 0,2401
= 0,3241
:::

Tres comprobaciones rápidas: los exponentes suman 6, p + q = 1, el resultado está entre 0 y 1.

«Al menos uno»: 1 − 0,7⁶ = 1 − 0,1176 = **0,8824**. Calcular el contrario evita seis cuentas.

Media: 6 · 0,3 = 1,8. Desviación: √(6 · 0,3 · 0,7) ≈ 1,12.

## Normal: el área es la probabilidad
!bell 40 8 48:- | Edad de los socios de un club, N(40, 8). Zona pintada: mayores de 48 años.

Tipificar es preguntar: ¿a cuántas desviaciones está de la media? 48 está a **una**. P(X > 48) = 1 − 0,8413 = 0,1587: un 16 %.

La tabla solo da «menor o igual que». Para «mayor», resta de 1. Para un intervalo, resta dos valores. Para z negativo, usa la simetría.

## Entre dos valores
P(36 ≤ X ≤ 52): z₁ = −0,5 y z₂ = 1,5. 0,9332 − (1 − 0,6915) = 0,9332 − 0,3085 = **0,6247**.

Error típico: restar 0,9332 − 0,6915. Mira el dibujo: el intervalo contiene la media, así que debe pasar claramente de 0,5 cuando es tan ancho.

## Cortes y percentiles
«El club da un descuento al 20 % más joven.» Busco el z que deja 0,20 a la izquierda: −0,84. x = 40 − 0,84 · 8 = **33,3 años**.

Percentil 90 quiere decir que supera al 90 % de la gente, no que haya acertado el 90 %.

## Muchas pruebas: la binomial se vuelve campana
Con n = 400 y p = 0,5, calcular uno a uno es absurdo. np y nq pasan de 5: N(200, 10). ¿Más de 220 caras? Desde 220,5: z = 2,05 → 0,0202. Un 2 %.

El **0,5** aparece porque una barra ocupa sitio y la curva no.

## ¿Moneda trucada?
Lanza una moneda 50 veces y anota las caras. Con una moneda justa, N(25; 3,5). ¿A cuántas desviaciones está tu resultado? Entre −2 y 2, nada raro. Ahora hazla **girar** sobre la mesa en vez de lanzarla, otras 50 veces. ¿Cambia? Juntad los datos de toda la clase. Con 1500 giros, ¿qué desviación típica le corresponde?

## Sumar infinitos rectángulos
Parte el intervalo en trozos, levanta rectángulos y suma sus áreas. Con más trozos, menos error. La integral es el **límite** de esa suma: el signo ∫ es una S estirada.

!draw 340 180 ; - 30,160 320,160 K 2 ; r 60 130 40 30 #cfe3f5 ; r 100 112 40 48 #cfe3f5 ; r 140 90 40 70 #cfe3f5 ; r 180 66 40 94 #cfe3f5 ; r 220 40 40 120 #cfe3f5 ; c #d9372f 3 "M60 130C130 105 200 58 260 12" ; t 60 176 "a" 15 K ; t 260 176 "b" 15 K | Con cinco rectángulos ya se intuye. Con mil, casi no hay diferencia.

Lo asombroso (Newton y Leibniz) es que esa suma se calcula con una **primitiva**: F(b) − F(a).

## Barrow sin tropiezos
∫₁³ (x² − 2x) dx = [{x³//3} − x²]₁³ = (9 − 9) − ({1/3} − 1) = **{2/3}**.

El paréntesis del segundo término es obligatorio: ahí se pierden los signos. La C no hace falta, porque se cancela.

## Integral no es área
∫₀^(2π) sen x dx = 0. Hay tanta superficie por encima como por debajo. El **área** es 4.

::: Área entre y = x² − 4x + 3 y el eje X, de 0 a 3
? Busco los cortes: 1 y 3.
De 0 a 1: ∫ = {4/3}, por encima
De 1 a 3: ∫ = −{4/3}, por debajo
Área = {4/3} + {4/3}
= {8/3} u²
:::

Si hubieras integrado de 0 a 3 de golpe, saldría 0.

## Entre dos curvas
1. Iguala: puntos de corte.
2. Mira quién está arriba en cada zona (prueba un valor).
3. Integra «la de arriba menos la de abajo».

y = x³ e y = x se cortan en −1, 0 y 1, y en 0 **cambian** de posición. Dos integrales de {1/4}: área {1/2}.

No importa si las curvas están por debajo del eje: la resta lo arregla sola.

## Con tangentes y rectas
«Área limitada por y = x², su tangente en (2, 4) y el eje X.» Tangente: y = 4x − 4, que corta el eje en 1. De 0 a 1, solo la parábola: {1/3}. De 1 a 2, parábola menos recta: ∫₁² (x − 2)² dx = {1/3}. Total, **{2/3}**. Sin dibujo, este ejercicio es casi imposible.

## Función integral
F(x) = ∫₀ˣ e^(−t²) dt. No sabemos escribirla de otra forma, pero sí su derivada: F′(x) = e^(−x²). ¿Crece? Siempre. Si el límite superior es x², cadena: F′(x) = e^(−x⁴) · 2x.

lím x→0 {F(x)//x} es {0/0}; L’Hôpital da e⁰ = 1.

## Valor medio
La altura media de una curva es {1//(b − a)} · ∫. Para sen x en [0, π]: 2 : π ≈ 0,64.

## Interpretar unidades
Integrar velocidad (m/s) respecto al tiempo (s) da **metros**. Potencia en kW durante horas, kWh. Caudal, litros. La unidad de la integral es el producto de las unidades de los ejes.

## Tu consumo eléctrico
Muchas distribuidoras permiten ver el consumo por horas de tu casa. Descarga un día (o inventa 24 datos). Aproxima el área con rectángulos y después con **trapecios**. Compara con el total que da la compañía. ¿A qué hora está la mayor parte del área? Multiplica cada tramo por el precio de esa hora: acabas de integrar un producto.

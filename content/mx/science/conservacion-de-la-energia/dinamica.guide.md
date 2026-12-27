## Por qué se inclinan las curvas de la sierra de Oaxaca
En las curvas de la sierra, la carretera se inclina hacia adentro. Esa inclinación hace que una parte de la fuerza del piso empuje el auto hacia el centro de la curva. Si está mojado y vas rápido, ni la inclinación ni la fricción alcanzan.

## Método de cinco pasos
1. Aísla **un** cuerpo.
2. Dibuja las fuerzas que otros ejercen sobre él.
3. Elige ejes; en una rampa, paralelo y perpendicular a ella.
4. Escribe ΣF = m a en cada eje.
5. Revisa unidades y sentido.

## La rampa
!draw 330 160 ; f Y "M30 140L300 140L300 40Z" ; r 150 62 40 26 S ; > 170,80 170,136 R "" ; > 168,66 146,14 B "" ; > 152,86 100,106 O "" ; t 188 128 "peso" 13 R ; t 118 14 "normal" 13 B ; t 80 92 "fricción si sube" 12 K ; t 276 132 "α" 15 K | El peso se separa en dos: una parte aprieta la rampa y otra jala hacia abajo.

Paralela a la rampa: m g sen α. Perpendicular: m g cos α. Por eso la normal **no** siempre vale el peso.

::: Baja un costal
? Un costal de 40 kg se suelta en una rampa de 30°. μ = 0.2, sen 30° = 0.5, cos 30° ≈ 0.87. ¿Qué aceleración tiene?
Jala: 40 × 9.8 × 0.5 = 196 N.
Normal: 40 × 9.8 × 0.87 ≈ 341 N.
Fricción: 0.2 × 341 ≈ 68 N.
Neta: 196 − 68 = 128 N.
128 ÷ 40 = 3.2.
= 3.2 m/s². La masa se habría cancelado desde el principio.
:::

## Dos cuerpos y una cuerda
::: La cubeta y el bulto
? Una cuerda pasa por una polea ligera. De un lado cuelgan 6 kg y del otro 4 kg. ¿Aceleración y tensión?
Neta del sistema: (6 − 4) × 9.8 = 19.6 N.
Masa total: 10 kg. a = 1.96 m/s².
Tensión, viendo el de 4 kg: 4 × 9.8 + 4 × 1.96 = 39.2 + 7.84 = 47.04.
= 1.96 m/s² y unos 47 N. La tensión queda entre los dos pesos, 39.2 y 58.8 N.
:::

## Momento lineal: lo que se conserva en un choque
p = m v. Si no hay fuerzas externas importantes, el total antes es igual al total después.

::: Choque en la feria
? Un carrito de 200 kg a 3 m/s alcanza a otro de 300 kg en reposo y se quedan unidos. ¿Con qué velocidad siguen?
Antes: 200 × 3 = 600.
Después: 500 × v = 600.
v = 1.2 m/s.
= 1.2 m/s.
:::

¿Y la energía cinética? Antes: 900 J. Después: 360 J. El momento se conservó, la energía **mecánica** no: 540 J se volvieron calor, sonido y deformación.

## Impulso: alargar el tiempo
F × Δt = Δp. Para detenerte, el cambio de momento es el mismo. Si el tiempo crece 10 veces, la fuerza baja a la décima parte. Es la razón de las bolsas de aire, las rodillas dobladas al caer y las zonas que se arrugan en un auto.

!graph 1500 9000 tablero_0.01_s:9000 cinturón_0.05_s:1800 bolsa_de_aire_0.1_s:900 | Fuerza media, en newtons, sobre una cabeza de 6 kg que venía a 15 m/s.

## Lo que hay que desaprender
- “Acción y reacción están en el mismo diagrama.” Nunca: actúan en cuerpos distintos.
- “La fuerza centrípeta es otra fuerza más.” Es el nombre del resultado; la produce la tensión, la gravedad o la fricción.
- “En un choque, el más pesado pega más fuerte.” Las fuerzas son iguales.

## Proyecto: huevo a salvo
Diseñen un empaque de menos de 100 g para dejar caer un huevo crudo desde 5 m. Antes de probar, calculen la velocidad de llegada y estimen el tiempo de frenado. Midan cuánto se aplastó el empaque y calculen la fuerza media. ¿Qué cambiarían para reducirla a la mitad?

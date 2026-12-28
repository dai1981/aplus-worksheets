## Futaleufú sin turbinas a la vista
Cerca de Esquel, el agua de un embalse cae más de 150 metros por un túnel y mueve cuatro turbinas. Desde afuera solo ves un lago quieto. Toda la electricidad de una fábrica de aluminio en Puerto Madryn estaba «guardada» en la **altura** de esa agua.

::: ¿Cuánto da?
? Caudal 330 m³/s, desnivel útil 150 m, rendimiento 90 %. ¿Potencia?
Cada segundo caen 330.000 kg.
330000 · 9,8 · 150 ≈ 485.000.000 J por segundo.
485 MW · 0,9.
= Unos 437 MW. Es cercano a la potencia instalada de la central.
:::

## Trabajo de una fuerza variable
Si F cambia, W es el **área** bajo la curva F–x.

!fn 0 10 0 50 2 10 4*x@0:10 | Horizontal: estiramiento (cm). Vertical: fuerza (N) de un resorte. Área del triángulo: ½ · 0,10 m · 40 N = 2 J.

De ahí sale Ee = ½ · k · x². Con k = 400 N/m y x = 0,1 m: 2 J. Mismo resultado.

## Conservativas y no conservativas
Una fuerza es **conservativa** si su trabajo no depende del camino, o, lo que es igual, si en un recorrido cerrado da cero.

| Conservativas | No conservativas |
| peso | rozamiento |
| elástica | resistencia del aire |
| eléctrica | la de un motor, la de tu mano |

El peso hace W = −m · g · Δh. Subir y volver: 0. El rozamiento frena a la ida **y** a la vuelta.

**Teorema general**: W(no conservativas) = ΔEm.

## Un problema con todo
::: Resorte, piso y rampa
? Un resorte (k = 800 N/m) comprimido 0,20 m lanza un bloque de 0,5 kg. Cruza 2 m de piso con μ = 0,3 y sube una rampa lisa. ¿Hasta qué altura? g = 10.
Energía inicial: ½ · 800 · 0,04 = 16 J.
Rozamiento: 0,3 · 5 · 2 = 3 J.
Quedan 13 J, que pasan a altura.
h = 13 : (0,5 · 10).
= 2,6 m. Con Newton serían tres etapas; con energía, tres renglones.
:::

## El rulo
¿Desde qué altura hay que soltar un carrito para que complete un rulo de radio R sin caerse? Arriba necesita v² = g · R. Por energía: m · g · h = m · g · 2R + ½ · m · g · R → **h = 2,5 · R**.

!draw 320 170 ; c K 4 "M14 12C40 60 60 150 130 152L300 152" ; o 200 102 50 W ; o 14 10 6 R ; o 200 52 6 R ; ~ 14,12 300,12 S 2 ; ~ 200,52 300,52 S 2 ; > 290,150 290,54 K "" ; t 270 100 "2R" 14 K ; t 160 30 "h = 2,5 R, como mínimo" 13 K | Con 2R no alcanza: llegaría arriba con velocidad cero y se caería antes.

## Diagramas de energía
Graficá Ep contra la posición y una recta horizontal con la energía total. Donde se cruzan, la partícula **da la vuelta**. Un mínimo es equilibrio estable; un máximo, inestable. Con esta herramienta se piensan desde un péndulo hasta una molécula.

## Potencia en la ruta
Contra el aire, la fuerza crece con v² y la potencia, con **v³**. Pasar de 100 a 130 km/h: (1,3)³ ≈ 2,2 veces más potencia para vencer el aire. Por kilómetro recorrido, 1,7 veces más energía. Ir a 110 es, literalmente, plata.

## Escape
Para irse de la Tierra sin volver: ½ · v² = G · M : R → 11,2 km/s. No depende de la masa ni de la dirección (sin aire). Un cohete no necesita alcanzarla de golpe: empuja durante minutos.

## Escalera de errores
1. Usar W = F · d con la fuerza en ángulo: falta el coseno.
2. Contar el peso dos veces: como trabajo **y** como Ep.
3. Poner x en centímetros en ½ · k · x².
4. «La energía se perdió»: decí **adónde** fue.

## Rebote con números
Soltá una pelota desde 1 m, filmá y medí las alturas h₁, h₂, h₃. El cociente hₙ₊₁ : hₙ es la fracción de energía que conserva. ¿Es constante? Probá pelota de tenis, de básquet y de tenis **helada** en el freezer. Predecí la altura del quinto rebote.

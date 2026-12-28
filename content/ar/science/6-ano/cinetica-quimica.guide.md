## La heladera es un freno
Una chuleta fuera de la heladera se pudre en un día; adentro, en cuatro; en el freezer dura meses. Nadie cambió la reacción. Cambió **k**, la constante de velocidad. Esta página es sobre cómo medir, predecir y manejar el tiempo de la Química.

## Velocidad media e instantánea
!trend 0 0.2 1 0_s:1 100_s:0.71 200_s:0.5 300_s:0.35 400_s:0.25 500_s:0.18 600_s:0.12 | Concentración de un reactivo (mol/L). La pendiente se achica: la velocidad baja.

Para aA + bB → cC: v = −(1 : a) · Δ[A] : Δt = (1 : c) · Δ[C] : Δt. Se divide por el coeficiente para que dé **una sola** velocidad.

## Hallar los órdenes con una tabla
| Exp. | [NO] | [O₂] | v |
| 1 | 0,01 | 0,01 | 0,0025 |
| 2 | 0,02 | 0,01 | 0,0100 |
| 3 | 0,01 | 0,02 | 0,0050 |

::: Leer la tabla
? 2 NO + O₂ → 2 NO₂. ¿Órdenes y constante?
De 1 a 2: [NO] × 2, v × 4. Orden 2.
De 1 a 3: [O₂] × 2, v × 2. Orden 1.
k = 0,0025 : (0,01² · 0,01).
= v = k · [NO]² · [O₂], con k = 2500 L²/(mol²·s). Orden total 3.
:::

Acá coinciden con los coeficientes por **casualidad**. En general no.

Unidades de k: orden 0, mol/(L·s); 1, 1/s; 2, L/(mol·s). Sirve para verificar.

## Orden 1 y semivida
En orden 1, la semivida es constante: t½ = 0,693 : k. En el gráfico de arriba, 200 s: de 1 a 0,5 y de 0,5 a 0,25. Siguen esa ley la desintegración radiactiva y la eliminación de muchos **remedios**.

::: Por qué «cada 8 horas»
? Un medicamento tiene semivida de 4 h. ¿Qué fracción queda a las 8 h? ¿Y a las 24 h si no tomás otra dosis?
8 h: 2 semividas, {1/4}.
24 h: 6 semividas, {1/64}.
= 25 % y 1,6 %. Saltear una toma deja al cuerpo casi sin nada.
:::

## Choques: no alcanza con encontrarse
Hacen falta energía suficiente (**Ea**) y **orientación**. En un gas hay miles de millones de choques por segundo y casi todos fracasan.

!fn 0 10 0 10 2 2 11*x^2*exp(-0.45*x^2)@0:10 5.6*x^2*exp(-0.22*x^2)@0:10 x=4.5 | Reparto de energías. Verde: frío; naranja: caliente. A la derecha de la línea punteada están las que pueden reaccionar: con calor son muchas más.

## Arrhenius
k = A · e^(−Ea : RT). En forma de recta: ln k = ln A − (Ea : R) · (1 : T).

Regla casera: +10 °C, el doble o el triple de rápido. En la olla a presión, a 120 °C, los porotos tardan una cuarta parte.

::: Energía de activación
? A 300 K, k = 0,02; a 320 K, k = 0,08. R = 8,31.
ln(0,08 : 0,02) = ln 4 = 1,386.
1 : 300 − 1 : 320 ≈ 0,000208.
Ea = 1,386 · 8,31 : 0,000208.
= Unos 55.000 J/mol = 55 kJ/mol.
:::

## Catalizadores
Ofrecen **otro camino**, con menos Ea. No cambian ΔH, ni K, ni la cantidad de producto. Se recuperan.

| Tipo | Ejemplo |
| heterogénea | escape del auto: Pt, Pd, Rh |
| homogénea | esterificación con H₂SO₄ |
| enzimática | catalasa: millones de moléculas por segundo |

El **ozono** lo destruye el cloro de los CFC: un solo átomo rompe unas 100.000 moléculas. La Argentina mide la capa desde Ushuaia, Marambio y Río Gallegos. Gracias al Protocolo de Montreal, se está recuperando.

## Mecanismo
Casi todas las reacciones ocurren en pasos. El más **lento** manda, como el peaje con una sola cabina. La ecuación de velocidad da pistas de ese paso; la ecuación balanceada, no.

## Errores de redacción
«El catalizador inicia la reacción.» La acelera.
«Al aumentar la temperatura baja la Ea.» La Ea es la misma; hay **más moléculas** que la superan.

## Reloj de tiza
Media tiza entera, media en trozos y media molida, en vinagre. Cronometrá. Repetí con vinagre diluido a la mitad y con vinagre tibio. Armá un plan que cambie **una** variable por vez. ¿Podés estimar el orden respecto del ácido?

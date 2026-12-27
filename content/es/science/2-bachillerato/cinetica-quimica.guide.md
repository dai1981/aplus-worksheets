## ¿Por qué no arde el papel que estás tocando?
El papel y el oxígeno llevan horas en contacto, y la reacción entre ellos libera muchísima energía. Termodinámicamente «quieren» arder. No lo hacen porque falta el empujón inicial. La **termodinámica** dice si puede ocurrir. La **cinética**, si llegarás a verlo.

## Velocidad, bien definida
Para a A + b B → c C + d D:

v = −(1/a)·Δ[A] : Δt = (1/c)·Δ[C] : Δt, en mol/(L·s)

Dividir entre el coeficiente hace que haya **una sola** velocidad. En 2 N₂O₅ → 4 NO₂ + O₂, si el O₂ aparece a 0,01 mol/(L·s), el NO₂ lo hace a 0,04 y el N₂O₅ desaparece a 0,02.

## Órdenes: se miden, no se adivinan
v = k·[A]ᵐ·[B]ⁿ

::: Tabla de experimentos
? Con [A] = 0,1 y [B] = 0,1, v = 2·10^−3. Con [A] = 0,2 y [B] = 0,1, v = 8·10^−3. Con [A] = 0,1 y [B] = 0,2, v = 4·10^−3. Halla órdenes y k.
Experimentos 1 y 2: A se duplica, v ×4 → orden 2.
Experimentos 1 y 3: B se duplica, v ×2 → orden 1.
v = k·[A]²·[B]
k = 0,002 : (0,01 · 0,1) = 2
= Orden total 3; k = 2 L²/(mol²·s).
:::

Compara siempre dos filas en las que **solo cambie una** concentración. Los coeficientes de la ecuación no sirven, salvo en un paso elemental.

Unidades de k: orden 1, s^−1; orden 2, L/(mol·s). Si en el examen te dan k con unidades, te están diciendo el orden.

## Gráficas que delatan el orden
!fn 0 10 0 1 2 0.2 1-0.12*x@0:8.3 exp(-0.35*x) 1/(1+0.6*x) | [A] frente al tiempo. Verde, orden 0 (recta); naranja, orden 1; azul, orden 2.

En orden 1, la **semivida** no depende de cuánto quede: t½ = ln 2 : k. Es la misma ley de la radiactividad y de muchos medicamentos.

## Colisiones y complejo activado
Un choque sirve si tiene **energía** suficiente y **orientación** adecuada. En la cima de la barrera, el **complejo activado**: ni reactivo ni producto. Un **intermedio** es otra cosa: está en un valle entre dos cimas, y a veces se puede aislar.

Ea(directa) − Ea(inversa) = ΔH. Con una directa de 80 y ΔH = −50, la inversa es 130 kJ/mol.

## Arrhenius
k = A·e^(−Ea : RT)

::: Diez grados más
? Ea = 50 kJ/mol. ¿Cuánto crece k entre 298 K y 308 K? (R = 8,314)
ln(k₂ : k₁) = (50 000 : 8,314)·(1 : 298 − 1 : 308)
≈ 6014 · 0,000109 ≈ 0,655
e elevado a 0,655 ≈ 1,9
= Casi el doble. De ahí la vieja regla de los diez grados, que solo vale para energías de ese tamaño.
:::

Al subir T no aumenta mucho el número de choques (menos de un 2 %). Lo que se dispara es la **fracción** con energía suficiente. Esa frase vale un punto.

Error de unidades clásico: Ea en kJ y R en J.

## Catalizadores
Dan **otro camino** con menos Ea. No cambian ΔH, ni K, ni el equilibrio: aceleran por igual ida y vuelta.

| Tipo | Ejemplo |
| homogéneo | ácido en la esterificación |
| heterogéneo | Pt, Pd, Rh en el coche |
| enzimático | catalasa, amilasa |

El convertidor del coche reduce NO y oxida CO. En frío casi no trabaja: por eso los trayectos cortos contaminan más por kilómetro.

## Mecanismos
El paso **más lento** marca el ritmo, como la caja más lenta del súper. Para NO₂ + CO → NO + CO₂, la experiencia da v = k·[NO₂]². Luego el paso lento es NO₂ + NO₂; el CO entra después y no aparece en la ley.

## Verdadero o falso razonado
- «Si ΔG < 0, la reacción es rápida». Falso.
- «k depende de la concentración». Falso: de T y del catalizador.
- «El catalizador aumenta el rendimiento en el equilibrio». Falso: llega antes al mismo sitio.
- «Aumentar la presión acelera las reacciones entre gases». Verdadero: aumenta la concentración.

## Reloj de vitamina C
Mezcla povidona yodada muy diluida, vitamina C y agua oxigenada con almidón. Durante un tiempo, nada; de repente, **azul**. Cambia una concentración cada vez y cronometra. 1 : t es proporcional a la velocidad: haz tu propia tabla y saca un orden.

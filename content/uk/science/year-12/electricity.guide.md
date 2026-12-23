## Definitions that are worth a mark each

| Quantity | In words |
| current | rate of flow of charge |
| p.d. | *work done* per unit charge |
| **e.m.f.** | energy given to each unit of charge by the source |
| resistance | p.d. ÷ current |
| resistivity | RA ÷ L, a property of the *material* |

::: Count electrons
? 0.25 A. How many pass a point in one second?
0.25 ÷ (1.60 × 10⁻¹⁹)
= 1.6 × 10¹⁸
:::

::: And how slowly!
? I = nAvq. Copper has 8.5 × 10²⁸ free electrons per m³, the wire is 1.0 mm² (1.0 × 10⁻⁶ m²), I = 1.0 A.
v = 1.0 ÷ (8.5 × 10²⁸ × 1.0 × 10⁻⁶ × 1.60 × 10⁻¹⁹)
= 7 × 10⁻⁵ m s⁻¹: 26 cm in an hour. A snail is faster. The lamp lights at once because *all* of them start together
:::

## Resistivity: the squared mistake

**R = ρL ÷ A**

::: Constantan
? L = 0.800 m, d = 0.27 mm, R = 6.85 Ω.
A = π × (0.135 × 10⁻³)² = 5.73 × 10⁻⁸ m²
ρ = 6.85 × 5.73 × 10⁻⁸ ÷ 0.800
= 4.9 × 10⁻⁷ Ω m
:::

::: Where to spend your effort
? Uncertainties: L ± 1 mm in 800, R ± 0.05 in 6.85, d ± 0.01 in 0.27 mm. What is the percentage for ρ?
0.125% + 0.73% + 2 × 3.7%
0.125 + 0.73 + 7.4 = 8.255
= About 8%, nearly all of it from the **diameter**, since it counts twice. Measure it at several places and in two directions with a micrometer, and check the zero
:::

**Stretch a wire** to twice its length: volume stays the same, A is halved, so R becomes *four* times as big. That is how a strain gauge on the Humber or the Severn Bridge works.

**Superconductor:** below a *critical temperature* ρ is exactly zero. In 1911 Heike Kamerlingh Onnes saw the resistance of mercury drop to nothing at 4.2 K. Used in scanners and particle accelerators.

## Characteristics

::: Read the axis
? An exam graph has V across and I up, another I across and V up. A lamp: which way does the curve bend each time?
= I against V: gets flatter. V against I: gets steeper. In both cases V ÷ I rises
:::

| Component | Because |
| lamp | hotter → lattice ions vibrate more → more collisions |
| NTC thermistor | hotter → **more charge carriers** are released |
| diode | conducts forwards only from about 0.6 V |

::: Two effects at once
? In a thermistor the ions vibrate more, too, when it is hot. Why does its resistance fall all the same?
= The number of free carriers grows much faster than the collisions slow them down
:::

## Kirchhoff’s laws are conservation laws

- **First:** what flows into a junction flows out. (*Charge* is conserved.)
- **Second:** round any closed loop the sum of the e.m.f.s = the sum of the p.d.s. (*Energy* is conserved.)

::: Reduce it step by step
? 12 V, 4.0 Ω in series with a pair of 6.0 Ω and 12 Ω in parallel.
6.0 × 12 ÷ (6.0 + 12) = 4.0
4.0 + 4.0 = 8.0
12 ÷ 8.0 = 1.5
1.5 × 4.0 = 6.0
6.0 ÷ 6.0 = 1.0
6.0 ÷ 12 = 0.5
= 1.5 A from the battery, 6.0 V across the pair, 1.0 A and 0.5 A in the branches
:::

## Internal resistance

ε = V + Ir, so **V = ε − Ir**: a straight line y = c + mx.

| I (A) | 0.20 | 0.40 | 0.60 | 0.80 | 1.00 |
| V (V) | 1.40 | 1.28 | 1.16 | 1.04 | 0.92 |

!fn 0 1.2 0 1.8 0.2 0.2 1.52-0.6*x 0.2,1.4 0.4,1.28 0.6,1.16 0.8,1.04 1,0.92 | Across: I. Up: V. The intercept is the e.m.f., the gradient is −r.

::: Read off ε and r
(1.40 − 0.92) ÷ (1.00 − 0.20) = 0.6
1.40 + 0.20 × 0.6 = 1.52
= r = 0.60 Ω, ε = 1.52 V
:::

::: The car that will not start
? Battery 12.6 V, r = 0.020 Ω. The starter draws 180 A. Why do the headlights go dim?
12.6 − 180 × 0.020 = 9.0
= Only 9.0 V are left at the terminals. In winter r is even higher
:::

::: Maximum power
? ε = 6.0 V, r = 2.0 Ω. Work out the power in R for 1, 2 and 4 Ω.
6 ÷ 3 = 2 → 2 × 2 × 1 = 4
6 ÷ 4 = 1.5 → 1.5 × 1.5 × 2 = 4.5
6 ÷ 6 = 1 → 1 × 1 × 4 = 4
= Greatest when **R = r**. But then half of the energy is wasted inside the battery
:::

## Potential divider

V_out = V_in × R₂ ÷ (R₁ + R₂)

::: Frost alarm
? 5.0 V, R₁ = thermistor, R₂ = 10 kΩ fixed, output across R₂. At 20 °C the thermistor has 10 kΩ, at 0 °C 32 kΩ. What does the output do? How do you make it *rise* in the cold?
5.0 × 10 ÷ 20 = 2.5
5.0 × 10 ÷ 42 is about 1.19
= It falls from 2.5 V to 1.2 V. Swap the two: take the output across the thermistor
:::

::: The voltmeter changes the result
? Two 1.0 MΩ resistors in series on 6.0 V. A cheap meter of 1.0 MΩ is put across one of them. What does it show?
The pair in parallel: 0.50 MΩ.
6.0 × 0.50 ÷ 1.50 = 2.0
= 2.0 V instead of 3.0 V. An ideal voltmeter has infinite resistance, an ideal ammeter none
:::

**Oliver Heaviside** from Camden Town left school at 16, was half deaf, and never had a proper post. He worked out how signals travel along telegraph cables, and gave us words such as *conductance*, *impedance* and *inductance*. When people objected that his methods were not proved, he said: "Shall I refuse my dinner because I do not fully understand the process of digestion?"

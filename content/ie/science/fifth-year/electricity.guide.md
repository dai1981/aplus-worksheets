## Why does the car light go dim?

You turn the key and for a second the headlights fade. The battery says 12 V. Where did the volts go? They got lost *inside the battery*. This page takes you there.

## Definitions, word for word

They are asked every year.

| | Definition |
| **potential difference** | work done per coulomb in bringing a charge from one point to the other: V = W ÷ Q |
| **volt** | 1 V if 1 J is needed to bring 1 C |
| **ampere** | 1 A = 1 C passing per second |
| **resistance** | ratio of V to I for a conductor |
| **resistivity** | ρ = RA ÷ l, in Ω m |

## Show it: resistors

**In series.** The same I flows in all. V = V₁ + V₂. So IR = IR₁ + IR₂. Divide by I: **R = R₁ + R₂**. ∎

**In parallel.** The same V is across both. I = I₁ + I₂. So V/R = V/R₁ + V/R₂. Divide by V: **1/R = 1/R₁ + 1/R₂**. ∎

::: Mixed
? 10 Ω in series with (6 Ω ∥ 12 Ω), 14 V. Find the current in each.
Pair: 1/R = {1/6} + {1/12} = {1/4}, R = 4 Ω
Total 14 Ω, I = 1.0 A
The pair has 4 V: 4 ÷ 6 is about 0.67 A, 4 ÷ 12 is about 0.33 A
= 1.0 A, 0.67 A, 0.33 A
:::

## Resistivity

::: How long is the wire on the reel?
? Copper, ρ = 1.7 × 10⁻⁸ Ω m, diameter 0.50 mm, R = 2.6 Ω.
A = π × (0.25 × 10⁻³)², about 1.96 × 10⁻⁷ m²
l = RA ÷ ρ = 2.6 × 1.96 × 10⁻⁷ ÷ 1.7 × 10⁻⁸
= About 30 m
:::

*In the lab:* measure the diameter at **several places** with a micrometer, note its zero error, pull the wire straight, do not let it heat up. The diameter is squared, so an error of 2% there makes 4% in ρ.

## Metals, semiconductors, and warm hands

| Heat it | Resistance | Why |
| metal | rises, in a line | the ions shake more and get in the way |
| **thermistor** (semiconductor) | falls, in a curve | more electrons are set free |

**Doping:** a trace of phosphorus gives extra electrons (**n-type**), a trace of boron gives holes (**p-type**). Put them together: a **p–n junction**. Forwards it conducts from about 0.6 V (silicon), backwards it does not: a diode, an LED, a solar cell. At the Intel plant in Leixlip and the Tyndall institute in Cork, this one page is the whole business.

## E.m.f. and internal resistance

A real cell has a small *r* inside. **E = I(R + r)**, so **V = E − Ir**. The part Ir is the "lost volts".

::: The car
? 12.6 V, r = 0.015 Ω. The starter draws 180 A.
Ir = 180 × 0.015 = 2.7 V
12.6 − 2.7
= 9.9 V are left for the lamps. In winter r is greater, and it won’t start.
:::

::: Find E and r
? With 5.0 Ω the current is 0.28 A, with 2.0 Ω it is 0.62 A.
E = 0.28 × (5.0 + r) = 0.62 × (2.0 + r)
1.40 + 0.28r = 1.24 + 0.62r
0.16 = 0.34r, r is about 0.47
E = 0.28 × 5.47
= r is about 0.47 Ω; E is about 1.53 V
:::

Plot V against I: the line starts at E and falls with the slope −r.

## Potential divider

**V_out = V × R₂ ÷ (R₁ + R₂)**

::: A frost alarm for a glasshouse in Skerries
? 5.0 V; on top 10 kΩ, below it a thermistor: 4 kΩ at 20 °C, 13 kΩ at 0 °C. What is V_out?
20 °C: 5 × {4/14}, about 1.4 V
0 °C: 5 × {13/23}, about 2.8 V
= It rises in the cold. At 2.5 V a transistor can switch on the heater.
:::

With a **metre bridge** or **Wheatstone bridge** nothing flows in the galvanometer when **R₁/R₂ = R₃/R₄**. Its beauty is that you do not measure a current. You look for *zero*, and zero is zero on every meter.

## Joule’s law

**P = I²R.** Heat ∝ I². Plot Δθ against I²: a line through zero.

::: Kettle at two voltages
? A 230 V, 2,300 W kettle is taken to a country with 115 V.
R = 230² ÷ 2,300 = 23 Ω
P = 115² ÷ 23 = 575 W
= Not half, but a *quarter* of the power. Tea takes four times as long.
:::

## Test yourself

1. How many electrons pass each second when 2 A flow? (e = 1.6 × 10⁻¹⁹ C)
2. Three resistors of 6 Ω: give all four total values that you can make with all three.
3. A battery has E = 9.0 V and gets short-circuited: 6.0 A. What is r?

*Answers: 1. 1.25 × 10¹⁹. 2. 18, 9, 4 and 2 Ω. 3. 1.5 Ω.*

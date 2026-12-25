## Jug, toaster, heater: click!

A winter morning. The heater is on. You put on the jug and the toaster *at the same power board*. Click, dark. The fuse was not nasty; it did a sum. So let us do the same sum, before it does.

| Appliance | Power (W) | Current at 230 V (A) |
| heater | 2400 | 10.4 |
| jug | 2200 | 9.6 |
| toaster | 900 | 3.9 |

10.4 + 9.6 + 3.9 = 23.9 A. A power board is made for 10 A.

## Three quantities

| | Symbol, unit | Picture | Formula |
| current | I, ampere | how much water flows past | I = q ÷ t |
| voltage | V, volt | how high the water falls | V = ΔE ÷ q |
| resistance | R, ohm (Ω) | how narrow the pipe is | R = V ÷ I |

And **P = VI**: energy each second. Current is *not* used up; it is energy that each charge hands over.

- **Ammeter** in series: "open the pipe and let it all run through". Tiny resistance.
- **Voltmeter** in parallel: "one finger here, one there". Huge resistance.

## Series, parallel

| | Series | Parallel |
| current | the same everywhere | splits; adds up |
| voltage | shared; adds up to the supply | the same on each branch |
| total R | R₁ + R₂ | {1/R} = {1/R₁} + {1/R₂}, **smaller** than the smallest |

*Why smaller?* Another lane on the motorway. Each lane may be narrow, but more cars get through.

**Shortcuts:** two *equal* resistors in parallel: half. Two different ones: product ÷ sum.

::: A mixed circuit, slowly
? 12 V battery. 4.0 Ω in series with a pair of 6.0 Ω and 12 Ω in parallel. Find every current.
Pair: 6.0 × 12 ÷ (6.0 + 12) = 4.0 Ω
Total: 4.0 + 4.0 = 8.0 Ω
I = 12 ÷ 8.0 = 1.5 A
Voltage of the pair: 1.5 × 4.0 = 6.0 V
6.0 ÷ 6.0 = 1.0 A and 6.0 ÷ 12 = 0.50 A
= 1.5 A in the main wire; it splits into 1.0 A and 0.50 A. Check: 1.0 + 0.50 = 1.5
:::

!draw 460 220 ; - 60,40 150,40 K 3 ; r 150 28 60 24 W+K ; t 180 45 "4.0 Ω" 14 ; - 210,40 270,40 K 3 ; o 270 40 5 K ; - 270,40 270,86 K 3 ; - 270,40 380,40 K 3 ; - 380,40 380,86 K 3 ; r 244 86 52 26 W+K ; t 270 104 "6.0 Ω" 14 ; r 354 86 52 26 W+K ; t 380 104 "12 Ω" 14 ; - 270,112 270,180 K 3 ; - 380,112 380,180 K 3 ; o 270 180 5 K ; - 380,180 196,180 K 3 ; - 184,180 60,180 K 3 ; - 60,180 60,40 K 3 ; - 184,160 184,200 K 3 ; - 196,170 196,190 K 6 ; t 190 214 "12 V" 14 ; > 90,24 130,24 R "" ; t 88 16 "1.5 A" 14 R ; > 250,56 250,80 R "" ; t 222 74 "1.0" 14 R ; > 400,56 400,80 R "" ; t 428 74 "0.5" 14 R | Always work from the inside out: pair → total → current → back to the pair.

## Which lamp is brighter?

Brightness goes with **power**, not with resistance alone.

- In **series** I is the same → P = I²R → the *bigger* R shines brighter.
- In **parallel** V is the same → P = V² ÷ R → the *smaller* R shines brighter.

Same two lamps, opposite answer! Decide first *what is shared*, then choose the formula.

::: What if one lamp is removed?
? Two equal lamps in parallel on a car battery. One fails. What about the other?
Its voltage is still 12 V. (Only the total current halves.)
= Unchanged
:::

## Wires have resistance, too

> R = ρL ÷ A

Longer → more. Thicker → less. Double the *diameter* → four times the area → a quarter of R.

An extension lead rolled up on its drum with a heater at the end can melt. Unroll it.

## The high-voltage line across Cook Strait

Power from Benmore goes to the North Island as direct current at **350 000 V**. Why so much? Loss in the wire is I²R. For the same power, ten times the voltage means a tenth of the current, and a *hundredth* of the loss.

::: Compare
? 10 MW through 20 Ω of line, at 100 kV and at 10 kV.
I = 10 000 000 ÷ 100 000 = 100 A → loss 100² × 20 = 200 000 W, 2 %
I = 10 000 000 ÷ 10 000 = 1000 A → loss 1000² × 20 = 20 000 000 W
= At 10 kV you would lose more than you send. It cannot work
:::

## Paying for it

1 kWh = 1000 W for 1 hour. Heater 2.4 kW × 5 h = 12 kWh. At 32 c: $3.84 each evening.

## Real cells

A battery warms up when it works hard: it has **internal resistance** r.

> V = ε − Ir

A starter motor pulls 200 A. With r = 0.010 Ω, 2.0 V are lost inside: 12.6 − 2.0 = 10.6 V. That is why the headlights go dim for a moment.

## Exam traps

- 1/R calculated, and forgotten to *turn over*
- mA as A, kW as W
- "The second lamp gets less current." Not in series.
- the voltmeter drawn into the loop

## For families

Never open a plug or an appliance. But you may add up: read the watts on everything that hangs on *one* power board. More than 2300 W? Then move something to another wall socket. That is a real fire risk removed with one sum.

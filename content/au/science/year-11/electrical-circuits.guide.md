## 230 volts, 10 amperes, 30 milliamperes

These three numbers are printed in every Australian household. 230 V comes from the wall. 10 A is what a normal socket may supply. 30 mA is what a safety switch lets pass before it cuts off the power. At the end of this unit you should be able to explain why the third one is so much smaller than the second one.

## The quantities, with a picture

Imagine a conveyor belt with bags of sand. 

| Quantity | Picture | Formula | Unit |
| current *I* | bags per second | Q ÷ t | A = C/s |
| potential difference *V* | energy per bag | W ÷ Q | V = J/C |
| resistance *R* | how hard is it to get through? | V ÷ I | Ω |
| power *P* | energy per second | VI | W |

**Current is not used up.** The same number of bags comes back. What they have left behind is their *energy*.

::: Slow electrons
? A copper wire of 1.0 mm² carries 5.0 A. Copper has 8.5 × 10²⁸ free electrons per m³. How fast do they drift? (I = nAve)
v = 5.0 ÷ (8.5 × 10²⁸ × 1.0 × 10⁻⁶ × 1.6 × 10⁻¹⁹)
= About 3.7 × 10⁻⁴ m/s: 1.3 m per *hour*. But the light goes on at once, since the field starts to push all electrons at the same time
:::

## Ohm's law is not always true

R = V ÷ I is the *definition* and always holds. **Ohm's law** says that R is *constant*, and this is only the case for metals at a constant temperature.

| Component | I–V curve | Reason |
| fixed resistor | straight line through 0 | ohmic |
| filament lamp | gets flatter | hotter → ions vibrate more → R rises |
| diode, LED | nothing until about 0.6–3 V, then steep | one direction only |
| thermistor (NTC) | R *falls* when warm | more free charge carriers |

> **R = ρL ÷ A**: twice as long → twice as much; twice the *diameter* → a **quarter**.

::: Extension lead
? A 20 m lead has copper conductors of 1.0 mm² (ρ = 1.7 × 10⁻⁸ Ω m). There *and* back. What is its resistance? How much voltage is lost at 10 A?
L = 40 m: R = 1.7 × 10⁻⁸ × 40 ÷ 1.0 × 10⁻⁶ = 0.68 Ω
V = 10 × 0.68 = 6.8 V; P = 6.8 × 10 = 68 W
= 68 W of heat. If the lead is rolled up, it can't get rid of this and may melt. *Always unroll it completely*
:::

## Series and parallel

!draw 360 176 ; - 20,30 160,30 K 3 ; - 160,30 160,130 K 3 ; - 160,130 20,130 K 3 ; - 20,130 20,92 K 3 ; - 20,68 20,30 K 3 ; - 8,68 32,68 K 3 ; - 14,92 26,92 K 5 ; r 46 20 34 20 W ; r 102 20 34 20 W ; t 63 35 "R₁" 13 ; t 119 35 "R₂" 13 ; t 92 84 "same current" 13 B ; t 92 160 "series" 15 ; - 210,20 330,20 K 3 ; - 210,20 210,62 K 3 ; - 210,86 210,130 K 3 ; - 210,130 330,130 K 3 ; - 198,62 222,62 K 3 ; - 204,86 216,86 K 5 ; - 270,20 270,56 K 3 ; - 270,94 270,130 K 3 ; - 330,20 330,56 K 3 ; - 330,94 330,130 K 3 ; r 260 56 20 38 W ; r 320 56 20 38 W ; t 270 80 "R₁" 13 ; t 330 80 "R₂" 13 ; t 270 160 "parallel: same voltage" 14 | Houses are wired in parallel: every appliance gets its 230 V.

| | Series | Parallel |
| Current | the same everywhere | is shared out |
| Voltage | is shared out | the same everywhere |
| R(total) | R₁ + R₂ (*larger* than the largest) | 1/R = 1/R₁ + 1/R₂ (*smaller* than the smallest) |

::: A mixed circuit, step by step
? 12 V battery; 2.0 Ω in series with a parallel pair of 6.0 Ω and 3.0 Ω. Find all currents.
Pair: 1/R = 1/6 + 1/3 = 1/2 → 2.0 Ω. Total: 4.0 Ω. I = 12 ÷ 4.0 = 3.0 A
Over the pair: 3.0 × 2.0 = 6.0 V
6.0 ÷ 6.0 = 1.0 A; 6.0 ÷ 3.0 = 2.0 A
= 3.0 A splits into 1.0 A and 2.0 A. Check: 1.0 + 2.0 = 3.0 ✓ (*Kirchhoff*: what flows in flows out)
:::

::: Potential divider with a sensor
? 5.0 V across 10 kΩ and an NTC in series. The output is taken over the NTC. At 25 °C it has 10 kΩ, at 40 °C 5.3 kΩ. V(out)?
25 °C: 5.0 × 10 ÷ 20 = 2.5 V
40 °C: 5.0 × 5.3 ÷ 15.3
= 2.5 V and about 1.7 V. A chip reads the voltage and switches on the fan
:::

## Power and the bill

> P = VI = I²R = V²/R. Energy: **1 kWh = 3.6 MJ**

*Which one of the three?* I is the same (series, cables) → I²R. V is the same (parallel, home) → V²/R.

::: What does it cost?
? A 2.4 kW heater runs 5 hours a day for 90 days, at 32 c per kWh. And a heat pump that produces the same heat with a quarter of the electricity?
2.4 × 5 × 90 = 1080 kWh × 0.32 = $345.60
÷ 4
= $345.60 against $86.40
:::

::: Why are power lines at 500 000 V?
? 400 MW are to be sent through lines of 10 Ω in total. Loss at a) 100 kV b) 500 kV?
a) I = 4.0 × 10⁸ ÷ 1.0 × 10⁵ = 4000 A; I²R = 1.6 × 10⁸ W = 160 MW
b) I = 800 A; I²R = 6.4 MW
= 40% lost against 1.6%. *Five times the voltage, a twenty-fifth of the loss.* In a country with one of the longest connected grids in the world, this decides a lot
:::

## Real cells

> **ε = V + Ir**: part of the voltage is lost inside the cell.

::: A tired battery
? A car battery: ε = 12.6 V, r = 0.020 Ω. The starter motor draws 150 A. Terminal voltage? In old age r = 0.050 Ω. And then?
12.6 − 150 × 0.020 = 9.6 V
12.6 − 150 × 0.050 = 5.1 V
= That is why the headlights go dim when you start the car, and why an old battery still shows 12.6 V *without* a load
:::

In the lab: plot V against I. Intercept = ε, gradient = **−r**.

## The three numbers explained

- **Circuit breaker** (10–20 A) protects the *cable*. It would let you die without noticing.
- **RCD / safety switch** compares the current there and back. If 30 mA are missing, they are flowing somewhere they should not, perhaps through *you*, and it cuts off within 0.03–0.3 s.
- **Earth wire**: if a live wire touches the metal case, a large current flows to earth and trips the breaker.

::: Through the body
? Dry skin: about 100 kΩ. Wet: about 1.5 kΩ. Current at 230 V?
2.3 mA. 153 mA.
= A tingle against ventricular fibrillation. *Never touch a fallen power line*: stay at least 8 m away and call 000
:::

## Checklist of errors

- Voltmeter in **parallel**, ammeter in **series**. An ammeter in parallel is a short circuit.
- Adding 1/R and forgetting to turn it over at the end.
- "The battery supplies a constant current." It supplies a (nearly) constant *voltage*.
- kW with hours, W with seconds. Never mix.

## Investigate

Find ε and r of a potato (or lemon) battery with Zn and Cu. Measure V and I with loads of 100 Ω to 10 kΩ, plot, draw the line. How many potatoes in series would you need for a red LED (1.8 V, 2 mA)? Why does it fail even though the voltage is right?

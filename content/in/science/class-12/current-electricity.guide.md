## Slower than a snail

The electrons in the wire to your fan creep along with a tenth of a millimetre per second. In an hour not even half a metre. Yet the fan turns at once. How can that be? Because the *push* (the field) runs along the wire with almost the speed of light, and all electrons, everywhere, set off together, like the chain of a bicycle.

> I = n e A v_d, with v_d = eEτ/m

From this follows Ohm’s law with ρ = m ÷ (ne²τ). The derivation is asked often: *drift → current → compare with V = IR*.

::: Drift in the house wiring
? Copper, n = 8.5 × 10²⁸ per m³, 1.5 mm², 5 A. How fast?
8.5 × 10²⁸ × 1.6 × 10⁻¹⁹ × 1.5 × 10⁻⁶ = 20400 (all units SI)
5 ÷ 20400 is about 0.000245 m/s
= About 0.25 mm/s.
:::

## What changes R?

R = ρl/A. **If a wire is pulled to double its length**, it becomes thinner as well: R × 4. With n times the length: n².

Temperature: metal up (τ gets shorter), semiconductor down (n gets larger), alloy (manganin, constantan) hardly at all: that is why the wire of the metre bridge is made of it.

Ohm’s law is no law of nature. A diode, a filament lamp and an electrolyte do not obey it.

## A cell is never ideal

> V = E − Ir (gives current), V = E + Ir (is being charged)

!fn 0 6 0 2 1 1 1.5-0.2*x | V across the cell against I. Intercept: E = 1.5 V. Slope: −r, 0.2 Ω.

::: The tired torch cell
? Without load a cell shows 1.5 V, with a 4 Ω lamp 1.2 V. What is r?
1.2 ÷ 4 = 0.3 A
(1.5 − 1.2) ÷ 0.3 = 1
= 1 Ω. A new cell has 0.2 Ω. So a voltmeter alone does not tell if a cell is good: *load it*.
:::

Cells in series: E adds, r adds. In parallel (equal ones): E the same, r shared. The greatest *power* outside is reached at R = r.

## Kirchhoff without fear

1. Mark currents, with *any* direction.
2. Junction: in = out (charge).
3. Loop: go round, resistor in the direction of the current −IR, cell from − to + is +E (energy).
4. Solve. A minus sign means only that the arrow should be turned round.

::: Two cells help one lamp
? 6 V (1 Ω) and 4 V (1 Ω) are joined in parallel to R = 2 Ω. What current goes through R, and what through each cell?
Let V be the voltage on R: (6 − V) ÷ 1 + (4 − V) ÷ 1 = V ÷ 2
10 = 2.5V, so V = 4
= V = 4 V: R takes 2 A, the first cell gives 2 A, the second *0 A*. If the second had only 3 V, it would even be charged. Never put old and new cells together.
:::

**Wheatstone:** P/Q = R/S, then nothing flows in the galvanometer. Look for it in every “terrible” network: five resistors, and the middle one can simply be struck out.

::: Find the hidden bridge
? Between A and B: 2 Ω and 4 Ω on the upper way, 3 Ω and 6 Ω on the lower way, and 10 Ω across the middle. R_AB?
2 ÷ 4 = 3 ÷ 6, balanced: throw away the 10 Ω
6 and 9 in parallel: 6 × 9 ÷ 15 = 3.6
= 3.6 Ω.
:::

## Power

P = VI = I²R = V²/R. In *series* the same I: larger R glows brighter. In *parallel* the same V: *smaller* R glows brighter.

::: 40 W and 100 W in series
? Both for 220 V. Joined in series: which one is brighter?
R = V²/P: 1210 Ω and 484 Ω
Same current, I²R
= The 40 W lamp. The labels hold only at 220 V.
:::

Why 765 kV on the long lines from Chhattisgarh? The same power with less current: loss I²R.

## In the practical exam

- Resistance per cm of a wire from the V–I graph, and its resistivity.
- Metre bridge: S unknown, balance length l: S = R(100 − l)/l. Take the balance *between 30 and 70 cm*, and swap the two gaps to remove end errors.
- Half-deflection for the resistance of a galvanometer.

Meter bridge and potentiometer were taken out of the theory list; the meter bridge remains as an *experiment*. Our quiz has a few questions on both.

**On graph paper:** metre bridge readings with R = 10 Ω: l = 40.0, with R = 15 Ω: 50.0, with R = 20 Ω: 57.1. Calculate S each time. Then plot R against l ÷ (100 − l). What does the slope tell you, and why is a graph better than an average?

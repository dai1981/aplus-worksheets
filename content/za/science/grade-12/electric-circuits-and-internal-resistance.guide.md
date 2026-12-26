## 12,6 volts that vanish

The car does not start, only *click*. The meter says 12,6 V, battery fine? The mechanic lets somebody turn the key while he measures: 7 V. “Battery dead,” he says and is right. What he did was a Grade 12 experiment. He measured once *without* and once *with* current.

## emf and terminal voltage

**emf (ε):** *the maximum energy provided by a battery per unit charge passing through it.* It is what the voltmeter shows when *no* current flows.

As soon as current flows, part of it is lost inside, across the **internal resistance r**.

**ε = I(R + r) = V_ext + Ir**

!draw 360 170 ; r 60 24 150 56 L ; t 134 18 "battery" 13 ; - 84,40 84,66 K 5 ; - 94,32 94,74 K 3 ; r 130 42 56 20 Y ; t 158 58 "r" 15 ; t 90 96 "ε" 15 ; - 94,53 130,53 K 3 ; - 186,53 300,53 K 3 ; - 84,53 30,53 K 3 ; - 30,53 30,146 K 3 ; - 30,146 120,146 K 3 ; r 120 134 80 24 O ; t 160 151 "R" 15 ; - 200,146 300,146 K 3 ; - 300,146 300,53 K 3 ; o 300 100 15 W ; t 300 106 "A" 15 | Think of a real battery as a perfect one with a small resistor hidden inside.

::: Basic problem
? ε = 12 V, r = 0,5 Ω, connected to 5,5 Ω. Current, terminal voltage, lost volts?
12 ÷ (5,5 + 0,5) = 2 A
V_ext = 2 × 5,5 = 11 V
= 2 A; 11 V; 1 V is lost inside
:::

## The question that is always asked

*“Another resistor is connected in parallel. How does the reading of the voltmeter across the battery change? Explain.”*

1. The **total resistance decreases**.
2. The **current increases**.
3. The **lost volts (Ir) increase**.
4. ε is constant, so **V_ext decreases**.

Learn it as a chain, both ways. If a lamp *burns out* in parallel: all four arrows turn round.

## A full circuit

::: Maximum four resistors
? ε = 24 V, r = 1 Ω. In series: 3 Ω and a parallel pair of 6 Ω and 12 Ω. Find I, the current through the 12 Ω, and the power lost in the battery.
Rₚ = 6 × 12 ÷ 18 = 4 Ω; R_ext = 7 Ω; I = 24 ÷ 8 = 3 A
Vₚ = 3 × 4 = 12 V; I₁₂ = 12 ÷ 12 = 1 A
P = I²r = 9 × 1
= 3 A; 1 A; 9 W (as heat: that is why batteries get warm)
:::

::: Two switches
? ε unknown. Switch open: V = 9 V. Switch closed: V = 7,5 V and A = 1,5 A. Find ε, r, R.
Open: no current, so ε = 9 V
Lost: 1,5 V = 1,5 × r, so r = 1 Ω
7,5 ÷ 1,5
= ε = 9 V, r = 1 Ω, R = 5 Ω
:::

## Formal experiment, Term 3

**Part 1: internal resistance.** Battery, ammeter, rheostat, switch, voltmeter *across the battery*. Change R, read I and V. Open the switch between readings.

!trend 1 0.1 1.6 0:1.5 0.2:1.42 0.4:1.34 0.6:1.26 0.8:1.18 1.0:1.10 | A torch cell: current (A) along the bottom, terminal voltage (V) up the side.

- **y-intercept** = ε → 1,50 V
- **gradient** = −r → (1,10 − 1,50) ÷ (1,0 − 0) = −0,4, so r = 0,4 Ω

From V = −rI + ε. Compare with y = mx + c!

**Part 2:** equivalent resistance of a mixed circuit. Calculate, measure with V and I, percentage difference.

::: Old cell, new cell
? How does the graph of an old cell differ?
ε is nearly the same. r is larger.
= Same intercept, steeper line. That is why an old cell shows 1,5 V on the meter and still does not light the torch.
:::

## Marks and traps

Electric circuits, electrodynamics and Grade 11 electrostatics together have **55 marks**.

- “Resistance of battery negligible” → r = 0, then V = ε always.
- V across a *switch* that is open = ε; closed = 0.
- In a parallel branch without current no voltage is lost.
- Potential dividers with 470 Ω and 100 Ω in the quiz are ordinary series circuits: V₁ : V₂ = R₁ : R₂.

## At the taxi rank

Eight phones charge from one car battery with the engine off. Each takes 2 A at 5 V, so 80 W together, and roughly 7 A from 12 V. The battery holds 60 Ah. Estimate how long it lasts until half is used, and explain to the driver in two sentences why the starter then only clicks although “the radio is still playing”.

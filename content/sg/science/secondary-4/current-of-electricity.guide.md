## Three quantities, three questions

| Quantity | Question it answers | Unit |
| current I | how many coulombs pass here each second? | A = C/s |
| p.d. V | how many joules does each coulomb hand over between these two points? | V = J/C |
| resistance R | how many volts do I need for each ampere? | Ω = V/A |

If you read each unit as a sentence, the formulas I = Q ÷ t, V = W ÷ Q and R = V ÷ I need no learning by heart.

::: One phone charge
? A charger supplies 2.0 A for 90 minutes. How much charge flows? At 5.0 V, how much energy is that?
90 × 60 = 5400
2.0 × 5400 = 10 800
10 800 × 5.0 = 54 000
= 10 800 C and 54 000 J
:::

## Which way does it flow?

**Conventional current** runs from the positive terminal through the circuit to the negative. The *electrons* go the other way. The direction was fixed before electrons were discovered, and it works well, so it was kept. In a circuit diagram always use conventional current, and mention electrons only if the question does.

Nothing is used up. The current *after* a lamp equals the current before it. What the charge loses on the way is energy.

## E.m.f. or p.d.?

Both are in volts, and both are work done for each unit of charge. The difference is who gives and who takes.

- **E.m.f.** belongs to a source: the work it does in driving one coulomb round the *whole* circuit.
- **P.d.** belongs to a component: the work done in driving one coulomb *through it*.

In a trolley picture, the e.m.f. fills each trolley with energy at the battery, and the p.d. is what it unloads at one shop. Cells in series add up: two of 1.5 V give 3.0 V. Two *equal* cells side by side still give 1.5 V but last longer.

An ammeter goes **in** the circuit, in series, and has almost no resistance. A voltmeter goes **across** a component, in parallel, and has a very high one.

## Long, thin, hot: more resistance

For a wire of one material:

- resistance is proportional to the **length**;
- resistance is proportional to 1 ÷ **cross-sectional area**;
- for a metal, it rises with **temperature**, as the ions vibrate more and electrons collide more often.

!draw 400 150 ; r 20 40 90 16 O ; t 65 80 "R" 18 ; r 150 40 180 16 O ; t 240 80 "2R" 18 ; r 20 104 90 32 O ; t 142 120 "½R" 18 | Twice as long: twice R. Twice the area: half R.

::: Twice as thick is not twice the area
? A wire has a resistance of 12 Ω. Another of the same metal and length has double the **diameter**. Find R.
Area grows with the square of the diameter: 2 × 2 = 4.
12 ÷ 4 = 3
= 3 Ω
:::

You can solve every such question with ratios. The formula with the resistivity ρ, which appears further up on this page, is a neat summary and an extra.

## Three curves to know

Draw I upwards and V to the right.

!fn 0 6 0 3 1 1 0.5*x 1.02*sqrt(x) 0@0:0.6 4*(x-0.6)@0.6:1.35 | Straight: ohmic conductor. Bending over: filament lamp. Flat, then steep: diode.

**Ohmic conductor.** A metal at *constant temperature*: a straight line through the origin, so R does not change.

**Filament lamp.** The current heats the thin wire, and its resistance goes up. Each further volt brings less extra current. The curve gets flatter.

**Semiconductor diode.** Hardly any current until a small voltage is reached, then it shoots up. In the other direction almost nothing flows. It is a one-way street, and chargers use it to turn a.c. into d.c.

A common slip: the resistance at a point of a curve is **V ÷ I read at that point**, not the gradient of the curve there.

## The experiment

Circuit in words: battery, switch, ammeter, variable resistor and the test component in series, voltmeter across the component. Change the variable resistor to get at least six pairs of readings. Open the switch between readings, so that the wire stays cool. Then plot the graph.

## Check yourself

1. 30 C pass a point in 1 minute. Find the current.
2. A lamp has 0.20 A at 2.0 V and 0.30 A at 6.0 V. Compare the resistances.
3. Why does a kettle have a thick flex?

*Answers: 1. 0.50 A. 2. 10 Ω and 20 Ω; it is hotter at 6.0 V. 3. Low resistance, so the large current does not heat it much.*

## The ferry that makes no noise

*Ika Rere* crosses Wellington Harbour without a rumble and without diesel fumes. She was the first electric high-speed ferry in the southern hemisphere. At the wharf she is plugged in for some minutes while people get on and off, and chemistry is wound up like a clock spring. On the way it unwinds.

*Winding up* = electrolysis. *Unwinding* = a galvanic cell. Two halves of one topic (**AS 91393**).

## The trick: keep them apart

Put zinc into copper sulfate: the solution gets warm, copper falls out, and that is that. The electrons jump straight across, and their energy becomes heat.

Now *separate* the two and make the electrons take the long way through a wire. On that way they can turn a motor.

!draw 460 250 ; r 60 110 110 110 W+K 6 ; r 290 110 110 110 W+K 6 ; r 63 140 104 77 L- ; r 293 140 104 77 C- ; r 96 76 20 120 S+K ; r 344 76 20 120 O+K ; - 106,76 106,34 K 3 ; - 106,34 206,34 K 3 ; o 230 34 22 W+K ; t 230 39 "V" 16 ; - 254,34 354,34 K 3 ; - 354,34 354,76 K 3 ; > 130,20 186,20 R "" ; t 158 12 "electrons" 13 R ; p Y 146,170 146,92 314,92 314,170 294,170 294,112 166,112 166,170 ; t 230 107 "salt bridge" 13 ; t 82 236 "Zn, −" 15 ; t 376 236 "Cu, +" 15 ; t 34 100 "anode" 14 ; t 428 100 "cathode" 14 | Zinc dissolves, copper grows.

| | Anode | Cathode |
| happens | **ox**idation | **red**uction |
| here | Zn → Zn²⁺ + 2e⁻ | Cu²⁺ + 2e⁻ → Cu |
| sign (galvanic) | − | + |
| mass | falls | rises |
| memory | *an ox* | *red cat* |

**Salt bridge**: ions, *not electrons*. Anions go to the anode, where Zn²⁺ is piling up; cations to the cathode. Without it charge would build up and within an instant nothing would move.

**Cell diagram:** Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s). Oxidation left, || is the bridge. If no metal takes part, for instance with Fe³⁺/Fe²⁺, an inert **platinum** or graphite electrode helps out: … || Fe³⁺, Fe²⁺ | Pt.

## E°: a league table

| Half-reaction (reduction) | E° (V) |
| Li⁺ + e⁻ → Li | −3.04 |
| Zn²⁺ + 2e⁻ → Zn | −0.76 |
| Fe²⁺ + 2e⁻ → Fe | −0.44 |
| 2H⁺ + 2e⁻ → H₂ | 0.00 (agreed) |
| Cu²⁺ + 2e⁻ → Cu | +0.34 |
| Ag⁺ + e⁻ → Ag | +0.80 |
| MnO₄⁻ … → Mn²⁺ | +1.51 |

- Further *down* (more positive): *stronger oxidant*, wants electrons more.
- Upper right: *stronger reductant*, gives them more easily.

> E°cell = E°(cathode) − E°(anode)

Take both values as they stand in the table. Do *not* change signs, do *not* multiply by the number of electrons.

::: Spontaneous?
? Can Ag⁺ oxidise iron to Fe²⁺? Ag⁺ would be reduced, Fe oxidised.
0.80 − (−0.44) = 1.24
= +1.24 V, positive: yes
:::

::: And this?
? Does copper react with H⁺ (dilute acid)?
0.00 − 0.34 = −0.34
= Negative: no. Copper pots survive vinegar (for a while)
:::

*"Spontaneous" does not mean fast.* E° tells you whether, never how quickly.

## Electrolysis: pushing uphill

Now a power source forces the electrons backwards.

| | Galvanic | Electrolytic |
| energy | chemical → electrical | electrical → chemical |
| E°cell | positive | negative |
| anode is | **−** | **+** |
| anode does | oxidation | oxidation |

*The sign swaps, the job does not.*

> Q = It, n(e⁻) = Q ÷ 96 500

::: Silver plate
? A cup is silvered at 2.0 A for 30 minutes. How much silver (M = 107.9, Ag⁺ + e⁻ → Ag)?
Q = 2.0 × 1800 = 3600 C
n(e⁻) = 3600 ÷ 96 500, about 0.0373 mol
0.0373 × 107.9
= About 4.0 g
:::

With Cu²⁺ divide by 2 first: two electrons for each atom.

## Batteries you know

| | Anode (discharging) | Voltage | |
| alkaline | Zn | 1.5 | cannot be charged |
| lead–acid (car) | Pb | 2.0 × 6 = 12 | heavy; gives a lot of current |
| lithium-ion | Li in graphite | 3.7 | light; can burn |
| **fuel cell** | H₂ → 2H⁺ + 2e⁻ | about 1 | runs as long as fuel comes; gives only water |

Why lithium? Top of the table *and* the lightest metal. The most volts per gram.

**A Li-ion battery never goes in the rubbish or the recycling bin.** Crushed in a truck, it burns. Again and again this sets rubbish trucks on fire. Shops and transfer stations take them.

"Green" hydrogen is only as green as the current that makes it. And of 100 units of electricity put into electrolysis, compression and a fuel cell, about 30–35 arrive at the wheels; with a battery, about 75. So: battery for cars, perhaps hydrogen for things that are too heavy.

## In the exam

1. Both half-equations from the table.
2. Which is more positive? → cathode.
3. Turn the other one round. Balance the electrons. Add.
4. E°cell. Sign. Sentence.
5. **What do you see?** Colour fades, metal grows, bubbles.

## Blunders

- "Electrons swim through the solution."
- E° doubled because the equation was doubled
- "Anode = plus"

## For families

Lemon, galvanised nail, copper coin or wire: about 0.9 V. Three in a row light a small red LED, faintly. *Where does the energy come from?* Not from the lemon. From the zinc.

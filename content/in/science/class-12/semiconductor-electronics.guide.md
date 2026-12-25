## Sand that thinks

In your phone there are more than a thousand crore switches, made from purified sand. At Sanand and Dholera in Gujarat and in Assam India is now building its own chip factories. Whoever understands this chapter understands the first page of that industry. And it is friendly: hardly any sums, clear diagrams, 7 marks.

## Bands

| Kind | Gap | Behaves |
| metal | none, overlap | conducts always |
| semiconductor | below 3 eV | conducts if warm, lit or doped |
| insulator | above 3 eV | hardly ever |

Si 1.1 eV, Ge 0.7 eV, diamond 5.4 eV. (Bands: *qualitative*.) At 0 K a semiconductor is an insulator.

::: Which light does it see?
? A photodiode has a gap of 2.8 eV. Does it notice light of 600 nm? What is the longest λ for Si?
1240 ÷ 600 is about 2.07 eV
1240 ÷ 1.1 is about 1127
= No, 2.07 < 2.8. Si: up to 1,127 nm, so also infrared. That is why a phone camera sees the light of a remote control and you do not.
:::

## Doping: one in a crore

- With P, As, Sb (5 electrons): one left over → **n-type**.
- With B, Al, In (3 electrons): one is missing, a *hole* → **p-type**.

Both are *electrically neutral*. (The most frequent wrong answer of the chapter.)

> n_e × n_h = nᵢ²

::: Count the carriers
? Si, nᵢ = 1.5 × 10¹⁶ per m³, doped with 10²² arsenic atoms per m³. How many holes?
(1.5 × 10¹⁶)² = 2.25 × 10³²
2.25 × 10³² ÷ 10²² = 2.25 × 10¹⁰
= 2.25 × 10¹⁰. More electrons, *fewer* holes. The crystal has 5 × 10²⁸ atoms: one foreign atom in 50 lakh changes everything.
:::

## The junction

!draw 340 160 ; r 40 40 100 70 H 0 ; r 200 40 100 70 L 0 ; r 140 40 60 70 W 0 ; t 90 80 "p" 24 K ; t 250 80 "n" 24 K ; t 156 62 "−" 16 B ; t 156 82 "−" 16 B ; t 156 102 "−" 16 B ; t 184 62 "+" 16 R ; t 184 82 "+" 16 R ; t 184 102 "+" 16 R ; > 190,26 150,26 R "" ; t 236 30 "barrier field" 12 R ; t 170 132 "depletion region: no free carriers" 12 K | Fixed ions remain behind and hold back all others

1. *Diffusion:* holes to the right, electrons to the left.
2. They leave ions behind.
3. The ions build up a field, which drives *drift* the other way.
4. Both equal: balance, about 0.7 V in Si.

These four sentences are the answer to “Explain the formation of the depletion layer and the barrier potential”.

| Bias | Layer | Current |
| forward, p to + | narrow | large above 0.7 V |
| reverse, p to − | wide | µA, up to breakdown |

::: Is it on?
? The p side is at −2 V, the n side at −5 V. And: p at +3 V, n at +8 V?
p must be *higher* than n.
−2 > −5: forward. 3 < 8: reverse.
= On; off. Only the difference counts, not the sign.
:::

## The V–I curve (an experiment!)

Forward: milli-ammeter; reverse: *micro*-ammeter; two different scales on one graph. 

::: Dynamic resistance
? On the curve the current rises from 10 to 20 mA when V goes from 0.70 to 0.72 V. r_d? What would R = V/I be at 10 mA?
0.02 ÷ 0.01 = 2
0.70 ÷ 0.01 = 70
= 2 Ω and 70 Ω. A diode has no single “resistance”: Ohm’s law does not hold.
:::

## Rectifier

| Half-wave | Full-wave |
| one diode | two diodes and centre tap (or four) |
| one half thrown away | both used |
| output 50 Hz | output **100 Hz** |

A capacitor across the load fills the valleys. Draw input *and* output below each other, on the same time axis: this is where the marks are.

::: The charger
? A transformer gives 9 V rms. Peak? After two diodes of 0.7 V each in the bridge?
9 × 1.414 is about 12.7
12.7 − 1.4 = 11.3
= 11.3 V at most.
:::

## Not in the paper any more

Zener diode, LED, photodiode, solar cell, transistor and logic gates were dropped from the board theory. JEE has some. In one line each: Zener holds the voltage in *reverse*; LED glows in *forward* (gap ≥ 1.8 eV); photodiode works in reverse; solar cell without any battery. Our quiz touches a few.

**On graph paper:** plot the readings: V = 0, 0.4, 0.6, 0.65, 0.70, 0.75 V; I = 0, 0, 0.5, 2, 10, 30 mA. Reverse: −2, −5, −10 V; 1, 1, 1 µA. Choose scales so that both are to be seen. Where is the knee? Is it silicon or germanium? How would the curve move if the diode were warmed by 50 °C?

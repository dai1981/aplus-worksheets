## First look, then calculate

Most mistakes happen before any calculating: the circuit was misread. Trace it with a finger from + to −.

- Did the path never split? **Series.**
- Does it split and join again? Whatever is on the separate branches is **parallel**.
- Close a voltmeter in your mind: it is only looking, so ignore it when you trace.

| | Series | Parallel |
| current | same in every part | shares out; branches add to the total |
| p.d. | shares out; parts add to the supply | same across every branch |
| total R | R₁ + R₂, larger than the largest | smaller than the smallest |
| one lamp fails | all go out | the others stay on |

At home everything is in parallel. Each lamp gets the full 230 V and has its own switch.

## Why parallel resistance goes *down*

A second branch is a second lane on the expressway. More charge can pass each second at the same p.d., so the total resistance must be lower. You can prove the formula in two lines. The total current is I = I₁ + I₂, which is V/R = V/R₁ + V/R₂. Divide by V: **1/R = 1/R₁ + 1/R₂**.

For two resistors there is a quick form: product ÷ sum. For 6 Ω and 3 Ω: 18 ÷ 9 = 2 Ω. For n equal ones, divide by n.

## A mixed circuit, in steps

!draw 400 200 ; - 40,170 40,40 K 3 ; - 40,40 110,40 K 3 ; r 110 28 60 24 Y ; t 140 45 "4 Ω" 14 ; - 170,40 220,40 K 3 ; - 220,40 220,10 K 3 ; - 220,40 220,75 K 3 ; r 245 0 60 22 Y ; t 275 16 "6 Ω" 14 ; r 245 64 60 22 Y ; t 275 80 "12 Ω" 14 ; - 220,11 245,11 K 3 ; - 220,75 245,75 K 3 ; - 305,11 330,11 K 3 ; - 305,75 330,75 K 3 ; - 330,11 330,75 K 3 ; - 330,42 365,42 K 3 ; - 365,42 365,170 K 3 ; - 365,170 215,170 K 3 ; - 40,170 185,170 K 3 ; - 185,155 185,185 K 3 ; - 215,162 215,178 K 6 ; t 200 140 "16 V" 15 | 4 Ω in series with a pair of 6 Ω and 12 Ω in parallel

::: Find every current
? 16 V supply, resistors as drawn
Pair: 6 × 12 ÷ (6 + 12) = 72 ÷ 18 = 4
Total: 4 + 4 = 8
Current from the supply: 16 ÷ 8 = 2
P.d. across the 4 Ω: 2 × 4 = 8, so 16 − 8 = 8 V is left for the pair
8 ÷ 6 ≈ 1.33 and 8 ÷ 12 ≈ 0.67
= 2.0 A in all, about 1.33 A and 0.67 A in the branches
:::

Two checks: the branches add up to 2.0 A, and the *smaller* resistor has the *larger* current.

## The potential divider

Two resistors in series share the supply in the ratio of their sizes. With 9.0 V across 2 kΩ and 1 kΩ, the shares are 6.0 V and 3.0 V. The larger resistor always takes the larger share.

Now make one of them change by itself:

| Component | Its resistance | falls when |
| NTC thermistor | high when cold | it gets **hot** |
| light-dependent resistor (LDR) | high in the dark | it gets **bright** |

::: A lamp for the void deck
? An LDR is in series with a 10 kΩ resistor across 6.0 V. In the dark the LDR has 50 kΩ, in light 2.0 kΩ. Find the p.d. across the LDR each time.
dark: 50 ÷ 60 × 6.0 = 5.0
light: 2.0 ÷ 12 × 6.0 = 1.0
= 5.0 V in the dark and 1.0 V in light
:::

A circuit that switches a lamp on above 3 V will light at dusk if it is connected *across the LDR*.

Explain such things in a chain and you will not get lost: *it gets darker → R of the LDR rises → its share of the p.d. rises → the lamp is switched on.*

For a fire alarm put the output across the **fixed** resistor beside a thermistor. When it is hot, the thermistor’s share falls and the fixed resistor’s share grows.

## Check yourself

1. Three 12 Ω resistors: what is the total in series, and in parallel?
2. In a series circuit one ammeter reads 0.4 A. What does an ammeter at another place read?
3. A lamp is short-circuited by a thick wire. What happens to it?

*Answers: 1. 36 Ω and 4 Ω. 2. 0.4 A. 3. It goes out: nearly all the current takes the wire.*

## Load-shedding and the little blue box

When the lights went out, half the street bought a small inverter with a battery. On the box: *12 V, 100 A·h*. What does that promise? If you understand four quantities, you can read any such label and will not be cheated.

## Four quantities

| Quantity | Definition | Formula |
| **potential difference V** | work done per unit positive charge | V = W ÷ Q |
| **emf** | work done per unit charge by the source when **no** current flows | read with open switch |
| **current I** | rate of flow of charge | I = Q ÷ Δt |
| **resistance R** | ratio of voltage to current | R = V ÷ I |

Units: volt = J·C⁻¹, ampere = C·s⁻¹, ohm = V·A⁻¹.

A voltmeter over the battery shows the *emf* when the switch is open, and a bit less, the *terminal potential difference*, when current flows. Why the difference? “Lost volts” in the battery itself. You calculate them in Grade 12.

::: The box from above
? 100 A·h: 100 A for one hour. How much charge is that, and how long can the battery feed a router of 1 A and lamps of 4 A?
Q = 100 × 3 600 = 360 000 C
100 ÷ (1 + 4) = 20 h
= 360 000 C; 20 hours on paper. In practice you should use only about half.
:::

## Direction of the current

**Conventional current** goes from + to − in the outer circuit. The electrons in fact go the other way. Always draw the conventional direction.

## Series and parallel

!draw 360 150 ; - 20,20 160,20 K 3 ; - 160,20 160,110 K 3 ; - 20,110 160,110 K 3 ; - 20,20 20,110 K 3 ; r 40 10 36 20 L ; r 104 10 36 20 L ; t 58 25 "2 Ω" 13 ; t 122 25 "4 Ω" 13 ; r 70 100 40 20 Y ; t 90 115 "12 V" 13 ; t 90 142 "series" 14 ; - 200,20 340,20 K 3 ; - 200,60 340,60 K 3 ; - 200,20 200,110 K 3 ; - 340,20 340,110 K 3 ; - 200,110 340,110 K 3 ; r 252 10 36 20 L ; r 252 50 36 20 L ; t 270 25 "6 Ω" 13 ; t 270 65 "3 Ω" 13 ; r 250 100 40 20 Y ; t 270 115 "12 V" 13 ; t 270 142 "parallel" 14 | Work out both before you read on.

| | Series | Parallel |
| R | R₁ + R₂ | {1//R} = {1//R₁} + {1//R₂} |
| V | is divided | is the same |
| I | is the same | is divided |

::: Both circuits
? Find the total resistance, the current from the battery and the voltage over each resistor.
**Series:** R = 6 Ω, I = 12 ÷ 6 = 2 A, V = 4 V and 8 V.
**Parallel:** 1/R = 1/6 + 1/3 = 1/2, so R = 2 Ω, I = 12 ÷ 2 = 6 A, V = 12 V each.
= 2 A and 6 A. Same battery, three times the current.
:::

**Don’t forget the last step.** 1/R = 1/2 is not the answer. Turn it over: R = 2 Ω. The markers’ reports mention this mistake every year.

**Quick check:** the total of a parallel group is always *smaller than the smallest* resistor.

## Mixed circuits, up to four resistors

::: Step by step
? 4 Ω in series with a parallel pair of 6 Ω and 12 Ω. V = 24 V. What current flows through the 12 Ω resistor?
Pair: 6 × 12 ÷ 18 = 4 Ω. Total: 4 + 4 = 8 Ω. I = 24 ÷ 8 = 3 A.
Voltage over the pair: 3 × 4 = 12 V.
I₁₂ = 12 ÷ 12 = 1 A
= 1 A. (And 2 A through the 6 Ω. Together 3 A, correct!)
:::

## Ammeter and voltmeter

**Ammeter** in *series*: very low resistance, so it does not hold up the current. **Voltmeter** in *parallel*: very high resistance, so hardly any current goes through it. If you put an ammeter in parallel, you make a short circuit and buy a new ammeter.

## Formal experiment of Term 2

Part 1: three identical resistors in series. Measure the voltage over each and over all, and the current in two places. Part 2: the same three in parallel. Record in tables that you drew *beforehand*.

| | V₁ | V₂ | V₃ | V total |
| series | 1,9 | 2,0 | 1,9 | 5,8 |
| parallel | 5,7 | 5,7 | 5,7 | 5,7 |

Conclusion in two sentences: *Resistors in series are potential dividers. Resistors in parallel are current dividers.*

## At home

Which appliances in your kitchen would stop if they were wired in series and somebody switched off the kettle? What would the voltage over each be? Explain it to somebody at supper. If he understands it, so do you.

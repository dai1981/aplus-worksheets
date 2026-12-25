## What the bill calls a unit

Somewhere at home hangs a meter. It counts **kilowatt hours**, and at the end of the month they turn into rupees. By the end of this page you will be able to check the bill. On the way we need only four quantities.

| Quantity | Water picture | Unit |
| current I | litres per second | ampere (C/s) |
| potential difference V | height of the tank | volt (J/C) |
| resistance R | thin pipe | ohm (V/A) |
| power P | how hard the wheel turns | watt (V × A) |

::: How many electrons?
? A phone charger delivers 2 A. What charge flows in one second, and how many electrons are they? (e = 1.6 × 10⁻¹⁹ C)
2 × 1 = 2 C
2 ÷ 1.6 = 1.25
= 2 C, that is 1.25 × 10¹⁹ electrons a second. By the way they run from − to +, while the arrow for the *current* points from + to −. History got there first.
:::

## Ohm’s law

V = IR, as long as the temperature stays the same. In a V–I graph (V upwards) it is a straight line through zero, and its *slope* is R.

What makes a wire resist? R = ρ × length ÷ area.

::: The pulled wire
? A wire of 6 Ω is drawn out to twice its length. What is its resistance now?
Length × 2. The volume remains, so the area ÷ 2.
6 × 2 × 2 = 24
= 24 Ω, four times. Most people say 12, because they forget that it gets *thinner*.
:::

ρ (resistivity) belongs to the *material*. Copper: tiny, for cables. Nichrome: about sixty times as much, for heaters. If you cut a wire in half, R changes and ρ does not.

## In a row or side by side?

| In series | In parallel |
| same current | same voltage |
| R adds: R₁ + R₂ | 1/R adds |
| total larger than the largest | total *smaller than the smallest* |
| one fails, all go out | each for itself |

At home everything is in parallel: 220 V for each, and the fridge does not go off with the light.

::: Together
? 6 Ω and 3 Ω are in parallel, and 4 Ω in series with this pair. The battery gives 12 V. What current does the battery deliver, and what current flows through the 3 Ω?
Pair: 1/6 + 1/3 = 1/2, so 2 Ω
2 + 4 = 6 Ω
12 ÷ 6 = 2 A
Across the pair: 2 × 2 = 4 V
4 ÷ 3 is about 1.33
= 2 A, and about 1.33 A through the 3 Ω. Always go *from the inside to the outside*, then back again.
:::

A quick check: is the parallel result smaller than the smallest resistor? If not, you have forgotten to turn 1/R over.

## Heat: wanted and unwanted

> H = I²Rt (Joule’s law)

Twice the current: *four times* the heat. That is why overloaded extension boards burn. **Fuse:** a wire that melts first, always in the live wire. **Bulb:** tungsten, melts only at 3,380 °C, and nitrogen or argon in the glass so that it does not burn.

Why does the heating coil glow and the cord not? The same current, but the coil has a high R. H grows with R.

::: Two bulbs, a trap
? A 100 W and a 40 W bulb (both for 220 V) are connected *in series* to the mains. Which shines more brightly?
R = V²/P: the 40 W bulb has the *larger* resistance.
In series the current is the same, P = I²R.
= The 40 W bulb! In parallel, as at home, it is the 100 W bulb.
:::

Which formula for power? *Series:* I²R (I is the same). *Parallel:* V²/R (V is the same).

## Now the bill

::: April at the Sharmas’
? Fridge 150 W for 8 h of running time, 4 LED lamps of 9 W for 5 h, 2 fans of 75 W for 12 h, an iron of 1,000 W for 0.5 h. All each day, 30 days, ₹6 a unit.
0.15 × 8 = 1.2
4 × 0.009 × 5 = 0.18
2 × 0.075 × 12 = 1.8
1 × 0.5 = 0.5
1.2 + 0.18 + 1.8 + 0.5 = 3.68 units a day
3.68 × 30 × 6 = 662.4
= 110.4 units, about ₹662. The fans are the greatest eaters: a BLDC fan with 28 W would save more than all lamps together use.
:::

## Checklist

1. Minutes into seconds for joules, into hours for kWh.
2. mA into A (÷ 1000), cm² into m² (÷ 10,000).
3. Ammeter in *series*, voltmeter in *parallel*.
4. Draw the symbols with a ruler, close the circuit.

**Practical file:** V–I graph for a resistor, and the resistance of two resistors in series and in parallel. Press the key only while you read: a warm wire has another R. Plot at least five points, and draw the *best line*, not a zigzag from point to point. Unit IV brings 13 marks, and electricity most of them.

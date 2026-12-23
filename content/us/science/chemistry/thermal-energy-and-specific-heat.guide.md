## The hot pizza and the crust

You bite into a pizza. The crust is fine, but the tomato sauce burns your tongue. Both came out of the same oven and have about the same temperature! The sauce contains much water, and water stores a lot of energy in every gram. When it cools down on your tongue, it gives you all of it. The number that describes this is the **specific heat**.

## Temperature is not heat

| Temperature | Thermal energy | Heat |
| *average* motion energy of the particles | *total* of all particles | energy that is *on the way* from hot to cold |
| °C, K | J | J |
| a match flame: 1,400 °C | small | |
| a bathtub: 38 °C | very large | |

## q = mcΔT

- **q**: heat in J
- **m**: mass in g
- **c**: how many J are needed to warm 1 g by 1 °C
- **ΔT**: *change* of temperature

| Substance | c in J/(g·°C) |
| water | 4.18 |
| ethanol | 2.44 |
| aluminum | 0.90 |
| glass | 0.84 |
| iron | 0.45 |
| copper | 0.39 |
| lead | 0.13 |

::: Straight in
? How much heat does it take to warm 250 g of water (a cup of tea) from 20 °C to 95 °C?
ΔT = 75. 250 × 4.18 × 75 = 78,375
= About 78,000 J, or 78 kJ
:::

::: Same heat, different warming
? 1,000 J go into 100 g of water, and 1,000 J into 100 g of copper. How much does each warm up?
Water: 1,000 ÷ (100 × 4.18) ≈ 2.4. Copper: 1,000 ÷ (100 × 0.39) ≈ 25.6
= 2.4 °C and 25.6 °C
:::

A **high** c means: slow to warm, slow to cool. That is why the sea makes the climate at the coast mild.

## Mixing: always a compromise

In a closed system the heat that the hot part loses is the heat that the cold part gains.

!draw 360 200 ; r 20 40 90 90 #f3b9b4+R 8 ; t 65 80 "hot" 16 ; t 65 102 "80 °C" 15 ; r 250 40 90 90 #cfe6f6+B 8 ; t 295 80 "cold" 16 ; t 295 102 "20 °C" 15 ; > 118,84 242,84 O "" 8 ; t 180 66 "heat" 16 O ; t 180 116 "until both" 13 ; t 180 132 "are equal" 13 ; t 180 166 "lost by the hot part = gained by the cold part" 13 ; t 180 188 "never the other way around by itself" 13 | Energy spreads out.

::: Different masses
? 100 g of water at 80 °C and 300 g at 20 °C. What is the final temperature?
100 × (80 − T) = 300 × (T − 20) (c is the same on both sides and cancels)
8,000 − 100T = 300T − 6,000. 14,000 = 400T
= 35 °C. The simple average, 50 °C, would be wrong, because there is more cold water.
:::

Shortcut for equal substances: weighted average. (100 × 80 + 300 × 20) ÷ 400 = 35.

::: Metal into water
? 200 g of iron at 100 °C are dropped into 200 g of water at 20 °C. Where does it end?
200 × 0.45 × (100 − T) = 200 × 4.18 × (T − 20)
45 − 0.45T = 4.18T − 83.6. 128.6 = 4.63T
= About 27.8 °C. Equal masses, but the water hardly notices.
:::

::: Identify a metal
? 50 g of a metal at 99 °C warm 100 g of water from 21.0 to 24.4 °C. What is c?
Water gains: 100 × 4.18 × 3.4 ≈ 1,421 J. The metal cooled by 99 − 24.4 = 74.6
1,421 ÷ (50 × 74.6) ≈ 0.38
= About 0.38, so probably copper
:::

Note: the metal and the water have the **same** final temperature, but quite different ΔT.

## Why only in one direction?

Energy would also be conserved if your coffee got hotter and the room colder. But it never happens. The **second law of thermodynamics** says: in a closed system energy spreads out until it is distributed as evenly as possible.

The reason is chance. In every collision a fast particle usually gives something to a slow one. That billions of collisions by accident push all energy to one side is as unlikely as shuffling a deck of cards back into perfect order.

::: A tiny model
? 3 units of energy are distributed among 2 "hot" and 2 "cold" particles. In how many ways are all 3 in the hot half, and how many ways are there in total?
3 units on 2 particles: 4 ways (3-0, 2-1, 1-2, 0-3). 3 units on 4 particles: 20 ways.
= 4 of 20. Already with 4 particles spreading is more likely. With 10²³ it is certain.
:::

## Plan and conduct the investigation

**Question:** Do two parts of different temperature end at one common temperature, and is the heat lost equal to the heat gained?

**Setup:** two nested foam cups with a lid and a thermometer (a *calorimeter*).

1. Weigh 100 g of cold water in the cup. Read the temperature every 30 s for 2 min.
2. Weigh 100 g of hot water in a beaker, and read its temperature just before pouring.
3. Pour, close, swirl. Read every 15 s for 5 min.

| Trial | Cold | Hot | Expected | Measured |
| 1 | 18.0 | 62.0 | 40.0 | 38.6 |
| 2 | 18.2 | 61.4 | 39.8 | 38.5 |
| 3 | 18.1 | 61.8 | 40.0 | 38.5 |

::: Evaluate
? All three are about 1.4 °C too low. Is this a random error? Where did the energy go?
Random errors would be sometimes too high, sometimes too low.
= A systematic error: heat went into the cup, the thermometer, and the air. The system is not perfectly closed.
:::

::: How much is missing?
? Compare lost and gained heat for trial 1.
Hot: 100 × 4.18 × (62.0 − 38.6) ≈ 9,781. Cold: 100 × 4.18 × (38.6 − 18.0) ≈ 8,611
= 1,170 J, about 12%, went to the surroundings
:::

**Improve it:** thicker insulation, warm the cup up beforehand, or measure how much the cup itself takes up and add it. Then repeat with 50 g hot and 150 g cold: does the *weighted* average fit?

**Limits:** Hot water not above 60 °C, wear goggles. Plan before you start: Which data do I need? How many trials? How precise must the thermometer be? With one that shows only whole degrees you could not see a difference of 1.4 °C reliably.

## In one line each

- Cold does not flow. Only energy moves, from hot to cold.
- ΔT is a difference, so it is the same in °C and in K.
- Sharing equally means equal **temperature**, not equal energy.

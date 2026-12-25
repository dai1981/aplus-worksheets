## Measure first, formula second

A class puts different voltages on one resistor and reads the current.

!graph 100 400 1.5_V:100 3_V:200 4.5_V:300 6_V:400 | Current in milliamperes (1000 mA is 1 A).

Double the voltage, double the current. And voltage ÷ current is always the same: 1.5 V ÷ 0.1 A = 15. This number is the **resistance**.

**V = I × R**, so also I = {V/R} and R = {V/I}

::: Three quick ones
? 1) 12 V on 4 Ω. 2) 0.5 A through 24 Ω. 3) 120 V gives 8 A.
I: 12 ÷ 4
V: 0.5 × 24
R: 120 ÷ 8
= 3 A; 12 V; 15 Ω
:::

A lamp is a bit different. When it gets hot, its resistance goes up, and its graph bends. Things that keep V ÷ I the same are called **ohmic**.

## Series: one road

- **I** is the same everywhere.
- **V** is shared: V₁ + V₂ = V of the source.
- **R** adds up.

::: Two resistors in a row
? 12 V, with 4 Ω and 2 Ω in series. Find the current and both voltages.
R: 4 + 2 = 6 Ω
I: 12 ÷ 6 = 2 A
V₁: 2 × 4 = 8 V
V₂: 2 × 2 = 4 V
= 2 A; 8 V and 4 V. Check: 8 + 4 = 12 ✓. The larger resistance gets the larger share.
:::

## Parallel: more roads

- **V** is the same on every branch.
- **I** adds up.
- **R** gets **smaller** with each branch!

That last one feels wrong. Think of the checkout in a store. Open a second till, even a slow one, and the line moves faster.

::: The same two, side by side
? 12 V, with 4 Ω and 2 Ω in parallel. Find each current, the total current and the total resistance.
I₁: 12 ÷ 4 = 3 A
I₂: 12 ÷ 2 = 6 A
total: 3 + 6 = 9 A
R: 12 ÷ 9 is about 1.33 Ω
= 3 A, 6 A, 9 A, 1.33 Ω. That’s less than the smaller of the two.
:::

!graph 2 10 series:2 parallel:9 | Current from the same battery with the same two resistors, in A.

| Unsure? Ask | Series | Parallel |
| one bulb dies | all off | the others stay |
| what’s equal? | current | voltage |
| add a part | total current falls | total current rises |

## Why breakers trip

::: Kitchen overload
? An Ontario kitchen circuit has 120 V and a 15 A breaker. A kettle takes 12.5 A, a toaster 7.5 A. What happens when both run?
They’re in parallel, so the currents add up.
12.5 + 7.5 = 20 A
20 > 15
= The breaker opens. It protects the *wires in the wall*, which would get too hot. Never swap it for a bigger one.
:::

A person isn’t protected by a 15 A breaker: 0.05 A through the heart can kill. That’s what a **GFCI** is for, the outlet with *test* and *reset* buttons in bathrooms. It compares the current going out with the current coming back, and cuts off within {1/40} s if 0.005 A is missing.

## Power, energy, money

- power P = V × I, in watts
- energy E = P × t, in kWh if you use kW and h

::: A kettle and a phone
? The kettle (120 V, 12.5 A) runs for 4 minutes. A phone charger (10 W) runs for 2 hours. Which one uses more?
kettle: 120 × 12.5 = 1500 W = 1.5 kW; 1.5 × 4 ÷ 60 = 0.1 kWh
phone: 0.01 × 2 = 0.02 kWh
= The kettle, five times as much. Things that **heat** are the big eaters.
:::

## Efficiency

**efficiency = useful energy ÷ total energy × 100%**

::: Two lamps, equally bright
? An old bulb takes 60 W, an LED 8 W. Both make about the same light. They burn 1000 hours a year at 14¢ per kWh. What does the change save?
60 − 8 = 52 W = 0.052 kW
0.052 × 1000 = 52 kWh
52 × 0.14
= $7.28 a year for each lamp
:::

In winter, the “wasted” heat of the old bulb does warm your room a little. But a heat pump would make that heat with a third of the electricity.

## Ontario’s mix, weighed

| Source | CO₂ | Always there? | Other issues |
| **nuclear** (about half) | very low | yes, but slow to change | used fuel has to be stored safely for thousands of years |
| **hydro** (about a quarter) | low | mostly | dams change rivers and flood land |
| **gas** | high | on demand | price, leaks |
| **wind** | low | no | birds, bats, neighbours |
| **solar** | low | no | mining, space |

In 2024, Ignace and **Wabigoon Lake Ojibway Nation** agreed to be the place for Canada’s deep storage of used nuclear fuel, after years of talks. Others in the region are against it. What information would *you* want before you vote?

::: Storage for the night
? A solar farm makes 40 MW for 5 hours. The town needs 10 MW for 24 hours. Is it enough, and how large must the battery be?
made: 40 × 5 = 200 MWh
needed: 10 × 24 = 240 MWh
= Not enough: 40 MWh are missing even with a perfect battery. During the 5 sunny hours, 30 × 5 = 150 MWh would have to be stored.
:::

## For the course

The best method for any circuit problem is a **V–I–R table**: a row for each resistor and one for the total. Fill in what’s given, then use V = IR *along* a row, and the series or parallel rule *down* a column. Never mix numbers from two rows. Then do a check at the end, as in the examples.

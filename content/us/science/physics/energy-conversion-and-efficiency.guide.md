## A light bulb that is really a heater

An old light bulb took 60 joules per second from the socket. Only about 3 of them became light. The other 57 heated the lamp. As a heater it was excellent, as a lamp a disaster. An LED gives the same light for 9 W. If all households make this change, whole power plants are no longer needed. This page is about the question: how much of what you put in comes out as what you *want*?

## Efficiency

efficiency = useful output ÷ total input × 100%

!draw 360 200 ; f #f7c9a0 "M10 40H150V110H10Z" ; f #f5d27a "M150 40H270V28L340 52L270 76V64H150Z" ; f #f3b9b4 "M150 64V110Q204 112 208 150H194L231 190L268 150H254Q246 66 150 64Z" ; t 78 70 "input" 16 ; t 78 92 "100 J" 16 ; t 220 57 "useful 35 J" 14 ; t 312 156 "waste heat" 14 ; t 312 174 "65 J" 14 | An energy flow diagram. The width of the arrows shows the amount: 35 + 65 = 100.

::: Three ways to ask
? (a) In 800 J, useful 280 J. Efficiency? (b) 75% efficient, 1,200 J in. Useful? (c) 40% efficient, 600 J needed. Input?
(a) 280 ÷ 800 = 0.35. (b) 1,200 × 0.75 = 900. (c) 600 ÷ 0.40 = 1,500
= 35%, 900 J, 1,500 J
:::

More than 100% is impossible. (Heat pumps are advertised with "400%". They do not make energy. They *move* heat from outside to inside and use electricity only for the pumping.)

## Chains multiply

| Step | Efficiency |
| coal plant | 38% |
| power line | 94% |
| charger and battery | 88% |
| electric motor | 90% |

::: From coal to wheel
? What is the total efficiency?
0.38 × 0.94 × 0.88 × 0.90 ≈ 0.283
= About 28%. A gasoline car: about 20 to 25% from the tank to the wheel. With wind power the first step is gone, and the chain has 74%.
:::

Do not add or average the percentages.

## Power, energy, and your bill

P = E ÷ t, P = V × I, I = V ÷ R

A **kilowatt-hour** is an amount of energy: 1 kW for 1 h = 3,600,000 J.

::: Which costs more?
? A hair dryer (1,800 W) for 10 minutes or a router (10 W) all day? Price: $0.17 per kWh.
1.8 × {1/6} = 0.30 kWh. 0.010 × 24 = 0.24 kWh
= The hair dryer, 5 cents against 4 cents. In a year the router costs about $15.
:::

::: Electric values
? A heater has a resistance of 9.6 Ω at 120 V. What current and what power?
120 ÷ 9.6 = 12.5 A. 120 × 12.5 = 1,500
= 12.5 A, 1,500 W
:::

## Why always heat?

Energy that shakes many particles in a disordered way is hard to collect again. Every conversion lets some of it escape. Where to look for losses:

| Loss | Remedy |
| friction | bearings, oil |
| resistance in wires | thicker or shorter wires |
| air drag | smooth shape |
| heat through walls | insulation |
| sound, vibration | balance, firm mounting |

Engines that make motion from heat have an additional limit: even a perfect one can use only the share 1 − T_cold ÷ T_hot (in kelvin).

::: The limit for a steam plant
? Steam at 810 K, cooling water at 300 K.
1 − 300 ÷ 810 ≈ 0.63
= 63% at best. Real plants: 35 to 45%.
:::

## Design, build, refine: a water wheel generator

**Goal:** light an LED (at least 2.0 V and 5 mA, that is 0.010 W) with water that falls from 0.50 m. **Constraints:** at most $15, 3 hours, 2 L of water per minute, no part from a finished generator kit except a small motor.

### Step 1: calculate before you build

::: Is it possible at all?
? What power does the water deliver?
2 kg × 9.8 × 0.50 = 9.8 J per 60 s
= 0.163 W. The LED needs 0.010 W, so 6% efficiency is enough. The project is realistic.
:::

### Step 2: build and measure

| Version | Change | Voltage (V) | Current (mA) | Power (mW) |
| 1 | 4 flat spoons, motor on the axle | 0.6 | 2 | 1.2 |
| 2 | 8 deep spoons | 0.9 | 3 | 2.7 |
| 3 | + pulley 1 : 4, motor turns faster | 2.3 | 5.5 | 12.7 |

::: Efficiency of each
? Calculate it for versions 1 and 3 (input 163 mW). Which change helped more?
1.2 ÷ 163 ≈ 0.7%. 12.7 ÷ 163 ≈ 7.8%
= 0.7% and 7.8%. The pulley: more than 4 times as much as before. The LED lights up only with version 3.
:::

### Step 3: refine for a reason

*Observation:* water splashes over the sides, and the axle wobbles.

::: Next change
? Suggest one improvement, name the loss it reduces, and predict what you will measure.
= Example: side walls on the spoons. Less water leaves without pushing, so more of the 163 mW reaches the wheel. The power should rise, maybe to 15 mW. Or a straw as a bearing: less friction.
:::

Change **one** thing at a time. If you add walls *and* a new axle, you will not know which one helped.

### Step 4: decide with criteria

| | Weight | A: 20%, $6 | B: 35%, $14 | C: 45%, $22 |
| efficiency | 2 | 2 | 3 | 4 |
| cost | 1 | 4 | 2 | – |
| **sum** | | 8 | 8 | out |

::: What now?
? C is the most efficient. Why is it out? A and B have the same sum. How would you decide?
= C costs more than the limit of $15. A constraint cannot be outweighed. For A and B, add another criterion (for example how long it lasts) or ask which weight is really right.
:::

## Other devices you can build

Solar oven (light → heat), rubber-band car (elastic → motion), wind turbine, thermoelectric candle fan. For each one, write down: input form, useful output form, main loss, and how you will measure the input and the output **in joules or watts**. Without both numbers there is no efficiency.

## Mix-ups

- kW (power) and kWh (energy). "The fridge uses 1 kWh" makes sense only with a time ("per day").
- Minutes and hours: 10 min = {1/6} h, not 0.10 h.
- "Wasted" does not mean "gone". The sum is always 100%.

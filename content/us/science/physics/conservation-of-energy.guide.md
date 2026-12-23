## The physicist and the bowling ball

A teacher hangs a bowling ball on a long rope from the ceiling. She pulls it to her nose, lets go, and stands perfectly still. The ball swings away, comes back, faster and faster ... and stops a finger's width before her face. The class screams. She smiles. She knows that the ball cannot rise higher than where it started. (She was careful not to *push* it.) That is how sure physicists are of the conservation of energy.

## The bookkeeping rule

Total energy before + what flows in − what flows out = total energy after

It is like a bank account. Money can move between savings, checking, and cash. The sum changes only if something is paid in or out.

## Without friction: height ⇄ speed

mgh = ½mv² → the mass cancels → **v = √(2gh)**

::: Roller coaster
? The first hill is 45 m high, and the car starts from rest. How fast is it at the bottom? And at the top of the second hill, 25 m high?
Bottom: √(2 × 9.8 × 45) = √882 ≈ 29.7
Second hill: only 20 m have been turned into speed: √(2 × 9.8 × 20) ≈ 19.8
= 29.7 m/s and 19.8 m/s
:::

It does not matter how steep or crooked the track is. Only the **difference in height** counts.

!draw 360 200 ; f #e8dcc6 "M14 190V40Q46 36 72 90T142 164Q176 170 200 110Q222 66 252 110Q280 162 346 164V190Z" ; c K 4 "M14 40Q46 36 72 90T142 164Q176 170 200 110Q222 66 252 110Q280 162 346 164" ; ~ 14,34 346,34 R 2 ; o 24 32 8 R+K ; o 142 154 8 R+K ; o 226 76 8 R+K ; t 252 26 "it can never get above this line" 13 R ; t 76 52 "all PE" 13 ; t 142 134 "all KE" 13 ; t 286 72 "some of both" 13 | The hills after the first one must be lower.

::: Will it make it?
? The car has 14 m/s at the bottom of the second hill. How high can the hill be?
h = v² ÷ (2g) = 196 ÷ 19.6 = 10
= 10 m
:::

## With friction: a third column

Friction does not destroy energy. It turns it into thermal energy.

| Point | PE (J) | KE (J) | Thermal (J) | Sum |
| A, top | 6,000 | 0 | 0 | 6,000 |
| B, halfway | 3,000 | 2,700 | **300** | 6,000 |
| C, bottom | 0 | 5,300 | **700** | 6,000 |

::: Fill in the table
? At D the car is on a small hill with PE 2,000 J, and the thermal energy has grown to 900 J. How large is KE? What is its speed, if the mass is 25 kg?
6,000 − 2,000 − 900 = 3,100. v² = 2 × 3,100 ÷ 25 = 248
= 3,100 J, about 15.7 m/s
:::

::: How strong is the friction?
? Between A and C the car covered 140 m. What was the average friction force?
W = F × d, 700 ÷ 140
= 5 N
:::

## Bouncing balls and lost percentages

A ball rises after each bounce to 64% of the previous height.

::: Third bounce
? It starts at 2.00 m. How high after three bounces?
2.00 × 0.64 × 0.64 × 0.64 ≈ 0.52
= 0.52 m. The other 74% of the energy is now in the warm ball, the floor, and the sound.
:::

## Create a computational model

This is what the standard asks for: a small program (or a spreadsheet) that calculates the change of **one** part of the system when the others are known. Let's build one for a cup of tea in a room.

**System:** tea (250 g), room air around it. Known flows: to the air 40 J per second at the beginning, a heating plate that delivers 15 J per second.

1. Cells for the constants: m = 250, c = 4.18, P_in = 15, k = 0.67 (J per second for each degree of difference), T_room = 20.
2. A column for time, step 60 s.
3. T in the first row: 80.
4. In each row: E_out = k × (T − T_room) × 60, E_in = P_in × 60, ΔE = E_in − E_out, new T = T + ΔE ÷ (m × c).

| min | T (°C) | In (J) | Out (J) | Net (J) |
| 0 | 80.0 | 900 | 2,412 | −1,512 |
| 1 | 78.6 | 900 | 2,354 | −1,454 |
| 2 | 77.2 | 900 | 2,298 | −1,398 |
| 3 | 75.8 | ... | ... | ... |

::: Check a row
? Recalculate the temperature after the first minute.
1,512 ÷ (250 × 4.18) ≈ 1.45. 80.0 − 1.45
= 78.55, rounded 78.6 °C
:::

::: Where does it end?
? At which temperature does the tea stay constant?
In = out: 15 = 0.67 × (T − 20), T − 20 ≈ 22.4
= About 42 °C. The model will creep toward this value.
:::

In Python the core is only three lines:

`dE = P_in*60 - k*(T - 20)*60` `T = T + dE/(m*c)` `print(minute, T)`

**Always add a control:** a column "sum of everything" (tea + room + plate). If it is not constant, there is a mistake in your formulas, not in nature.

::: Limits of the model
? Name two assumptions.
= The whole tea has the same temperature; evaporation is left out; the room does not get warmer (any two)
:::

## Is there a perpetual motion machine?

Patent offices reject them without a test. Each design hides one of two mistakes: it gets energy from nowhere (forbidden by conservation), or it forgets friction.

::: Find the mistake
? "A motor drives a generator, and the generator supplies the motor. And there is still some left for a lamp."
Motor 90%, generator 90%: 0.9 × 0.9 = 0.81
= After each round only 81% is left. After 10 rounds 12%. It stops, even without the lamp.
:::

## Phrases to improve

| Said | Better |
| "The energy is used up." | It has spread out as thermal energy. |
| "The ball loses its energy." | It passes it on to the floor and the air. |
| "Heavy cars roll faster." | v = √(2gh) has no m. (Air drag is less important for heavy ones.) |


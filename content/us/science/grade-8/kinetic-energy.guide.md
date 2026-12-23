## Why 40 mph is not "twice as dangerous" as 20

At 20 mph a car needs about 6 meters to stop after the brakes are on. At 40 mph you would guess 12. In fact it is about 24. The speed is doubled, but the energy that the brakes must take away is **four** times as large. This one fact decides about life and death, and you can see it in a graph.

## The formula

**KE = {1/2} × m × v²**

m is the mass in kg, v the speed in m/s, KE the kinetic energy in joules (J).

The order matters: first square the speed, then multiply by the mass, then take half.

::: Step by step
? A 3 kg ball rolls at 4 m/s. What is its kinetic energy?
4² = 16
3 × 16 = 48
48 ÷ 2 = 24
= 24 J
:::

A common error: 3 × 4 = 12, 12² = 144, half is 72. <!--wrong--> Here the mass was squared as well. Only the **speed** is squared.

## Two experiments, two shapes

**Mass changes, speed is always 2 m/s:**

| Mass | KE |
| 1 kg | 2 J |
| 2 kg | 4 J |
| 3 kg | 6 J |
| 4 kg | 8 J |

**Speed changes, mass is always 2 kg:**

| Speed | KE |
| 1 m/s | 1 J |
| 2 m/s | 4 J |
| 3 m/s | 9 J |
| 4 m/s | 16 J |

!draw 360 220 ; - 30,16 30,170 K 2.5 ; - 30,170 164,170 K 2.5 ; - 30,170 154,40 B 4 ; o 61 138 4.5 B- ; o 92 105 4.5 B- ; o 123 72 4.5 B- ; o 154 40 4.5 B- ; t 97 194 "mass" 14 ; t 46 14 "KE" 14 ; t 97 214 "straight line" 13 B ; - 210,16 210,170 K 2.5 ; - 210,170 344,170 K 2.5 ; c R 4 "M210 170Q272 170 334 36" ; o 241 162 4.5 R- ; o 272 137 4.5 R- ; o 303 95 4.5 R- ; o 334 36 4.5 R- ; t 277 194 "speed" 14 ; t 226 14 "KE" 14 ; t 277 214 "curve, steeper and steeper" 13 R | The shape of the graph tells you the relationship.

- KE and **mass**: *proportional*. Double one, double the other.
- KE and **speed**: *squared*. Double the speed, 4 times the KE. Three times the speed, 9 times.

::: How do the steps grow?
? In the second table, how much is added for each extra 1 m/s?
4 − 1 = 3, 9 − 4 = 5, 16 − 9 = 7
= 3, 5, 7: more each time. That is why the line bends upward.
:::

## Use the factors, not the formula

You often do not need the formula at all.

::: Speed times 3
? A sled has 50 J. Its speed becomes three times as large. What is the new KE?
3² = 9, and 50 × 9 = 450
= 450 J
:::

::: Half the speed
? A bike has 800 J and slows down to half the speed. How much is left?
({1/2})² = {1/4}, and 800 ÷ 4 = 200
= 200 J. It has lost three quarters of its energy.
:::

::: Both change
? The mass is doubled and the speed is halved. What happens to the KE?
× 2 for the mass, ÷ 4 for the speed
= It becomes half as large
:::

## Compare fairly

Which has more kinetic energy: a 60 kg runner at 8 m/s or a 1,500 kg car at 1.5 m/s?

::: Calculate
? Find both values.
Runner: 8² = 64, 60 × 64 = 3,840, half: 1,920 J
Car: 1.5² = 2.25, 1,500 × 2.25 = 3,375, half: 1,687.5 J
= The runner! At walking speed, even a car has little kinetic energy.
:::

## Back to the brakes

The brakes turn kinetic energy into heat. If they push with the same force all the time, the stopping distance grows with the KE.

!graph 20 100 20_mph:6 40_mph:24 60_mph:54 80_mph:96 | Braking distance in meters on a dry road (typical values, without reaction time).

::: Predict
? The distance at 20 mph is 6 m. Show that 54 m at 60 mph fits the rule.
60 is 3 times 20. 3² = 9, and 6 × 9 = 54
= It fits
:::

In bad weather each distance gets longer, but the pattern stays.

## Make your own graph

Roll a ball down a ramp into a paper cup lying on its side. The cup slides. The distance it slides shows how much energy the ball had.

1. **Mass:** use balls of the same size but different mass, always from the same height. (They all arrive at about the same speed.)
2. **Speed:** use one ball, but start it from different heights. Measure the speed with a phone video: distance ÷ time over the last 20 cm.
3. Make two graphs. Speed or mass goes on the x-axis (what you change), the sliding distance on the y-axis (what you measure).

Which graph looks straight, which one bends? Draw a smooth line through the points. Do not just connect them from dot to dot, because every measurement has a small error.

## Test yourself

- An object at rest has a KE of ... *(0 J)*
- Can KE be negative? *(No. v² is never negative, and direction does not matter.)*
- Two cars have the same KE. One has 4 times the mass. How do the speeds compare? *(The lighter car is 2 times as fast, because 2² = 4.)*

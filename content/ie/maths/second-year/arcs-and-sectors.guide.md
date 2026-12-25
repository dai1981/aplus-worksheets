## What the wiper leaves behind

It is raining, and the wiper on the back window of a car swings to and fro. It cleans a shape like a fan. But not the whole fan: near the pivot there is no rubber, and a small fan stays dirty. How much glass can the driver see through?

!draw 440 230 ; - 220,210 52,96 K 3 ; - 220,210 388,96 K 3 ; p H+G 52,96 80,63 113,38 150,20 190,10 220,8 250,10 290,20 327,38 360,63 388,96 270,176 254,160 240,153 220,150 200,153 186,160 170,176 ; o 220 210 6 K ; t 220 90 "clean" 18 G ; t 220 184 "dirty" 13 | A big sector with a small sector missing.

You will be able to answer that at the end of the second section.

## A fraction of a circle

A slice between two radii is a **sector**. Its round edge is an **arc**. There is nothing new to learn, only one question: *what fraction of the whole circle have I got?*

**fraction = {θ//360}**

| | Whole circle | Slice |
| Edge | 2πr | {θ//360} × 2πr |
| Area | πr^2 | {θ//360} × πr^2 |

::: First cancel, then calculate
? Angle 150°, radius 12 cm
{150/360} = {5/12}
Arc: {5/12} × 24π = 10π
Area: {5/12} × 144π
= 10π cm and 60π cm²
:::

::: The wiper
? It turns through 110°. The rubber goes from 15 cm to 75 cm from the pivot.
Big fan minus small fan: {110/360} × π × (75^2 − 15^2)
{11/36} × π × 5,400
= 1,650π, about 5,184 cm², roughly half a square metre
:::

## The edge of the slice

The **perimeter** of a sector is *not* just the arc. If you put a ribbon around a slice of cake, it also goes along the two cuts.

::: Arc and two radii
? r = 9 cm, θ = 80°
Arc: {80/360} × 18π = 4π, about 12.6
12.6 + 9 + 9
= 30.6 cm
:::

It is the most common way of losing marks here.

## Backwards

::: Which angle?
? A sector with r = 6 cm has an area of 15π cm².
The whole circle: 36π. The fraction: {15/36} = {5/12}
{5/12} of 360
= 150°
:::

::: Which radius?
? An arc of 7π cm belongs to an angle of 70°.
{70/360} = {7/36}. So 7π is {7/36} of the whole circle.
Whole circle: 36π = 2πr
= r = 18 cm
:::

Both times: find the fraction, then find the whole.

## A short cut without the angle

Cut the sector into many thin slices, as with the cake for πr². Each one is nearly a triangle with height r. All the bases together are the arc. So

**area = {1/2} × arc × radius**

::: Try it
? Arc 6π cm, radius 9 cm
{1/2} × 6π × 9
= 27π cm²
:::

It looks just like the formula for a triangle. That is no accident!

## Party hats

Cut a sector out of card and bring the two straight edges together. You get a cone. The arc becomes the round edge at the bottom.

::: Does it fit?
? A half circle with r = 24 cm is rolled into a hat.
The arc: {1/2} × 48π = 24π cm
So the edge of the hat is 24π, which means a radius of 12 cm.
= About 75 cm around. Too big for a head! Take r = 18 cm and check.
:::

(r = 18 gives an edge of 18π, about 57 cm. That is just right.)

## Check yourself

1. The minute hand of a clock is 10 cm long. How far does the tip go in 25 minutes? *{25/60} × 20π = {25/3}π, about 26.2 cm*
2. What is the area it sweeps? *{5/12} × 100π, about 130.9 cm²*
3. A sector has a quarter of the area of its circle. Its angle? *90°*
4. If the radius of a sector is doubled and the angle stays, what happens to the arc and to the area? *Arc × 2, area × 4*
5. Pizza for two: a 90° slice of a 40 cm pizza, or a 60° slice of a 50 cm one? *100π against {625/6}π, about 104π. The second is just ahead.*

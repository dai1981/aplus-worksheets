## A slice of pizza

A sector is nothing but a slice. For every question about a slice, ask first: **which part of the whole circle is it?**

!geo O=0,0 A=3,0 B=0,3 (O:3 OA OB )OAB:arc <AOB:90° | 90 degrees out of 360 is a quarter. So the arc is a quarter of the circumference, and the sector is a quarter of the area.

| Angle | Part |
| 180° | {1/2} |
| 120° | {1/3} |
| 72° | {1/5} |
| 45° | {1/8} |
| 40° | {1/9} |
| 270° | {3/4} |

If the angle is nice, use the small fraction instead of {θ/360}. It keeps the numbers small.

Then ask the second question: do I need the **edge** or the **surface**? The edge comes from 2πr, the surface from πr^2.

::: Crust and topping
? A pizza with a radius of 8 inches is cut into 45° slices. How long is the crust of one slice, and how large is its area?
Part: {1/8}.
Crust: {1/8} × 2π × 8 = 2π.
Area: {1/8} × π × 64 = 8π.
= about 6.3 inches, and about 25.1 square inches
:::

Leave π until the last step. If you round it early, the mistake grows with every multiplication.

## The fence around the slice

The arc is only the curved part. If a question asks for the **perimeter** of a sector, there are two straight edges as well.

::: Three parts
? A flower bed is a sector with a radius of 6 m and an angle of 80°. How much edging does it need?
Arc: {2/9} × 12π = 8.4 m.
Straight edges: 6 + 6 = 12 m.
= about 20.4 m
:::

Walk around the figure with your finger. You notice immediately if you forget something.

## Backward

::: From the arc to the angle
? An arc is 5π cm long, and the radius is 9 cm. How large is the angle?
The whole circumference is 18π.
Part: {5/18}. And {5/18} of 360 is 100.
= 100°
:::

::: From the area to the radius
? A sector with an angle of 60° has an area of 24π. Find the radius.
It is {1/6} of the circle, so the whole circle has 6 × 24π = 144π.
r^2 = 144.
= 12
:::

The path is always the same: from the slice to the whole circle, and then to what you are looking for.

## Radians: measure the angle with the radius

360 is a number that people chose long ago. A circle does not know it. Radians are more natural: take a string as long as the radius, and lay it along the edge. The angle that belongs to it is 1 radian, about 57°.

How often does the radius fit around the whole circle? 2π times, because the circumference is 2πr. So 360° = 2π, and half of it is the line to remember:

**180° = π radians**

| Degrees | 30 | 45 | 60 | 90 | 120 | 180 | 270 |
| Radians | {π/6} | {π/4} | {π/3} | {π/2} | {2π/3} | π | {3π/2} |

::: Both ways
? Convert 150° to radians, and {7π/6} to degrees.
150 out of 180 is {5/6}.
For the way back, replace π by 180: 7 × 180 ÷ 6.
= {5π/6}, and 210°
:::

In radians, the formulas become short, because the fraction is already inside the angle.

- Arc: s = rθ
- Area: {1/2}r^2θ

::: Short and quick
? r = 10 and θ = 1.2 radians. Find the arc and the area.
Arc: 10 × 1.2 = 12.
Area: {1/2} × 100 × 1.2 = 60.
= 12 and 60, without any π
:::

With degrees, these short formulas give nonsense. 10 × 60 is not the length of an arc for 60°. If you see no degree sign, assume radians.

The short formula for the area comes from the long one. A full turn is 2π, so the slice is {θ//2π} of the circle: {θ//2π} × πr^2. The π cancels, and {1/2}r^2θ is left. For the arc, {θ//2π} × 2πr = rθ, because 2π cancels.

## Things that turn

::: A clock
? The minute hand of a tower clock is 2 m long. How far does its tip move in 25 minutes?
25 out of 60 minutes is {5/12} of a turn.
{5/12} × 2π × 2 = 5.24.
= about 5.2 m
:::

::: A wiper
? A windshield wiper is 50 cm long, but its rubber covers only the outer 40 cm. It turns 120°. How large is the area it cleans?
Large sector: {1/3} × π × 2,500. Small sector near the axle: {1/3} × π × 100.
The difference: {1/3} × π × 2,400 = 800π.
= about 2,513 square centimeters
:::

A figure with a hole is always "large minus small". Subtract the areas, not the radii: (50 − 10)^2 is 1,600, and that is something else.

## Quick check

Compare with the whole circle before you trust your result. A sector of 100° must be a bit more than a quarter. If the area comes out larger than half of the circle, you probably multiplied by {360/θ}, or you forgot the fraction entirely.

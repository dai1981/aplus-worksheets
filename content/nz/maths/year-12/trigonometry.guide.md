## Tides at Onehunga and at Auckland

At Onehunga, on the Manukau Harbour, high tide comes a few hours later than on the Waitematā, although the two harbours are only a few kilometres apart. Both tides are nearly the same curve, only shifted: a **sine curve**.

A simple model for one of them: h = 1.4 cos(30t)° + 1.9, t in hours after high tide (rounded to 12 hours). High 3.3 m, low 0.5 m. *From when to when is it below 1.2 m?*

1.4 cos(30t) = −0.7 → cos(30t) = −0.5 → 30t = 120° or 240° → **t = 4 and t = 8**. So four hours for collecting pipi.

One equation, **two** solutions. That's the most important thing in this unit.

## Exact values from two triangles

Halve a square: 1, 1, √2. Halve an equilateral triangle with sides of 2: 1, √3, 2. You can draw both in five seconds.

| | 30° | 45° | 60° |
| sin | {1/2} | {√2//2} | {√3//2} |
| cos | {√3//2} | {√2//2} | {1/2} |
| tan | {√3//3} | 1 | √3 |

## Round the circle

A point goes round a circle with a radius of 1, starting on the right, anticlockwise. cos = how far to the right, sin = how high. So you can see at once:

- sin 150° = sin 30° (same height)
- cos 300° = cos 60° (same distance to the right)
- sin 210° = −sin 30° (below)

| sin x = k | x and **180 − x** |
| cos x = k | x and **360 − x** |
| tan x = k | x and **180 + x** |

::: 3 sin x + 2 = 0 for 0° ≤ x ≤ 360°
? sin x = −{2/3}. Calculator: −41.8°
That isn't in the range. + 360: 318.2°
The other one: 180 − (−41.8) = 221.8°
= 221.8° and 318.2°
:::

And with sin 2x: look for 2x up to **720°**, and only halve at the very end. sin 2x = 0.5 → 2x = 30, 150, 390, 510 → x = 15°, 75°, 195°, 255°. Four solutions, because it goes round twice as fast.

## The identity is Pythagoras

A point (cos θ, sin θ) on a circle with a radius of 1: **sin²θ + cos²θ = 1**. And the gradient of the line to it: {sin θ//cos θ} = tan θ.

::: 2 cos²x + sin x = 1
? cos²x = 1 − sin²x: 2 − 2 sin²x + sin x = 1
2 sin²x − sin x − 1 = 0
(2 sin x + 1)(sin x − 1) = 0
sin x = 1 or −{1/2}
= 90°, 210°, 330°
:::

If there are two different functions in it, make them into one. After that it's a quadratic.

**Never divide by sin x.** From 2 sin x cos x = sin x you'd get cos x = {1/2} and lose 0°, 180°, 360°. Put everything on one side and factorise: sin x(2 cos x − 1) = 0.

## Show that …

*{1 − cos²x//sin x cos x} = tan x.* The left: {sin²x//sin x cos x} = {sin x//cos x} = tan x ∎. Start on the more complicated side, and only change that one. Don't move things from one side to the other. After all, you don't know yet that they're equal.

## A real triangle problem

*Three tramping huts. From A to B 6.2 km, from A to C 4.5 km, angle at A 74°. Somebody's missing in the triangle in between. How big is the area, and how long is it round the outside?*

Area: 0.5 × 6.2 × 4.5 × sin 74° = 13.4 km². BC² = 38.44 + 20.25 − 55.8 cos 74° = 43.31 → 6.58 km. Round: 17.3 km. How many people for a line search? If each of them can see 20 m: that's a calculation of its own, and search teams do it.

## Model something yourself

The internal about trigonometric relationships likes triangles in *three* dimensions: a pole seen from two places, a tent. Always the same: find a flat triangle in it, draw it out separately, solve it, take the result into the next. Write next to each what it's lying on ("on the ground", "standing upright").

## Try these

1. cos x = 0.4, 0° ≤ x ≤ 360°
2. tan x = −1, 0° ≤ x ≤ 360°
3. sin²x = {3/4}: how many solutions up to 360°?
4. Simplify (sin x + cos x)² − 1.

*Answers: 66.4° and 293.6°. 135° and 315°. Four: 60, 120, 240, 300. 2 sin x cos x.*

## For families

Look at a tide table for the nearest beach (for a whole day: two highs, two lows). Draw the four points and a smooth curve through them. Then ask: "When will the water be at 1 m?" You'll see four times. On the calculator there's only one. That's exactly the difference between pressing buttons and trigonometry.

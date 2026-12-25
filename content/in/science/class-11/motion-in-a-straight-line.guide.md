## What is new since Class 9?

You know v = u + at. In Class 11 three things are added: motion with *signs*, *instantaneous* velocity through calculus, and graphs that you must be able to turn into one another. Whoever takes the signs lightly will suffer until March.

## Choose your axis, then stay loyal

Decide first: where is zero, which direction is plus? After that let the *numbers* carry the signs.

::: Up is plus
? A ball is thrown up at 20 m/s from the roof of a house 25 m high. After what time does it hit the ground? (g = 10 m/s²)
u = +20, a = −10, and the ground lies at s = −25
−25 = 20t − 5t²
t² − 4t − 5 = 0, so (t − 5)(t + 1) = 0
= t = 5 s. No need to split it into “up”, “down” and “the rest”. The minus sign of s does it all.
:::

At the top the velocity is zero, but the acceleration is *still* −10. If it were zero as well, the ball would stay up there.

## The slope at one instant

Average velocity uses two points, Δx/Δt. Bring the points closer and closer: **v = dx/dt**, and **a = dv/dt = d²x/dt²**.

::: A car given by a formula
? x = 3 + 8t − 2t² (metres, seconds). Find v and a, the moment of rest, and the distance covered in the first 3 s.
v = 8 − 4t, a = −4
v = 0 at t = 2: x(0) = 3, x(2) = 11, x(3) = 9
Out: 11 − 3 = 8. Back: 11 − 9 = 2.
8 + 2 = 10
= At rest at 2 s. Distance 10 m, but displacement only 6 m. *Always* check whether it turns round in between!
:::

## Deriving with calculus

CBSE wants the equations also by integration:

> dv = a dt → v − u = at
>
> dx = v dt = (u + at) dt → x = ut + ½at²
>
> a = v dv/dx → a dx = v dv → v² − u² = 2ax

All three hold *only for constant a*. If a depends on t, go back to the first line of each and integrate for yourself.

## Graph into graph

!trend -10 10 20 0:0 2:20 4:20 6:0 7:-10 | v in m/s against t in s

| Read off | How | Here |
| acceleration, first 2 s | slope | 10 m/s² |
| displacement up to 6 s | area | 80 m |
| after 6 s | below the axis | it moves back |

::: The area, piece by piece
? Check the 80 m, and find displacement and distance up to 7 s.
1/2 × 2 × 20 = 20
2 × 20 = 40
1/2 × 2 × 20 = 20
20 + 40 + 20 = 80
From 6 to 7 s: 1/2 × 1 × 10 = 5, below the axis
= Displacement 80 − 5 = 75 m, distance 80 + 5 = 85 m.
:::

A graph of x against t can never run vertically, never go back in t, and never have two values at one time. “Which graph is impossible?” is a favourite MCQ.

## Relative velocity saves work

::: Two trains
? A 120 m train at 72 km/h overtakes a 180 m goods train at 36 km/h on the parallel track. How long does it take?
72 − 36 = 36 km/h, that is 10 m/s
120 + 180 = 300 m
300 ÷ 10 = 30
= 30 s. If they meet instead: 108 km/h = 30 m/s, so 10 s.
:::

## Galileo’s odd numbers

A body falling from rest covers 5, 15, 25, 35 m in successive seconds (g = 10): in the ratio 1 : 3 : 5 : 7. The distance in second number n is u + ½a(2n − 1). It is a neat check for tables in a data question.

::: Drops from a tap
? Drops leave a tap at equal intervals. When the first touches the ground 5 m below, the *fourth* is just about to fall. How high is the third?
Between first and fourth there are three intervals, ratios 1 : 3 : 5, together 9.
The third drop has fallen for one interval: 5 × 1/9
= It has fallen about 0.56 m and hangs about 4.4 m above the ground.
:::

## Mistakes with a price

- Average speed for equal *distances* is 2v₁v₂ ÷ (v₁ + v₂), not the mean.
- “Retardation 4 m/s²” means a = −4. Do not use both minus signs.
- |displacement| ≤ distance, always.

**Write it yourself:** film a ball rolling down a gutter in slow motion with a tape beside it. Take x every 0.1 s, plot x–t, draw tangents at five points and from their slopes make the v–t graph. Its slope should be constant. If it is not: friction, or your tangents?

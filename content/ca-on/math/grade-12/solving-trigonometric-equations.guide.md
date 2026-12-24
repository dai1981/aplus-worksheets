## One question, many answers

sin x = 0.5. The calculator says 30° (or {π/6}). But a Ferris wheel passes the same height *twice*, once going up and once coming down. The second one is 150°. The calculator doesn't tell you. You have to know.

!fn 0 7 -1.5 1.5 1 0.5 sin(x) 0.5 .,0.5236,0.5 .,2.618,0.5 | In radians from 0 to 2π: sin x meets the line 0.5 at π/6 and at 5π/6.

## The plan

!flow get it alone ; reference angle ; quadrants ; angles | The same four steps every time.

| Quadrant | Angle (R = reference angle) |
| 1 | R |
| 2 | π − R |
| 3 | π + R |
| 4 | 2π − R |

::: Exact
? 2cos x + √3 = 0, 0 ≤ x ≤ 2π
cos x = −{√3//2}. Reference angle {π/6}.
Cosine is negative in 2 and 3.
= x = {5π/6}, {7π/6}
:::

For the reference angle, always put in the *positive* number. Think about the sign afterwards.

::: With the calculator
? 3 tan x − 5 = 0, 0 ≤ x ≤ 2π
tan x = {5/3}, R = 1.030
Positive in 1 and 3: 1.030 and 3.142 + 1.030
= x is about 1.03 or 4.17
:::

RAD, not DEG! If the interval has a π in it, the answers are in radians.

At the edges (0, 1, −1) don't use quadrants. Look at the graph: cos x = −1 only at π. sin x = 0 at 0, π, 2π.

## Quadratics in disguise

::: Factor
? 2sin²x − sin x − 1 = 0
Let s = sin x: 2s² − s − 1 = (2s + 1)(s − 1)
sin x = −{1/2}: {7π/6}, {11π/6}
sin x = 1: {π/2}
= three solutions
:::

If you get cos x = 3 or sin x = −1.5, there are none. Write "no solution," not "error."

**Never divide by sin x or cos x!** sin x cos x = sin x: divided, you'd get cos x = 1 and only x = 0, 2π. You'd lose π. Better: sin x(cos x − 1) = 0.

**Two different functions?** Make it one. 2cos²x + 3 sin x = 3 → 2(1 − sin²x) + 3 sin x − 3 = 0 → 2sin²x − 3 sin x + 1 = 0 → (2 sin x − 1)(sin x − 1) = 0. And cos 2x becomes 1 − 2sin²x or 2cos²x − 1, depending on what else is there.

## 2x means twice as many

::: sin 2x = {1/2}, from 0 to 2π
? 2x runs from 0 to **4π**, two full turns
2x = {π/6}, {5π/6}, {13π/6}, {17π/6}
Halve them all
= {π/12}, {5π/12}, {13π/12}, {17π/12}
:::

If you divide by 2 first and look for the second solution afterwards, you'll get two wrong ones.

No interval given? Then add "+ 2πn, n any integer." For tan it's + πn.

## The tide

In the Bay of Fundy the water rises and falls by up to 16 m. Suppose at one harbour h = 5 cos({2π/12.4} t) + 7, with t in hours after high tide. A boat needs 4 m. When does it have to leave?

::: The last moment
? 5 cos(0.5067t) = −3
cos(...) = −0.6, so 0.5067t = 2.214
= after about 4.4 hours, and it can return at 12.4 − 4.4 = 8.0
:::

In a story, always ask: do they want the first time, all times or how *long*? Here the harbour is too shallow for 3.6 hours. Find a tide table for Moosonee on James Bay (yes, Ontario has tides!). Can you make an equation from it?

## Check it with a graph

Left side in one line, right side in the other, count the crossings in the interval. Three crossings, but only two solutions on your paper? Then you know what to look for. It takes 20 seconds, and it's the best insurance there is.

## For the course

MHF4U: "Solve linear and quadratic trigonometric equations, with and without graphing technology, for the domain of real values from 0 to 2π." "Without" means exact values from the unit circle. If the circle sits in your head, half of this unit is a present.

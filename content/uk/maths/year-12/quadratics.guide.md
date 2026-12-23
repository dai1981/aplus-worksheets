## Three faces, one quadratic

By now you should be able to go from each form to the others without thinking. f(x) = 2x² − 12x + 10:

- 2(x − 1)(x − 5): the **roots**, 1 and 5
- 2(x − 3)² − 8: the **turning point** (3, −8)
- 2x² − 12x + 10: the **y-intercept** 10

::: Complete the square, with a number in front
? Write 5 + 6x − 3x² in the form a − b(x + c)².
−3[x² − 2x] + 5
−3[(x − 1)² − 1] + 5
= 8 − 3(x − 1)²
:::

So the greatest value is 8, for x = 1. Nothing differentiated!

::: Hidden in a fraction
? What’s the largest value of {12//x² − 4x + 7}?
The bottom: (x − 2)² + 3, at least 3
= 4, when x = 2
:::

If the bottom is as *small* as possible, the fraction is as *large* as possible.

## The discriminant is a detective

Δ = b² − 4ac answers "how many?", without solving anything.

| Δ | Roots | The curve … |
| > 0 | two real ones | cuts the axis twice |
| 0 | one repeated | touches it |
| < 0 | no real ones | doesn’t meet it |

::: Always the same number of roots
? Prove that x² + kx − 5 = 0 has two different real roots for every k.
Δ = k² + 20
k² ≥ 0, so Δ ≥ 20 > 0
= Two different roots, whatever k is ∎
:::

::: A little harder
? Show that x² + (k + 3)x + k = 0 always has real roots.
Δ = (k + 3)² − 4k = k² + 2k + 9
= (k + 1)² + 8 > 0 ∎
:::

Look what happened: to show that Δ is always positive, you complete the square *again*. This double step is typical at A level.

::: An inequality in k
? For which k has kx² − 8x + k = 0 no real roots?
64 − 4k² < 0, so k² > 16
= k < −4 or k > 4
:::

"Real roots" (without "two different") means Δ **≥** 0. Read that word by word.

## Disguised quadratics

One power is twice the other. Give the smaller one a new name.

| Equation | Let u = |
| x⁴ − 13x² + 36 = 0 | x² |
| x − 7√x + 10 = 0 | √x |
| 9ˣ − 4 × 3ˣ + 3 = 0 | 3ˣ |
| 2 sin²x − sin x = 1 | sin x |

::: And back again
? x⁴ − 13x² + 36 = 0
u² − 13u + 36 = (u − 4)(u − 9)
x² = 4 or x² = 9
= x = ±2 or x = ±3
:::

Finding u isn’t the end. People stop there and give 4 and 9 as an answer. Go back to x!

## Sum and product of the roots

If p and q are the roots, then a(x − p)(x − q) = ax² − a(p + q)x + apq. Compare:

**p + q = −{b//a}, pq = {c//a}**

::: Check in seconds
? Are 0.22 and −2.22 the roots of 2x² + 4x − 1 = 0?
Sum: −2 = −{4/2} ✓. Product: −0.49, and it should be −0.5
= Yes (rounded)
:::

## Which inequality?

::: Factorise first
? 2x² + 5x − 3 ≥ 0
(2x − 1)(x + 3): roots {1/2} and −3
Smile, and above the axis: outside
= x ≤ −3 or x ≥ {1/2}
:::

With a minus in front (−x² + …) multiply by −1 first and turn the sign. Or draw a frown. Both are fine, but don’t do both.

## A model

::: The arch
? A footbridge is a parabola, 40 m wide and 8 m high in the middle. A lorry is 5 m high and 12 m wide. Does it fit under it, in the middle?
Origin in the middle on the ground: y = 8 − ax²
0 = 8 − 400a, so a = 0.02
At x = 6: 8 − 0.72 = 7.28
= Easily
:::

::: How wide may a 5 m lorry be?
? 5 = 8 − 0.02x²
x² = 150, so x = 12.2
= Up to about 24.5 m
:::

The clever choice of the origin was the most important step. If it’s in the middle, there’s no x-term.

## Why ± at all?

A quadratic is symmetrical. Its axis is at −{b//2a}, and the roots are equally far from it, on both sides: √Δ divided by 2a. So read the formula like this: "**Go to the middle, then the same distance to the left and to the right**." Suddenly it isn’t a monster any more.

In Year 13, and if you do Further Maths, you’ll also learn what happens when Δ is negative. The two roots leave the line. One goes up, one goes down, into a second dimension that nobody had expected to be there.

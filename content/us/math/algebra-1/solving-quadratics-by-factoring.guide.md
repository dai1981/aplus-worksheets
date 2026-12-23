## Zero is a very special number

If I tell you that two numbers multiply to 12, you know almost nothing. They could be 3 and 4, 2 and 6, or 24 and 0.5. But if I tell you that two numbers multiply to **0**, then you know for sure: one of them is 0.

No other number has this property. That is why the equation must be "= 0" before you factor.

::: What goes wrong with 8
? (x + 1)(x − 6) = 8
It is **not** x + 1 = 8 or x − 6 = 8. Multiply out first: x^2 − 5x − 6 = 8.
Bring the 8 over: x^2 − 5x − 14 = 0.
Factor: (x − 7)(x + 2) = 0.
= x = 7 or x = −2
:::

Check with 7: 8 × 1 = 8. Check with −2: (−1) × (−8) = 8.

## Three lines, every time

1. Everything to one side, 0 on the other. If you can, keep x^2 positive.
2. Factor.
3. Each parenthesis gives one small equation.

::: With a number in front
? 2x^2 = 7x + 15
2x^2 − 7x − 15 = 0.
Product −30, sum −7: −10 and 3. So 2x(x − 5) + 3(x − 5) = 0.
(2x + 3)(x − 5) = 0, so 2x + 3 = 0 or x − 5 = 0.
= x = −{3/2} or x = 5
:::

Two slips happen in line 3. From x − 5 = 0 people write −5, but it is 5. And from 2x + 3 = 0 people write −3 and forget to divide by 2.

A common factor that is only a number gives no solution. In 4(x − 1)(x + 6) = 0, the 4 is never 0, so there are two solutions and not three.

## The solution that gets lost

x^2 = 9x looks harmless. Divide by x, and you have x = 9. But put in 0: it works, too! Where did it go?

You are only allowed to divide by something that is not 0, and x could be 0. By dividing, you threw a solution away. The safe way:

::: Never divide by x
? 5x^2 = 30x
5x^2 − 30x = 0.
Take out 5x: 5x(x − 6) = 0.
= x = 0 or x = 6
:::

## What the solutions look like

The solutions of x^2 − 2x − 8 = 0 are the places where the graph of y = x^2 − 2x − 8 crosses the x-axis.

!fn -4 6 -10 8 1 2 x^2-2*x-8 -2,0 4,0 | Because x² − 2x − 8 = (x − 4)(x + 2), the graph is at height 0 for x = 4 and x = −2.

A parabola can cross the axis twice, touch it once, or miss it. So a quadratic equation has two solutions, one, or none.

| Equation | Factored | Solutions |
| x^2 − 3x − 10 = 0 | (x − 5)(x + 2) = 0 | 5 and −2 |
| x^2 − 10x + 25 = 0 | (x − 5)^2 = 0 | only 5 |
| x^2 + 25 = 0 | cannot be factored | none (no square is −25) |

## No x-term? Use roots

If there is only a square and a number, factoring is not needed.

::: Free the square first
? 3(x + 2)^2 − 5 = 43
Add 5: 3(x + 2)^2 = 48. Divide by 3: (x + 2)^2 = 16.
Root, with **both** signs: x + 2 = 4 or x + 2 = −4.
= x = 2 or x = −6
:::

Do not multiply out (x + 2)^2 here. It would work, but it turns a two-line problem into a long one. The ± comes in at the moment when you take the root, not earlier and not later.

If the number is not a perfect square, leave the root: x^2 = 7 gives x = √7 or x = −√7.

## Area problems

::: One solution makes no sense
? A rectangle is 5 m longer than it is wide. Its area is 84 m². How long is it?
Width w, length w + 5: w(w + 5) = 84.
w^2 + 5w − 84 = 0. Product −84, sum 5: 12 and −7.
(w + 12)(w − 7) = 0, so w = −12 or w = 7. A width is not negative.
= The length is 7 + 5 = 12 m.
:::

::: A path around a garden
? A garden is 8 m by 12 m. A path of the same width goes all around it. Together they cover 140 m². How wide is the path?
The path adds x on both sides: (8 + 2x)(12 + 2x) = 140.
96 + 40x + 4x^2 = 140, so 4x^2 + 40x − 44 = 0.
Divide by 4: x^2 + 10x − 11 = 0, so (x + 11)(x − 1) = 0.
= 1 m
:::

Do not cross out a negative solution automatically. For "the product of two consecutive integers is 56", the pairs 7, 8 **and** −8, −7 are both right. The story decides.

## When factoring does not work

Try the pairs for about a minute. If nothing fits, do not search for an hour. Most quadratics cannot be factored with whole numbers, and the quadratic formula solves all of them. Factoring is the shortcut for the friendly ones.

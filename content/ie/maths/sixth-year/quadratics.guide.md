## What should a ticket cost?

The drama society sold 300 tickets last year at €20. From experience, every euro on the price loses them 10 people. Should they put the price up?

If it goes up by x euro, they sell 300 − 10x tickets at 20 + x euro each.

Income = (20 + x)(300 − 10x) = 6000 + 100x − 10x^2

This is a quadratic with a minus in front of x^2, so its graph is a hill. We want the top. You could differentiate. You could also **complete the square**, and then the top can be read straight from the formula.

::: Find the top
? Write 6000 + 100x − 10x^2 in completed square form.
Take −10 out of the x terms: −10(x^2 − 10x) + 6000
Half of −10 is −5: x^2 − 10x = (x − 5)^2 − 25
−10(x − 5)^2 + 250 + 6000
= 6250 − 10(x − 5)^2
:::

A square is never negative. So the best you can do is to take nothing away, with x = 5. Price €25, 250 tickets, income €6,250. No calculus, and a proof into the bargain.

The hard spot is the third line: the −25 is **multiplied by the −10** on its way out of the bracket.

## One number that knows the roots

In the quadratic formula everything depends on what is under the root. b^2 − 4ac is the **discriminant**.

| b^2 − 4ac | Roots | The parabola |
| positive | two different real roots | crosses the x-axis twice |
| zero | equal real roots | touches it once |
| negative | no real roots, but two complex ones | misses it |
| a perfect square | rational roots | will factorise |

The last line is only for whole-number coefficients. It saves time: for 6x^2 − 7x − 20 it is 49 + 480 = 529, which is 23^2. So it is worth looking for factors.

::: Which k?
? For which values of k has x^2 + kx + 9 = 0 real roots?
We need k^2 − 36 ≥ 0
The graph of k^2 − 36 is a ∪ through −6 and 6, and we want it on or above the axis.
= k ≤ −6 or k ≥ 6
:::

Writing k ≥ ±6 is a common slip and means nothing. Sketch the ∪.

::: Real for every k
? Prove that x^2 + (k + 2)x + k = 0 has two different real roots for every real k.
(k + 2)^2 − 4k = k^2 + 4
k^2 is at least 0, so k^2 + 4 is at least 4
= Always positive, so always two different real roots
:::

The trick in such proofs is to make a square appear plus something positive.

## Can a lorry get through?

A tunnel entrance has the shape of a parabola, 8 m wide at the road and 4 m high in the middle. A lorry is 3 m wide and 3.4 m high. Does it fit if it drives in the middle?

Put the origin on the road in the centre. The roots are ±4, and the height at 0 is 4, so y = 4 − {x^2//4}. The lorry’s edges are at x = ±1.5, where the height is 4 − 0.5625, or about 3.44 m. It fits, with 4 cm to spare. You drive.

Choosing where to put the axes is half the work. With the origin in the middle there is no x term at all.

## Three forms, three uses

- ax^2 + bx + c shows where it crosses the y-axis.
- a(x − p)(x − q) shows the roots.
- a(x − h)^2 + k shows the turning point (h, k).

To find an equation from a graph, take the form that fits what you can see. The a comes last, from one more point.

## Hidden quadratics

x^4 − 13x^2 + 36 = 0 is a quadratic in x^2. So is 2^(2x) − 9 × 2^x + 8 in 2^x, or 2cos^2 x − cos x − 1 in cos x. Look for something that appears once squared and once plain. Give it a letter of its own, solve, and **go back**.

## Check yourself

1. Complete the square: x^2 + 8x + 3.
2. For which c does x^2 − 6x + c touch the x-axis?
3. Solve x^4 − 13x^2 + 36 = 0.

*Answers: 1. (x + 4)^2 − 13. 2. 9. 3. x^2 is 4 or 9, so ±2 and ±3.*

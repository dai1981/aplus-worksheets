## Geometry with an address

In about 1637 René Descartes had the idea of describing points by two numbers. It sounds harmless, but since then you've been able to *calculate* geometry. Is that angle a right angle? Does the line touch the circle? You don't have to measure any more.

## Lines: gradient and a point are enough

**y − y_1 = m(x − x_1)**

It's only the gradient formula multiplied out: for any other point (x, y) on the line, {y − y_1//x − x_1} has to be m. With this form you never have to work out c separately.

::: Through two points
? Find the line through (−2, 7) and (4, −5).
m = {−5 − 7//4 − (−2)} = {−12//6} = −2
y − 7 = −2(x + 2)
= y = −2x + 3
:::

Check it with the second point: −8 + 3 = −5. Right.

A gradient is also an angle: m = tan θ, where θ is measured from the positive x-axis. m = 1 is 45°. For m = −2, tan^(−1)(−2) is about −63°, so it's 117°.

## Why −1?

Parallel lines have the same gradient. And perpendicular ones? Everyone learns m_1 × m_2 = −1. Here's the reason.

!geo O=0,0 A=4,2 B=-2,4 -P=4,0 -Q=-2,0 OA OB ~OP:4 ~PA:2 ~BQ:4 ~QO:2 <AOB: | Turn the arrow from O to A by 90°, and it points to B.

Go 4 across and 2 up: gradient {2/4}. Now turn the whole thing by 90°. The step across becomes a step up, and the step up becomes a step *to the left*: 2 left, 4 up, gradient {4//−2}. In general {b//a} turns into {a//−b}, and multiplied together that's −1. (The only exception: horizontal and vertical lines, because a vertical one has no gradient.)

So: turn the fraction over **and** change the sign.

## Everything in one question

::: Equally far from both
? Two towns are at A(1, 2) and B(7, 6). A road should always be equally far from both. Find its equation.
Midpoint: ({1 + 7//2}, {2 + 6//2}) = (4, 4)
Gradient of AB: {4/6} = {2/3}, so perpendicular: −{3/2}
y − 4 = −{3/2}(x − 4)
= y = −{3/2}x + 10, or 3x + 2y = 20
:::

This line's called the **perpendicular bisector**. Every point on it is the same distance from A as from B. Test one: (0, 10) is √65 from A, and √(49 + 16) = √65 from B.

## How far from a line?

The shortest way from a point to a line is the perpendicular one. You can do it in three steps with what you know.

::: Point to line
? How far is P(5, 5) from y = {1/2}x?
Perpendicular through P: y − 5 = −2(x − 5), so y = −2x + 15
Where they meet: {1/2}x = −2x + 15, x = 6, y = 3
Distance from (5, 5) to (6, 3): √(1 + 4)
= √5, about 2.24
:::

## Circles

All the points that are exactly r away from (h, k). Write that down with Pythagoras and you've got the equation:

**(x − h)^2 + (y − k)^2 = r^2**

::: Hidden circle
? x^2 + y^2 + 8x − 6y + 9 = 0
(x^2 + 8x) + (y^2 − 6y) = −9
(x^2 + 8x + 16) + (y^2 − 6y + 9) = −9 + 16 + 9
(x + 4)^2 + (y − 3)^2 = 16
= centre (−4, 3), radius 4
:::

Whatever you add on the left, you must add on the right as well. If you end up with a *negative* number on the right, then there's no circle. With 0, it's just a single point.

And without a calculation: this circle touches the y-axis! Its centre is 4 away from it, and that's exactly the radius.

## A tangent

The tangent is at right angles to the radius. So:

::: Tangent
? Find the tangent to x^2 + y^2 = 25 at (3, 4).
Radius from (0, 0) to (3, 4): gradient {4/3}
Tangent: −{3/4}
y − 4 = −{3/4}(x − 3)
= 3x + 4y = 25
:::

Look at the result: 3x + 4y = 25, with the point (3, 4). Try it with (−4, 3) on the same circle. Can you see a pattern? Can you prove it for any point (a, b)?

## A tap for three tents

Three tents are at A(0, 0), B(8, 0) and C(2, 6), measured in steps of 10 m. The campground wants to put a tap exactly the same distance from all three. Where?

::: Same distance from three points
? Find the point P(x, y).
Same distance from A and B: P is on the perpendicular bisector x = 4.
Same distance from A and C: 4^2 + y^2 = (4 − 2)^2 + (y − 6)^2
16 + y^2 = 4 + y^2 − 12y + 36
12y = 24, so y = 2
= P(4, 2), and it's √20, about 4.5 steps (45 m), from each tent
:::

!xy 8 1 A,0,0 B,8,0 C,2,6 P,4,2 | The tap at P is the centre of a circle through all three tents.

So there's exactly one circle through any three points, unless they're on a straight line. Its equation here: (x − 4)^2 + (y − 2)^2 = 20. Did you notice? The y^2 disappeared by itself. If you compare two circles, a *straight line* is left.

What if the three tents make a triangle with an obtuse angle? Try C(4, 1). Where does the tap go now? Would you build it there?

## For parents and carers

A game for two on squared paper: each of you secretly draws a circle with its centre on a grid point. Take turns to name a point, and the other says "inside", "outside" or "on it". Who finds the equation first? After a few rounds they'll no longer guess, but calculate.

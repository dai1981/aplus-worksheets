## Three ways to grow

Put the same numbers into three rules.

| x | 2x | x^2 | 2^x |
| 1 | 2 | 1 | 2 |
| 2 | 4 | 4 | 4 |
| 4 | 8 | 16 | 16 |
| 6 | 12 | 36 | 64 |
| 10 | 20 | 100 | 1024 |
| 20 | 40 | 400 | 1 048 576 |

At first you can hardly tell them apart. Then 2^x runs away from everybody. In 2x and x^2, the x is a number that you calculate *with*. In 2^x it sits in the exponent and says *how often* you multiply. That's **exponential** growth.

!fn 0 5 0 25 1 5 2^x ~x^2 | y = 2ˣ (solid) and y = x² (dashed) meet at x = 2 and x = 4. After that the solid one's always ahead.

## How to recognise a rule from a table

The steps in x must all be equal. Then look at the y-values:

- the same **difference** each time: linear
- the same **second** difference: quadratic
- the same **ratio** each time: exponential
- the **product** x × y is always the same: hyperbola

::: Which one is it?
? x: 0, 1, 2, 3 and y: 5, 15, 45, 135
15 ÷ 5 = 3, 45 ÷ 15 = 3, 135 ÷ 45 = 3
Start at 5, always times 3.
= y = 5 × 3^x
:::

## Everything about y = a^x

- It always goes through **(0, 1)**, because a^0 = 1.
- It's always *above* the x-axis. Even 2^(−10) is still a tiny bit more than zero. The axis is an **asymptote**: the curve gets as close as you like, but never touches it.
- If a is larger than 1, it climbs. If a is between 0 and 1, it falls: ({1/2})^x is 2^(−x), so it's the mirror image.

y = 5 × 2^x starts at 5 instead of 1. Careful: that isn't 10^x! First the power, then times 5.

y = 2^x + 3 moves everything up by 3. The asymptote is now y = 3.

!fn -4 4 0 9 1 1 2^x ~0.5^x o,0,1 | y = 2ˣ and its mirror image y = 2⁻ˣ

## The dam and the weed

A water weed covers a dam. Every 4 days it doubles its area. On day 60 the whole dam is covered. On which day was it *half* covered?

Not on day 30! On day **56**. On day 40, after two thirds of the time, there was only {1/32} of the dam covered, about 3%. You wouldn't even have noticed. That's what's so tricky about exponential growth: for a long time it looks harmless.

## The hyperbola

Draw rectangles with an area of 12: 1 × 12, 2 × 6, 3 × 4, 4 × 3, 6 × 2, 12 × 1. Put them all with one corner at the origin. The opposite corners lie on the curve **y = {12//x}**.

!fn 0.8 13 0 14 1 2 12/x o,1,12 o,2,6 o,3,4 o,4,3 o,6,2 o,12,1 | All rectangles with an area of 12

Twice as wide, half as high. That's inverse proportion. The same curve shows how long a trip of 12 km takes at different speeds.

For x = 0 there's nothing, because you can't divide by zero. So there are two branches: one for positive x and one for negative x. If a is negative, as in y = −{12//x}, they're in the other two quadrants.

## Cubics and circles

y = x^3 keeps the sign: (−2)^3 = −8. So it comes from the bottom left and leaves at the top right, with a little rest at zero. A cubic can go up, down and up again, so it crosses the x-axis up to three times.

And x^2 + y^2 = 25? That's Pythagoras: all points that are exactly 5 away from the origin. A **circle** with radius 5. (3, 4) is on it, and so is (−4, 3). How many points with whole numbers can you find? (There are 12.)

| Rule | Shape |
| y = 3x − 2 | straight line |
| y = x^2 − 2 | parabola |
| y = x^3 | cubic |
| y = 3^x | exponential |
| y = {3//x} | hyperbola |
| x^2 + y^2 = 9 | circle, radius 3 |

## Solving by trying

::: When is it 100?
? Solve 2^x = 100 to 1 decimal place.
2^6 = 64 and 2^7 = 128
2 to the 6.6 is about 97.0 and to the 6.7 about 104.0
100 is nearer to 97.0.
= x ≈ 6.6
:::

::: Two points
? y = k × a^x goes through (0, 3) and (2, 48). Find the rule.
x = 0: k = 3
3a^2 = 48, a^2 = 16, a = 4
= y = 3 × 4^x
:::

## Steepness

A curve doesn't have just one gradient. Lay a ruler against it at the point, so that it touches there: that's the **tangent**. Now take two points on the *ruler* that are far apart, and calculate rise over run. With an exponential curve you'll discover something special: where it's twice as high, it's also twice as steep. The more there is, the faster it grows.

## Bouncing ball

Drop a ball from 2 m and measure how high it bounces, then the next time, and the next. (A slow-motion video helps.) Divide each height by the one before it. Is the ratio always about the same? Then you've got an exponential: h = 2 × r^n. After how many bounces is it under 10 cm? Predict it, then test. Try a second ball. What does r tell you about it?

## For parents and carers

"It's growing exponentially" is said about almost everything these days, and it's usually wrong. Ask your child how they'd check. The answer: divide each value by the one before it. If you get about the same number every time, then yes. If only the *differences* are the same, it's a perfectly ordinary straight line.

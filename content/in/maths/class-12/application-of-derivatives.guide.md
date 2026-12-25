## The ladder that slips faster and faster

::: A 5 m ladder leans on a wall
? Its foot is pulled away at 2 cm/s. How fast does the top come down when the foot is 4 m from the wall?
x² + y² = 25, true at every moment
Differentiate with respect to t: 2x dx/dt + 2y dy/dt = 0
At x = 4: y = √(25 − 16) = 3
4 × 0.02 + 3 dy/dt = 0
= dy/dt = −0.08/3 m/s, about 2.7 cm/s downwards
:::

!geo O=0,0 A=4,0 B=0,3 OA:4_m OB:3_m AB:5_m | The hypotenuse stays, both legs change

This is the pattern for all **related rates**: an equation that is *always* true, differentiate by t, and only then put in the numbers of the moment. If you put x = 4 too early, it becomes a constant, its derivative is 0, and the question collapses.

Mind the words. “Rate of change of the area with respect to the radius” is dA/dr = 2πr. “The rate at which the area grows” is dA/dt = 2πr · dr/dt. *Marginal cost* is dC/dx: about the price of one more article.

## Increasing or decreasing: a sign chart

f increases where f′ > 0 and decreases where f′ < 0. The sign can change only where f′ is 0 or does not exist, so find those points and test one number in each gap.

::: f(x) = 2x³ − 9x² + 12x + 15
? f′(x) = 6x² − 18x + 12 = 6(x − 1)(x − 2)
x = 0: 6 × (−1) × (−2) = 12, positive
x = 1.5: 6 × 0.5 × (−0.5) = −1.5, negative
x = 3: 6 × 2 × 1 = 12, positive
= Increasing on (−∞, 1) and (2, ∞), decreasing on (1, 2)
:::

!fn -1 4 -8 32 1 4 2*x^3-9*x^2+12*x+15 ^max,1,20 .min,2,19 | A small hill at 1, a small valley at 2

For trigonometric functions the interval matters: sin x increases on (0, π/2) and decreases on (π/2, π). “Is it increasing on (0, π)?” Neither.

## Two tests for a peak

**First derivative test.** Walk through the point from left to right. f′ goes from + to −: you were on a hilltop. From − to +: a valley. No change: neither, just a flat step, as for x³ at 0.

**Second derivative test.** At a point with f′ = 0, look at f″. Negative: the graph is curved like an umbrella, a maximum. Positive: like a cup, a minimum. Zero: *the test says nothing.* Go back to the first test.

x⁴ and x³ show why. Both have f′(0) = f″(0) = 0, but x⁴ has a minimum at 0 and x³ has not.

## Local is not absolute

The highest point of your village may be lower than the valley floor in Ladakh. On a closed interval, the absolute extremes are among few candidates: the critical points **and the two ends**.

::: The same f on [0, 3]
? Make a list
f(0) = 15
f(1) = 2 − 9 + 12 + 15 = 20
f(2) = 16 − 36 + 24 + 15 = 19
f(3) = 54 − 81 + 36 + 15 = 24
= Absolute maximum 24 at x = 3, absolute minimum 15 at x = 0
:::

The local maximum 20 is not the greatest value, and the local minimum 19 is not the least. Both extremes sit at the ends.

## Optimisation: from story to function

!flow draw and name ; one formula to optimise ; use the condition: one variable ; derivative zero, then test | The four moves

::: A box from an 18 cm square sheet
? Equal squares of side x are cut from the corners and the flaps folded up. When is the volume greatest?
V = x(18 − 2x)², for 0 < x < 9
V′ = (18 − 2x)² − 4x(18 − 2x) = (18 − 2x)(18 − 6x)
V′ = 0 for x = 9 (no box left) or x = 3
For x a little less than 3, V′ > 0; a little more, V′ < 0
= x = 3 cm, V = 3 × 12² = 432 cm³
:::

::: The cheapest tin for ghee
? A closed cylinder must hold a fixed volume V. When does it need the least sheet?
h = V/(πr²), so S = 2πr² + 2πrh = 2πr² + 2V/r
dS/dr = 4πr − 2V/r² = 0 gives V = 2πr³
h = V/(πr²) = 2r, and d²S/dr² = 4π + 4V/r³ is positive: a minimum
= Height = diameter
:::

Look on the kitchen shelf. Few tins obey this rule. Stacking, labels and the hand that has to hold them count too. Mathematics answers the question you asked, not the one you forgot.

If a root makes the work ugly, optimise the **square**: a distance is smallest exactly when its square is.

## Words that cost marks

| Asked for | Give |
| the point of maximum | x = 1 |
| the maximum value | 20 |
| the point on the curve | (1, 20) |

And never leave out the test. An answer that finds x = 3 but does not show that it is a maximum loses the last mark or two.

In the 2026–27 list you find rates, increasing and decreasing functions, maxima and minima, “simple problems” with real situations. Tangents and normals and approximations as separate topics are out.

**Build it.** Take four square sheets, 18 cm. Cut corners of 2, 3, 4 and 5 cm, fold, and fill with rice up to the edge. Which box holds the most? Calculate the four volumes first: 392, 432, 400, 320 cm³.

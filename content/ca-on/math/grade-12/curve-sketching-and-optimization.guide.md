## f, f′, f″: a family portrait

- f tells you *where* you are.
- f′ tells you if it's going *up or down*.
- f″ tells you which way the curve *bends*.

| Sign | Meaning | Picture |
| f′ > 0 | increasing | uphill |
| f′ < 0 | decreasing | downhill |
| f″ > 0 | concave up | a bowl |
| f″ < 0 | concave down | a hat |

f′ = 0 in a bowl: a minimum. In a hat: a maximum. That's the **second derivative test**. If f″ is also 0, it says nothing. Then check the sign of f′ on both sides.

::: x³ − 3x² − 9x + 5
? f′ = 3x² − 6x − 9 = 3(x − 3)(x + 1): critical at −1 and 3
f″ = 6x − 6: at −1 it's −12 (hat), at 3 it's 12 (bowl)
f(−1) = 10, f(3) = −22
f″ = 0 at x = 1: inflection point (1, −6)
= max (−1, 10), min (3, −22)
:::

!fn -4 6 -30 20 1 10 x^3-3*x^2-9*x+5 .,-1,10 .,3,-22 .,1,-6 | At (1, −6) the hat turns into a bowl. It lies exactly halfway between max and min. For cubics that's always so.

**A trap:** f′ = 0 isn't always a peak. x³ has a landing at 0. And f″ = 0 isn't always an inflection point: x⁴ at 0 stays a bowl. The *sign must change*.

## A checklist for sketching

1. Domain, intercepts
2. Asymptotes, ends
3. f′: critical points, up and down
4. f″: bending, inflection points
5. A sign table, then draw

## The best of all

Optimization is a story with a hidden parabola (or something wilder).

!flow draw, name ; one formula ; one variable ; slope zero, check | Step 3 is the hard one: use the second piece of information to get rid of a letter.

::: At the river
? A farmer has 100 m of fence for a field along a straight river. No fence on the river side. Biggest area?
A = xy, and 2x + y = 100, so y = 100 − 2x
A = 100x − 2x². A′ = 100 − 4x = 0
x = 25, y = 50. A″ = −4: a maximum
= 25 m by 50 m, 1250 m²
:::

::: A can for 355 mL
? S = 2πr² + 2πrh, and πr²h = 355
S = 2πr² + {710//r}
S′ = 4πr − {710//r²} = 0 → r³ = {710//4π}, about 56.5
r is about 3.84 cm, h about 7.67 cm
= as high as it's wide
:::

Real pop cans are taller and slimmer. Why? They fit your hand, the top costs more than the side, and they look bigger. Mathematics answers exactly the question you ask. Not more.

## Don't forget the ends

On an *interval*, the maximum may sit at the edge. f(x) = x³ − 3x² − 9x + 5 on [0, 6]: f(0) = 5, f(3) = −22, f(6) = 59. The highest is at the end, where f′ isn't 0 at all. So: calculate critical points *and* ends, and compare the values.

## Related rates

Two things change together, linked by a formula. Differentiate with respect to *time*.

::: The ladder slides
? 5 m long. The foot slides away at 0.5 m/s. How fast does the top come down when the foot is 3 m out?
x² + y² = 25 → 2x x′ + 2y y′ = 0
x = 3, y = 4: 3 × 0.5 + 4y′ = 0
= −0.375 m/s
:::

Put in the numbers *after* differentiating, never before. (Extra for MCV4U, but handy.)

## The lifeguard

You're on the beach, 40 m from the water's edge. Someone is calling, 30 m out and 60 m along. You run 6 m/s, swim 1.5 m/s. Where do you go in? T(x) = {√(1600 + x²)//6} + {√(900 + (60 − x)²)//1.5}. Graph it and read off the lowest point. Go in a good way along the beach: running is faster. Dogs fetching sticks do that by feeling. Try it with yours at the lake!

## For the course

"Solve optimization problems ... and interpret the results": that's where MCV4U puts most of its marks. Always finish with a sentence, with units, and a reason why it's a *maximum* (or minimum). "x = 25" alone isn't an answer.

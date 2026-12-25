## Rain in one night

The rain gauge at a station on the West Coast reports how *hard* it's raining: r(t) = 6t − t² (mm per hour) for the 6 hours from midnight. How much rain fell altogether?

If it were a steady 5 mm/h, you'd say 5 × 6 = 30. On the graph that's the area of a rectangle. If the speed changes, it's still the **area** below the curve. And you get it with the antiderivative:

∫₀⁶ (6t − t²) dt = [3t² − {t³/3}]₀⁶ = 108 − 72 = **36 mm**.

*Speed of something → how much of it*. That's integrating. Differentiating goes the other way.

## Backwards

Differentiating: power down, then − 1. Backwards: **+ 1, then divide by the new power.**

| f(x) | ∫ f(x) dx |
| 6x² | 2x³ + c |
| 5 | 5x + c |
| √x = x^(1/2) | {2/3}x^(3/2) + c |
| {4//x³} = 4x⁻³ | −2x⁻² + c |

First turn roots and fractions into powers. Multiply out products. There's no "product rule" for integrating.

The **c**: 2x³ + 7 has the same derivative as 2x³ − 100. Backwards you can't know. If you're given a point, you can: f ′(x) = 6x² and f(1) = 5: 2 + c = 5, c = 3.

## Why area?

Let A(x) be the area from the left up to x. Go on by a tiny piece h: a narrow strip is added, h wide and f(x) high. So A grows by f(x) × h, and its rate is A′(x) = **f(x)**. The derivative of the area is the curve! So the area is the antiderivative of the curve. Two thousand years of area problems solved in three sentences.

## With limits

::: ∫₁³ (x² − 4x + 5) dx
? [{x³/3} − 2x² + 5x]
At 3: 9 − 18 + 15 = 6
At 1: {1/3} − 2 + 5 = 3{1/3}
= 2{2/3}
:::

*Top minus bottom*, and the bottom one in brackets because of its signs. c disappears: it would be there twice.

## Area and integral aren't the same

y = x² − 4 from 0 to 3. ∫ = 9 − 12 = −3. But an area can't be negative! The curve's *below* the axis up to 2.

- 0 to 2: −5{1/3}
- 2 to 3: + 2{1/3}
- **Area**: 5{1/3} + 2{1/3} = 7{2/3}

First find the zeros, then integrate piece by piece. "Integral" or "area", "displacement" or "distance travelled": read exactly which one's asked for.

## Between two curves

::: y = 6x − x² and y = 2x
? Meet: 4x − x² = 0 → x = 0 and 4
∫₀⁴ (top − bottom) dx = ∫₀⁴ (4x − x²) dx
32 − {64/3}
= 10{2/3}
:::

!fn 0 7 0 12 1 2 6*x-x^2@0:6 2*x@0:6 A,4,8 | Between 0 and 4 the parabola is on top

Whether the axis is somewhere in the middle doesn't matter here. The difference is always the height of the strip.

## Backwards from acceleration

a(t) = 6t − 4, v(0) = 3, s(0) = 0. v = 3t² − 4t + **3**, s = t³ − 2t² + 3t. You need a value for each integration. "Starts from rest": v(0) = 0. "From the origin": s(0) = 0. These little words are the constants.

::: How far in the third second?
? s(3) − s(2) = 18 − 6
= 12 m
:::

"In the third second" is from 2 to 3, not from 0 to 3.

## The average

A car's speed v = 3t² (m/s) over 4 s. The mean isn't (0 + 48) ÷ 2 = 24, but {1/4}∫₀⁴ 3t² dt = {64/4} = **16**. Area ÷ width: that's how high the rectangle with the same area is.

## Estimate first

Before every calculation: a box round it. The area under 6t − t² is inside 6 × 9 = 54 and looks like a good half of it. 36 fits. If you'd got 360 or 3.6, you'd have seen it at once.

## Try these

1. ∫ (8x³ − 6x + 1) dx
2. ∫₀² (3x² + 2) dx
3. The area between y = x² and y = 9
4. f ′(x) = 4x − 1, f(2) = 10. f(x)?

*Answers: 2x⁴ − 3x² + x + c. 12. 36. 2x² − x + 4.*

## For families

On your next electricity bill (or in the app) there's a graph with kW against the time of day. The area below it is the **kWh** that you pay for. Look for the biggest areas together: it's not always the highest peak. A kettle's high and narrow, a heated towel rail low, but it runs all day long.

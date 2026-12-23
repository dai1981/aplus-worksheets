## Backwards

If you know how fast something changes, can you find out how much there is? If you know the speed at each moment, can you find the way? That’s **integration**: the way back from the derivative.

{dy//dx} = 6x². Which y could it have been? 2x³. Or 2x³ + 5. Or 2x³ − 100. A constant vanishes when you differentiate, and nobody can tell afterwards which one it was. That’s why there’s **+ c**: "and something that I can’t know."

::: Now you can
? {dy//dx} = 6x² − 4, and the curve goes through (2, 11). Find y.
y = 2x³ − 4x + c
11 = 16 − 8 + c, so c = 3
= y = 2x³ − 4x + 3
:::

If a point is given, use it. If it isn’t, leave the + c. Forgetting it costs a mark each time, and it’s the cheapest mark in the whole exam.

## The rule, and the one exception

∫xⁿ dx = {xⁿ⁺¹//n + 1} + c. First **add 1**, then **divide by the new number**.

For n = −1 it would be division by 0. So ∫{1//x} dx is something else. (In Year 13 it turns out to be ln x. Nobody would have guessed.)

::: Prepare first
? ∫(3√x − {4//x²}) dx
∫(3x^(1/2) − 4x⁻²) dx
3 ÷ {3/2} = 2, and −4 ÷ (−1) = 4
= 2x^(3/2) + {4//x} + c
:::

::: Brackets away
? ∫(2x − 1)² dx
∫(4x² − 4x + 1) dx
= {4/3}x³ − 2x² + x + c
:::

You can’t integrate a product factor by factor. First multiply out. And to check: *differentiate your answer*. It must be what you started with. In no other topic can you be so sure.

## Why is it an area?

Look at the area A under a curve from the left up to x. Move x a tiny bit further, by h. A narrow strip is added: h wide, and nearly y high. So the area grows by h × y, and its **rate of change is y**.

But that means: the derivative of the area is the curve. So the area is the *integral*. This connection is called the **fundamental theorem of calculus**. Gradients and areas look as if they had nothing to do with each other, and yet they’re each other’s opposite.

## With limits

::: No + c any more
? ∫ from 1 to 4 of (3x² − 6x) dx
[x³ − 3x²]: at 4: 64 − 48 = 16. At 1: 1 − 3 = −2.
16 − (−2)
= 18
:::

Top minus bottom. Put the second one *in brackets*. Minus minus happens here all the time. And the c? It would be there twice, + c − c, and cancel.

## Below the axis

!fn -1 4 -3 5 1 1 x^2-3*x | y = x² − 3x. Between 0 and 3 it’s below the axis.

::: A negative area?
? Find the area between y = x² − 3x and the x-axis.
Roots: 0 and 3
[{1/3}x³ − {3/2}x²] from 0 to 3: 9 − 13.5 = −4.5
= 4.5 square units
:::

The *integral* is −4.5. The *area* is 4.5. If the curve is partly above and partly below, you must do the pieces separately. Otherwise they cancel each other out, like money you’ve earned and money you owe.

::: Both sides
? Find the total area between y = x³ − 4x and the x-axis.
Roots: −2, 0, 2. [{1/4}x⁴ − 2x²]
From −2 to 0: 0 − (4 − 8) = 4. From 0 to 2: −4.
= 8 (the integral from −2 to 2 would be 0!)
:::

Always sketch it first. Always.

## Between a line and a curve

::: Top minus bottom
? The area between y = x + 2 and y = x² − 4
x² − 4 = x + 2 at x = −2 and x = 3
∫(x + 2 − x² + 4) dx = [{1/2}x² + 6x − {1/3}x³]
At 3: 13.5. At −2: 2 − 12 + {8/3} = −{22/3}
13.5 + {22/3}
= {125/6}, about 20.8
:::

Upper minus lower, in *one* integral. Then it doesn’t matter any more where the x-axis is.

**A shortcut** for checking: the area between a parabola with ax² and a line is {a//6} × (distance of the crossing points)³. Here: {1/6} × 5³ = {125/6} ✓.

## The Greeks could nearly do it

Archimedes found the area under a parabola more than 2,200 years ago. He filled it with triangles, then smaller triangles, and again. In 1906 a scholar in Istanbul looked at an old prayer book. Under the prayers there was another text, scraped off by a monk who needed the parchment: a lost work of Archimedes, "The Method". In it he explains how he cut areas into infinitely thin slices. He was *that* close to integration. One wonders what would have happened if the book had not been scraped.

## Speed → distance → what else?

| You know | The integral gives |
| velocity | displacement |
| acceleration | change of velocity |
| litres per minute | litres |
| power in kW | energy in kWh |

Your electricity meter integrates, day and night.

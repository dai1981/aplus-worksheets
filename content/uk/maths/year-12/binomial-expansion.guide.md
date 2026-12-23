## Choosing instead of multiplying

(a + b)⁵ means five brackets. When you multiply out, you take from *each* bracket either an a or a b. How often do you get a³b²? As often as you can choose the 2 brackets that give a b: ⁵C₂ = 10.

That’s the whole theorem. The number in front isn’t magic. It *counts*.

::: How many ways?
? What are ⁷C₂ and ⁷C₅?
{7 × 6//2 × 1} = 21
Choosing 2 to take is the same as choosing 5 to leave.
= Both 21
:::

So the rows of Pascal’s triangle are symmetrical. And why is each number the sum of the two above it? Take a group of 8 people. Either Anna is in it, or she isn’t. ⁷C₂ + ⁷C₃ = ⁸C₃: 21 + 35 = 56 ✓.

(The Chinese mathematician Yang Hui drew the triangle 400 years before Pascal, and he said himself that he had it from Jia Xian. In Iran it has Omar Khayyam’s name.)

## A table for safety

For (2 − 3x)⁴ don’t try to do it all in your head. Make three rows.

| Coefficient | 1 | 4 | 6 | 4 | 1 |
| Powers of 2 | 16 | 8 | 4 | 2 | 1 |
| Powers of (−3x) | 1 | −3x | 9x² | −27x³ | 81x⁴ |
| Multiply down | 16 | −96x | 216x² | −216x³ | 81x⁴ |

(2 − 3x)⁴ = 16 − 96x + 216x² − 216x³ + 81x⁴

**Test:** x = 1: (−1)⁴ = 1, and 16 − 96 + 216 − 216 + 81 = 1 ✓. The best check there is.

With a minus in the bracket the signs change every time. If they don’t, you’ve lost one.

## Only one term

::: Straight to it
? Find the coefficient of x³ in (3 + 2x)⁷.
⁷C₃ × 3⁴ × (2x)³
35 × 81 × 8
= 22,680
:::

The powers of 3 and of 2x together have to make 7. Check this before you press any buttons.

::: Independent of x
? Find the constant term in (x² + {2//x})⁶.
x²ʳ × x⁻⁽⁶⁻ʳ⁾: 2r − (6 − r) = 0, so r = 2
⁶C₂ × (x²)² × ({2//x})⁴ = 15 × 16
= 240
:::

::: An unknown
? In (1 + kx)⁸ the coefficient of x² is 252. Find the possible values of k.
⁸C₂k² = 28k² = 252
k² = 9
= k = 3 or k = −3
:::

Two answers! Unless the question says that k is positive.

## Two brackets at once

::: Pick the pairs
? Find the coefficient of x² in (1 − 4x)(1 + 2x)⁵.
(1 + 2x)⁵ = 1 + 10x + 40x² + …
1 × 40x² and −4x × 10x
40 − 40
= 0
:::

You don’t need to write down the whole product. Ask only: which pairs make x²?

## Estimates

::: By hand
? Work out 1.02⁸ to 4 decimal places without a calculator.
(1 + 0.02)⁸ = 1 + 8 × 0.02 + 28 × 0.0004 + 56 × 0.000008 + …
1 + 0.16 + 0.0112 + 0.000448 + 0.0000112
= 1.1717
:::

Because 0.02 is small, its powers vanish very quickly. Three or four terms are enough. That’s how your calculator’s grandparents worked.

::: What’s x?
? Use the expansion of (2 − 3x)⁴ to estimate 1.97⁴.
2 − 3x = 1.97, so x = 0.01
16 − 0.96 + 0.0216 − 0.000216
= 15.0614
:::

## What does ⁿCᵣ look like with letters?

ⁿC₂ = {n(n − 1)//2}. ⁿC₃ = {n(n − 1)(n − 2)//6}. You’ll need this if n is unknown.

::: Find n
? In (1 + x)ⁿ the coefficients of x² and x³ are equal. What’s n?
{n(n − 1)//2} = {n(n − 1)(n − 2)//6}
1 = {n − 2//3}
= 5
:::

And yes: 1, 5, 10, 10, 5, 1.

## Two small surprises

- Put x = 1 into (1 + x)ⁿ: the numbers in row n add up to **2ⁿ**. That’s the number of all possible choices.
- 11¹ = 11, 11² = 121, 11³ = 1,331, 11⁴ = 14,641. Pascal’s rows! Because 11 = 10 + 1. In 11⁵ the 10 has to be carried, so it looks different.

## It doesn’t end here

In Year 13 the power may also be negative or a fraction: (1 + x)^(1/2). Then the row never ends. Isaac Newton found that at 22, when Cambridge was closed because of the plague and he had to go home. He was so pleased with it that he worked out a logarithm to over fifty decimal places, "ashamed to tell" how many. Use your lockdowns wisely.

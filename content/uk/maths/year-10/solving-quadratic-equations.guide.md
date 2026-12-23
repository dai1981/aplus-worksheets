## Four tools in the box

1. **Square root**, if there’s no x-term: 3x² = 48.
2. **Factorise**, if it works with whole numbers.
3. **Complete the square.**
4. **The formula.** It always works, but it isn’t always the fastest.

Try them in that order. Don’t take a hammer when your finger is enough.

::: Which one?
? a) x² − 49 = 0 b) x² + 9x + 20 = 0 c) x² + 9x + 21 = 0 d) (x − 4)² = 10
= a) root: ±7. b) factorise: −4, −5. c) formula. d) root: 4 ± √10
:::

## Completing the square, with a real square

x² + 10x = 39. The mathematician al-Khwarizmi wrote about exactly this equation in Baghdad 1,200 years ago. He didn’t use letters. He drew.

!draw 430 190 ; r 30 15 100 100 H+G ; r 130 15 50 100 F+O ; r 30 115 100 50 F+O ; r 130 115 50 50 W+R ; t 80 72 "x²" 20 ; t 155 72 "5x" 18 ; t 80 146 "5x" 18 ; t 155 146 "25" 18 R ; t 310 70 "x² + 10x = 39" 16 ; t 310 100 "+ 25 on both sides" 16 R ; t 310 130 "(x + 5)² = 64" 16 G | The corner is missing. If you add it, you have a complete square.

So x + 5 = 8, and x = 3. (The second solution, −13, didn’t interest him. A side can’t be negative.)

::: By yourself
? x² − 6x − 5 = 0
x² − 6x = 5
Half of −6 is −3. Squared: 9.
(x − 3)² = 14
= x = 3 ± √14
:::

If the question says "in the form p ± √q", this is the way.

## The formula comes from it

Do the same with ax² + bx + c = 0, with letters instead of numbers.

::: Where it comes from
? ax² + bx + c = 0
Divide by a: x² + {b//a}x = −{c//a}
Half of {b//a}, squared: {b²//4a²}. Add it.
(x + {b//2a})² = {b² − 4ac//4a²}
Take the root: x + {b//2a} = ±{√(b² − 4ac)//2a}
= x = {−b ± √(b² − 4ac)//2a}
:::

You don’t need to be able to write that down in the exam. But it’s good to know that nobody pulled it out of a hat.

## Put the numbers in without a mistake

::: Write it out
? 3x² − 7x − 2 = 0, to 2 decimal places
a = 3, b = −7, c = −2
−b = 7. b² = 49 (positive!). −4ac = −4 × 3 × (−2) = +24
x = {7 ± √73//6}
= x = 2.59 or x = −0.26
:::

Three traps:

- **−b**: if b is −7, it’s +7.
- **b²**: always positive. In the calculator write (−7)².
- **The whole top** is divided. Not just the root!

::: Not yet zero
? 2x² = 5 − 8x
2x² + 8x − 5 = 0. So a = 2, b = 8, c = −5.
x = {−8 ± √104//4}
= x = 0.55 or x = −4.55
:::

## What’s under the root?

b² − 4ac is called the **discriminant**. It tells you what will happen before you finish.

| b² − 4ac | Solutions |
| positive | two |
| 0 | one |
| negative | none |
| a square number | two, and you could have factorised |

::: Quick
? How many solutions has 5x² − 4x + 1 = 0?
16 − 20 = −4
= None
:::

::: With k
? x² + kx + 36 = 0 has only one solution. What is k?
k² − 144 = 0
= k = 12 or k = −12
:::

## When a isn’t 1

::: Factorise 6x² + 7x − 3
? a × c = −18. Which pair makes −18 and adds up to 7?
9 and −2.
6x² + 9x − 2x − 3
3x(2x + 3) − 1(2x + 3)
(3x − 1)(2x + 3) = 0
= x = {1/3} or x = −{3/2}
:::

If the two brackets aren’t the same in the middle, you’ve got a sign wrong.

## Check without a calculator

For x² + bx + c = 0 the two solutions add up to **−b**, and multiplied they make **c**. Take x² − 6x − 5: 3 + √14 and 3 − √14. The sum: 6 ✓. The product: 9 − 14 = −5 ✓.

With a in front: the sum is −{b//a}, and the product {c//a}.

## A duel in Bologna

After quadratics people wanted a formula for x³. In the 16th century Italian mathematicians fought about it in public, with money and jobs for the winner. Niccolò Tartaglia ("the stutterer") had found it. He told it to Gerolamo Cardano, as a poem, under an oath of secrecy. Cardano published it anyway. There’s one for x⁴ too. For x⁵ people looked for 250 years, until the young Norwegian Niels Henrik Abel proved in 1824 that there *can’t* be one.

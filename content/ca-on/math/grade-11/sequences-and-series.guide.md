## A seven-year-old and the number 5050

The story goes that a teacher wanted some peace and quiet and had his class add up 1 + 2 + 3 + ... + 100. A minute later little Carl Friedrich Gauss put his slate on the desk. How?

He wrote the row once forward and once backward: 1 + 100, 2 + 99, 3 + 98... each pair is 101. A hundred pairs, but everything counted twice: 100 × 101 ÷ 2 = 5050.

## Two families

| | Arithmetic | Geometric |
| Rule | add d | multiply by r |
| Example | 5, 8, 11, 14 | 5, 10, 20, 40 |
| nth term | tₙ = a + (n − 1)d | tₙ = a × r^(n − 1) |
| Sum | Sₙ = {n/2}(a + tₙ) | Sₙ = {a(rⁿ − 1)//r − 1} |

A **sequence** is a list. A **series** is what you get when you put plus signs in between.

Why n − 1? To get to the 10th fence post, you walk past only 9 gaps.

::: A far-off term
? 7, 11, 15, ... What's the 50th term?
7 + 49 × 4
= 203
:::

## Gauss for everyone

::: The theatre
? 20 seats in the first row, 2 more in each row after, 25 rows.
Last row: 20 + 24 × 2 = 68
{25/2} × (20 + 68)
= 1100 seats
:::

"Number of terms × average of first and last." You don't need more than that. If you don't know n, find it first: 7 + (n − 1) × 4 = 203 gives n = 50.

## The trick for the geometric sum

S = 3 + 6 + 12 + 24 + 48. Write *double* below it: 2S = 6 + 12 + 24 + 48 + 96. Subtract. Everything in the middle disappears! S = 96 − 3 = 93.

With letters: rS − S = arⁿ − a, so S(r − 1) = a(rⁿ − 1). There's your formula, and you know where it comes from.

::: Six terms
? 5, 15, 45, ... six terms
{5(3⁶ − 1)//3 − 1} = {5 × 728//2}
= 1820
:::

## Forever, and still finite

Eat half a cake, then half of what's left, and half of that... {1/2} + {1/4} + {1/8} + ... You'll never eat more than one cake, and you get as close to it as you like. The sum is 1.

!draw 480 190 ; r 60 20 180 150 #dbefe2+#006633 0 ; r 240 20 180 75 #fdf0dd+#d98a1f 0 ; r 240 95 90 75 #dbefe2+#006633 0 ; r 330 95 90 37 #fdf0dd+#d98a1f 0 ; r 330 132 45 38 #dbefe2+#006633 0 ; r 375 132 45 38 #ffffff+#2b2b2b 0 ; t 150 105 "1/2" 26 #006633 ; t 330 66 "1/4" 22 #2b2b2b ; t 285 140 "1/8" 20 #006633 ; t 375 121 "1/16" 16 #2b2b2b ; t 352 157 "1/32" 13 #006633 | One cake. What's left is always as big as the last piece, and it shrinks to nothing.

If r lies between −1 and 1: S = {a//1 − r}. Otherwise there's no sum. (That's extra in Grade 11. In MCR3U you add up a *finite* number of terms.)

0.777... = 0.7 + 0.07 + 0.007 + ... = {0.7//1 − 0.1} = {7/9}. There you have repeating decimals as fractions.

## The sigma sign

Σ only means "add up." Below it stands where k starts, above it where it stops. Σ (2k + 1) from k = 1 to 4: 3 + 5 + 7 + 9 = 24.

## Step by step

A **recursive** rule tells you how to get from one term to the next: t₁ = 1, t₂ = 1, tₙ = tₙ₋₁ + tₙ₋₂. That's Fibonacci: 1, 1, 2, 3, 5, 8, 13... Count the spirals on a pine cone, once clockwise, once counterclockwise. It's nearly always two neighbours from this list. Try a pineapple or a sunflower as well!

::: Saving
? $100 at the end of each month at 0.5% a month, 12 months
Geometric, a = 100, r = 1.005, n = 12
{100(1.005¹² − 1)//0.005}
= about $1233.56
:::

This is called an **annuity**, and it's exactly how pensions and mortgages are calculated.

## For the course

The strand is called "Discrete Functions": sequences are functions, but only for n = 1, 2, 3... So plot *dots*, don't connect them. Recursion, Pascal's triangle and annuities belong to it as well. The first question is always the same: "Is something added or multiplied?" And the second one: "Do they want a *term* or a *sum*?"

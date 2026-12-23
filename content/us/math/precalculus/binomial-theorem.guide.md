## Choose from every pair of parentheses

(x + y)^3 means (x + y)(x + y)(x + y). To multiply this out, you take one letter from each pair, in every possible way. How do you get xxy? The y must come from the first pair, or the second, or the third. That is three ways, so the term is 3x^2y.

So the numbers in front do not fall from the sky. They answer a counting question: **from which of the n parentheses do the y's come?** For (x + y)^7 and the term x^4y^3, you choose 3 of the 7: ₇C₃ = 35.

That is the entire theorem. Everything else is careful writing.

## How to calculate ₙCₖ in the head

::: Short, not long
? Find ₈C₃.
Start at 8 and take 3 factors: 8 × 7 × 6 = 336.
Divide by 3 × 2 × 1 = 6.
= 56
:::

You never need the whole 8!. And ₈C₅ is the same number: whoever chooses 5 also chooses the 3 that stay behind. So always take the smaller one. ₁₀₀C₉₈ is ₁₀₀C₂ = 100 × 99 ÷ 2 = 4,950.

Also, ₙC₀ = 1 and ₙCₙ = 1. There is one way to choose nothing, and one way to choose everything.

## Three parts of a term

Each term has three factors: the number, a power of the first part, and a power of the second part.

::: With numbers and a minus
? Expand (2x − 3)^4.
Numbers: 1, 4, 6, 4, 1.
Powers of 2x: 16x^4, 8x^3, 4x^2, 2x, 1.
Powers of −3: 1, −3, 9, −27, 81.
Multiply the columns: 16x^4, 4 × 8x^3 × (−3), 6 × 4x^2 × 9, 4 × 2x × (−27), 81.
= 16x^4 − 96x^3 + 216x^2 − 216x + 81
:::

Write the three lines below each other as a small table. Then nothing can get lost. If you do it all in one line, you will sooner or later forget to raise the 2 to its power.

A quick check: put x = 1 into both sides. (2 − 3)^4 = 1, and 16 − 96 + 216 − 216 + 81 = 1.

This works for all of them, by the way: the sum of all coefficients is what you get for x = 1.

## Only one term, please

Nobody wants to expand (x + 2)^(12) just to find one number.

::: Straight to the goal
? Find the coefficient of x^9 in (x + 2)^(12).
x^9 needs nine x's, so three 2's.
₁₂C₃ = 220, and 2^3 = 8.
220 × 8.
= 1,760
:::

::: A little hidden
? Which term of (x^2 + {1/x})^9 has no x?
Take the second part k times, and the first part 9 − k times.
The exponent of x is 2(9 − k) − k = 18 − 3k.
18 − 3k = 0, so k = 6.
₉C₆ = ₉C₃ = 84.
= 84
:::

A warning about counting: the **fourth** term has k = 3, because the first one has k = 0. Read whether the question asks for "the fourth term" or for "the term with x^4".

## Patterns in the triangle

| Row | Numbers | Sum |
| 0 | 1 | 1 |
| 1 | 1  1 | 2 |
| 2 | 1  2  1 | 4 |
| 3 | 1  3  3  1 | 8 |
| 4 | 1  4  6  4  1 | 16 |
| 5 | 1  5  10  10  5  1 | 32 |

The sums double. Why? Put x = 1 and y = 1 into (x + y)^n, and you get 2^n. There is also another reason: for a pizza with 5 possible toppings, you can say yes or no to each one. 2^5 = 32 pizzas. Or count them by the number of toppings: 1 without, 5 with one, 10 with two, … The row of the triangle.

And why is each number the sum of the two above it? Choose 3 people out of 6. Look at one of them, say Mia. Either she is in the group (then choose 2 of the other 5), or she is not (then choose 3 of the other 5). So ₆C₃ = ₅C₂ + ₅C₃ = 10 + 10 = 20.

## Quick powers in the head

What is 1.02^5? Think of (1 + 0.02)^5.

::: Only the first terms matter
? Estimate 1.02^5.
1 + 5 × 0.02 + 10 × 0.0004 + …
1 + 0.1 + 0.004.
= about 1.104
:::

The exact value is 1.10408. The next terms are so small that nobody notices them. That is why 2 percent interest for five years is "a bit more than 10 percent". The bit more is the interest on the interest.

For numbers below 1, use a minus: 0.98^5 = 1 − 0.1 + 0.004 − … = 0.904.

## Heads and tails

Toss a coin 5 times. How likely are exactly 2 heads? The two heads can be in ₅C₂ = 10 different places, and there are 2^5 = 32 results. So {10/32} = {5/16}. The entire distribution, from 0 to 5 heads, is the row 1, 5, 10, 10, 5, 1. If you draw it as bars, you see a small bell. The more coins you toss, the smoother it becomes. So Pascal's triangle, this chapter, and the normal distribution are all looking at the same thing.

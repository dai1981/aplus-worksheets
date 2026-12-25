## What comes next, and why?

2, 4, 8 … Many people say 16. But 14 is possible too, if you add 2, 4, 6. Three numbers never decide a sequence. The **rule** decides it. So in this chapter always say the rule first and the next number second.

## Two ways to give a rule

**Explicit:** straight to the term you want. t_n = 3n + 2 gives t_(100) = 302 at once.

**Recursive:** from one term to the next. t_1 = 5, and each term is 3 more than the one before. To reach t_(100) this way you walk 99 steps.

Both describe 5, 8, 11, 14 … A recursive rule without its first term is useless: "add 3" also fits 1, 4, 7.

The most famous recursive sequence is Virahāṅka’s: 1, 2, 3, 5, 8, 13, where each term is the sum of the two before it. He met it while counting the rhythms of poetry, centuries before Fibonacci.

## AP: add the same number

In an arithmetic progression the difference d stays the same.

!fn 0 7 0 34 1 5 ~4*x+1 A,1,5 B,2,9 C,3,13 D,4,17 E,5,21 F,6,25 | 5, 9, 13, 17 … : the points of an AP lie on a straight line.

Why is the nth term a + (n − 1)d and not a + nd? Count fence posts. Between 5 posts there are 4 gaps. To reach the 5th term you add d four times.

::: The 20th term
? 5, 9, 13, …
a = 5, d = 4, and there are 19 gaps
5 + 19 × 4 = 5 + 76
= 81
:::

::: Is 150 in the sequence?
? 5, 9, 13, …
5 + (n − 1) × 4 = 150
(n − 1) × 4 = 145, and 145 is not divisible by 4
= No
:::

## GP: multiply by the same number

In a geometric progression the ratio r stays the same: 3, 6, 12, 24. The nth term is a × r^(n − 1), again with n − 1 steps.

::: The 6th term
? 3, 6, 12, …
r = 2, five steps
3 × 2^5 = 3 × 32
= 96
:::

| Test | AP | GP |
| Compare neighbours by | subtracting | dividing |
| 7, 14, 21, 28 | difference 7 | ratios 2, 1.5, … |
| 7, 14, 28, 56 | differences 7, 14, … | ratio 2 |

Both lines begin with 7, 14. Test **three** neighbours before you decide.

If r is between 0 and 1 the terms shrink: 80, 40, 20, 10. They come closer and closer to 0 and never reach it.

## Adding 1 to n

Write the numbers from 1 to 64 forwards, and below them backwards. Each column adds up to 65, and there are 64 columns. That is twice the sum, so

1 + 2 + … + n = {n(n + 1)//2}

For n = 64: 64 × 65 ÷ 2 = 2080. In a picture: two equal staircases fit together into a rectangle.

!array 5 6 | Copy the 30 dots. Colour 1 in the first row, 2 in the second, up to 5 in the last. The rest is the same staircase upside down, so each is 15.

::: Cans in a shop
? 1 can at the top, 19 in the bottom row
19 × 20 ÷ 2
= 190 cans
:::

## Squares hide in odd numbers

1 = 1, 1 + 3 = 4, 1 + 3 + 5 = 9, 1 + 3 + 5 + 7 = 16. The sum of the first n odd numbers is n^2. Draw it: each odd number is an L that you put round the square before.

## The Tower of Hanoi

To move 3 discs you first move 2, then the large one, then the 2 again. So the moves follow *double and add 1*: 1, 3, 7, 15, 31. The explicit rule is 2^n − 1. For 10 discs you need 1,023 moves. Recursive thinking solves the puzzle, the explicit rule tells you whether you have the time.

## Errors to avoid

- 5 + 20 × 4 = 85 for the 20th term. One gap too many. <!--wrong-->
- d taken as "first minus second". For 20, 17, 14 the difference is −3.
- 3 × 2^5 worked out as 6^5. The power belongs only to the 2.

## Something to discuss at home

Would you rather have ₹1,000 every day for 20 days, or ₹1 today, ₹2 tomorrow, ₹4 the day after, always doubling, for 20 days? Let everybody vote before you calculate. The first gives ₹20,000. The second gives 2^20 − 1, more than ₹10,00,000.

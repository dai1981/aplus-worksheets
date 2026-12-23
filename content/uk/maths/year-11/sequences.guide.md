## Which family?

Always begin with the **differences**. They give everything away.

| Sequence | Differences | Family |
| 7, 11, 15, 19 | 4, 4, 4 | arithmetic (linear) |
| 3, 6, 11, 18 | 3, 5, 7, and then 2, 2 | quadratic |
| 5, 10, 20, 40 | 5, 10, 20 (the same again!) | geometric |
| 2, 3, 5, 8, 13 | 1, 2, 3, 5 | Fibonacci type |

## Quadratic: three layers

n² + bn + c, or with a number in front. Work from the bottom up.

::: Peel it off
? 4, 13, 26, 43, 64 … Find the nth term.
Differences: 9, 13, 17, 21. Second differences: 4, 4, 4.
Half of 4: it begins with **2n²**.
2n² is 2, 8, 18, 32, 50. Take it away: 2, 5, 8, 11, 14.
That’s 3n − 1.
= 2n² + 3n − 1
:::

Why *half*? Take n² itself: 1, 4, 9, 16. Differences: 3, 5, 7. Second: 2, 2. So one n² makes a 2, and a 4 needs two of them.

Check with n = 5: 50 + 15 − 1 = 64 ✓. Never test with n = 1 only. That fits far too easily.

::: Does 200 belong to it?
? The nth term is n² + 4n. Is 200 a term?
n² + 4n = 200. (n + 2)² = 204. Not a square number.
= No
:::

## Geometric

Each term is the one before, times the **common ratio r**. The nth term: **a × rⁿ⁻¹**.

Why n − 1? For the first term you haven’t multiplied yet. For the 10th you’ve multiplied nine times.

::: With a gap
? The 2nd term is 6 and the 5th is 162. Find the first term and the ratio.
From the 2nd to the 5th: three steps. 162 ÷ 6 = 27 = r³
r = 3
= First term 2: 2, 6, 18, 54, 162
:::

::: With surds
? The first terms are 1, √5, 5 … What’s the 8th?
r = √5. (√5)⁷ = 125√5
= 125√5
:::

The new GCSE really likes this one: each step × √5, two steps × 5.

::: With letters
? x, x + 4, x + 12 are the first three terms of a geometric sequence. Find x.
The ratio is the same: {x + 4//x} = {x + 12//x + 4}
(x + 4)² = x(x + 12)
x² + 8x + 16 = x² + 12x
= x = 4: 4, 8, 16
:::

## Fibonacci with letters

::: Add the last two
? A Fibonacci-type sequence begins a, b. Its 6th term is 31, and its 3rd term is 7. Find a and b.
a, b, a + b, a + 2b, 2a + 3b, 3a + 5b
a + b = 7 and 3a + 5b = 31
3a + 3b = 21, so 2b = 10
= a = 2, b = 5
:::

Check: 2, 5, 7, 12, 19, 31 ✓.

## Term to term, or position to term?

- **uₙ₊₁ = 3uₙ − 2, u₁ = 2**: from one to the next. For the 50th you need all 49 before it.
- **uₙ = 5n + 2**: directly. For the 50th put in 50.

::: Step by step
? u₁ = 2 and uₙ₊₁ = 3uₙ − 2. Find u₄.
4, 10, 28
= 28
:::

## Patterns with squares

::: Draw it
? A staircase is built of squares. With 1, 2, 3, 4 steps it needs 1, 3, 6, 10 squares. How many with n steps?
Second difference 1, so {1/2}n².
{1/2}, 2, 4{1/2} taken from 1, 3, 6 leaves {1/2}, 1, 1{1/2}
= {1/2}n² + {1/2}n = {n(n + 1)//2}
:::

Try to *see* it, too. Put two of the staircases together, and you get a rectangle of n by n + 1. Half of it is one staircase.

## A sequence that everybody guesses wrong

Mark points on a circle, and join each to each. How many regions are there?

| Points | 1 | 2 | 3 | 4 | 5 | 6 |
| Regions | 1 | 2 | 4 | 8 | 16 | ? |

32? **31!** Try it with a really big circle. The differences are 1, 2, 4, 8, 15. So it only *looked* like doubling. A few terms never prove a rule. If you’ve found a formula, somebody still has to explain where it comes from.

## The bouncing ball

A ball falls from 2 m and always bounces up to {3/4} of its height: 1.5, 1.125, 0.84 … It never quite stops. And yet the whole distance has an end. Geometric sequences that shrink have a *finite* sum. {1/2} + {1/4} + {1/8} + … never gets beyond 1. Take a sheet of paper, tear it in half, and put one half down. Tear the rest in half again. However long you go on, there’s never more on the table than one sheet. At A level you’ll find a formula for it.

## Mistakes

- "n + 4" for 7, 11, 15. The *difference* stands in front of n: 4n + 3.
- The whole second difference in front of n².
- 2 × 3ⁿ⁻¹ typed as 6ⁿ⁻¹. Power first!
- Stopping at "the next term" when they’ve asked for the *nth*.

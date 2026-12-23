## "It always worked so far"

Take the formula n² + n + 41. With n = 0 you get 41, a prime number. n = 1: 43. n = 2: 47. Then 53, 61, 71 … all primes. You can go on to n = 39, forty times in a row, and it’s a prime every time. Who wouldn’t believe it?

n = 40: 1,681 = 41 × 41. Not a prime.

Forty examples prove **nothing**. One counterexample proves everything. That’s why mathematicians want a proof: something that’s true for *all* numbers, even for those that nobody has ever tried.

## Your building blocks

| In words | In algebra (n is an integer) |
| even | 2n |
| odd | 2n + 1 or 2n − 1 |
| two *different* odd numbers | 2m + 1 and 2n + 1 |
| three consecutive numbers | n, n + 1, n + 2 (or n − 1, n, n + 1) |
| two consecutive odd numbers | 2n − 1 and 2n + 1 |
| a multiple of 7 | 7n |
| a square number | n² |

Pick the one that makes the least work. With n − 1, n, n + 1 the ones often cancel each other out.

## Work towards the last line

Before you begin, ask: what does the *end* have to look like?

- "is even" → 2( … )
- "is odd" → 2( … ) + 1
- "is a multiple of 8" → 8( … )
- "is a square" → ( … )²

::: Two odd numbers
? Prove that the product of any two odd numbers is odd.
(2m + 1)(2n + 1) = 4mn + 2m + 2n + 1
= 2(2mn + m + n) + 1
= Twice an integer, plus 1. So it’s odd. ∎
:::

The last sentence is worth a mark. Without it you’ve just multiplied out some brackets.

::: Squares of consecutive numbers
? Prove that the difference between the squares of two consecutive integers is their sum.
(n + 1)² − n² = 2n + 1
Their sum: n + (n + 1) = 2n + 1
= They are equal. ∎
:::

So 51² − 50² is simply 101. You can use that in your head!

::: Always positive
? Prove that x² − 8x + 19 is positive for every x.
(x − 4)² + 3
A square is never negative, so it’s at least 0 + 3.
= Always 3 or more. ∎
:::

## Harder: a multiple of 8

::: Two odd squares
? Prove that the difference between the squares of two consecutive odd numbers is a multiple of 8.
(2n + 1)² − (2n − 1)²
4n² + 4n + 1 − 4n² + 4n − 1
= 8n. ∎
:::

Did you notice "+4n" in the second bracket? The minus sign changes *all* the signs behind it.

## Consecutive numbers

Of two consecutive numbers one is always even. So n(n + 1) is **always even**. A small fact, but a very useful one.

::: Use it
? Prove that n² + n + 6 is even for every integer n.
n(n + 1) + 6
n(n + 1) is even, and 6 is even.
= Even + even is even. ∎
:::

And of *three* consecutive numbers one is a multiple of 3. So n³ − n = (n − 1)n(n + 1) is always a multiple of 6. Try it with 10: 990 = 6 × 165 ✓.

## Digits

::: Turned round
? Take a two-digit number, turn its digits round, and add the two numbers. Prove that the answer is a multiple of 11.
First number: 10a + b. The other: 10b + a.
Together: 11a + 11b
= 11(a + b). ∎
:::

The most important thing here is the first line. "ab" would mean a × b, and not the number with these digits.

::: Why does the rule for 3 work?
? Prove that a three-digit number is a multiple of 3 if the sum of its digits is.
100a + 10b + c = 99a + 9b + (a + b + c)
99a + 9b = 3(33a + 3b)
= If a + b + c is a multiple of 3, everything is. ∎
:::

You’ve known this rule since primary school. Now you know *why*.

## Showing that it’s false

One example is enough. Look in the usual hiding places: **0, 1, 2, negative numbers, fractions**.

- "x² is always larger than x": x = {1/2} gives {1/4}. False.
- "All primes are odd": 2.
- "If a > b, then a² > b²": 1 > −5, but 1 < 25.

## What isn’t a proof

- "I tried 1 to 10."
- "It’s obvious."
- Starting with the thing that you want to prove, and ending with 0 = 0.

In an identity, take *one* side and change it until it looks like the other. Don’t move things across the equals sign.

## 358 years

In about 1637 Pierre de Fermat wrote into the margin of a book that aⁿ + bⁿ = cⁿ has no solution in whole numbers for any n above 2. He had a wonderful proof, he said, but the margin was too small. Nobody could find it. A ten-year-old boy from Cambridge called Andrew Wiles read about it in his local library, and it never let him go. In 1994, after seven years of secret work and one terrible mistake that took another year to put right, he had it. His proof has more than 100 pages. He started with a problem that he could understand at the age of ten. You can, too.

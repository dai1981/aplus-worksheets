## A letter as an instruction

Σ means "add up". Below stands where k starts, above where it stops, and behind it what you calculate each time.

::: Evaluate Σ (−2k + 1) from k = 3 to k = 8
? Write the first three terms. Then you see the type.
−5; −7; −9: arithmetic, d = −2
number of terms: 8 − 3 + 1 = 6
last term: −15
{6/2} × (−5 + (−15))
= −60
:::

**Number of terms = top − bottom + 1.** From 3 to 8 there are six numbers and not five. This +1 decides about the whole question.

## Is it arithmetic or geometric?

k in a linear expression → arithmetic. k in the exponent → geometric. Σ 3 × 2^(k − 1) has a = 3, r = 2 for k from 1. If k begins at 0 or 2, a changes, r does not.

## Writing with Σ

5 + 9 + 13 + … + 81: Tₖ = 4k + 1, last one 4k + 1 = 81, k = 20. So Σ (4k + 1) from 1 to 20. Other answers may be right too, for example starting from 0 with 4k + 5.

## Can an infinite sum be finite?

Walk 1 m, then half of it, then half of that. You never go further than 2 m. If **−1 < r < 1**, the terms shrink so fast that the sum has a limit:

S∞ = {a//1 − r}

*9 + 6 + 4 + …* r = {2/3}, S∞ = 9 ÷ {1/3} = 27.

If r = 2 the formula also gives a number (−9), but it is nonsense. So first write "−1 < r < 1, therefore it converges". That is a mark.

## For which x does it converge?

r = {x + 2//3}. −1 < {x + 2//3} < 1 → −3 < x + 2 < 3 → −5 < x < 1. If r = 0 or a = 0 must be excluded, the question usually says so.

## Recurring decimals

0,888… is {8/10} + {8/100} + … with a = {8/10}, r = {1/10}: S∞ = {8/9}. And 0,999…? a = {9/10}: S∞ = 1. Exactly 1.

## Difference between S∞ and Sₙ

*From which n on is S∞ − Sₙ < 0,001?* S∞ − Sₙ = {arⁿ//1 − r}. An inequality with n in the exponent: logs, and the sign turns when you divide by the negative log of a fraction.

## The bouncing ball

Drop a ball from 1,5 m next to a wall with a tape measure and film it. Read off the heights of five bounces. Divide neighbours. Is the ratio r nearly constant? Calculate the total distance until it rests: 1,5 + 2 × (h₁ + h₂ + …) with S∞. Why the 2, and why not for the first way? Compare a soccer ball, a tennis ball, and a ball that has lain in the sun. Then the philosophical part: the ball makes infinitely many bounces in the model and still comes to rest after a few seconds. How can that be? The times are a geometric series as well. Find its ratio (the root of r).

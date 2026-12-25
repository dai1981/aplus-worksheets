## Would you rather …?

Two offers for a 30-day job:

- **A**: $1000 every day.
- **B**: 1 cent on the first day, 2 cents on the second, 4 on the third, always double.

A: $30 000. B: after ten days you've got $10.23. Embarrassing. After 20: $10 485.75. After 30: **$10 737 418.23**. The sum of 1 + 2 + 4 + … + 2²⁹ is always 1 less than the next one, 2³⁰ − 1.

*Adding* and *multiplying*: those are the two worlds of this unit.

## Which world?

| | Arithmetic | Geometric |
| next one | + d | × r |
| test | the differences are the same | the quotients are the same |
| nth term | a + (n − 1)d | a × r^(n−1) |
| example | rows of seats, weekly pocket money rise | interest, bounces, half-lives |

(n − 1), because to the first one you've not added anything yet. Fence posts and gaps.

## Adding up, arithmetic

Write the sum forwards and below it backwards. 5 + 8 + 11 + 14 and 14 + 11 + 8 + 5. Each pair makes 19. Four pairs, halved: 38. In general:

**Sₙ = {n/2}(first + last) = {n/2}(2a + (n − 1)d)**

::: A grandstand
? 18 seats in the front row, always 4 more, 25 rows
Last one: 18 + 24 × 4 = 114
{25/2} × (18 + 114)
= 1650 seats
:::

## Adding up, geometric

S = a + ar + ar² + …; multiply it by r and subtract: almost everything cancels.

**Sₙ = {a(1 − rⁿ)//1 − r}**

::: Saving
? $50 at the beginning of every month for 2 years, 0.4% interest a month
The first $50 earn 24 times, the last once: a = 50 × 1.004, r = 1.004, n = 24
50.2 × (1.004²⁴ − 1) ÷ 0.004
= $1261.84 (paid in: $1200)
:::

Count the terms carefully. From 1.004¹ to 1.004²⁴ there are 24.

## Never-ending and still finite

Walk halfway to the wall. Then half of the rest. And so on. {1/2} + {1/4} + {1/8} + … = 1. You do reach the wall, although there are infinitely many steps.

It works if |r| < 1, because then rⁿ gets as small as you like: **S∞ = {a//1 − r}**.

::: 0.272727… as a fraction
? 0.27 + 0.0027 + … → a = 0.27, r = 0.01
0.27 ÷ 0.99
= {27/99} = {3/11}
:::

::: A ball
? It falls from 2 m and always comes back to 60%.
Down 2, then up and down: 2 × 1.2 + 2 × 0.72 + …
2 + 2.4 ÷ (1 − 0.6) = 2 + 6
= 8 m altogether
:::

Every bounce counts twice, only the first fall doesn't. That's the trap.

## Find the unknown

*The 3rd term is 18, the 6th one 486. Geometric.* ar² = 18, ar⁵ = 486. Divide: r³ = 27, r = 3, a = 2. **Divide** for geometric, **subtract** for arithmetic.

*From which term on is 3 × 1.2^(n−1) bigger than 1000?* 1.2^(n−1) > 333.3 → n − 1 > log 333.3 ÷ log 1.2 = 31.9 → **n = 33**. Test 32 and 33 as proof.

## Mixing both: a mortgage

$300 000 at 0.5% a month, and you pay $2000 each month. New balance = old × 1.005 − 2000. After 1 month $299 500, after 2 months $298 997.50. In the first month, of the $2000 you've paid only **$500** are your own money coming off the loan, and $1500 are interest. The balance after n months: 300 000 × 1.005ⁿ − 400 000(1.005ⁿ − 1). It gets to 0 after 278 months, 23 years.

With $2200? After 230 months. $200 more a month saves you 4 years, and about $50 000.

## Σ

Σ from k = 1 to 5 of (3k − 1): put in 1, 2, 3, 4, 5 and add. 2 + 5 + 8 + 11 + 14 = 40. It's nothing more than a short way of writing "add up". From k = 3 to 10 there are **8** terms, not 7.

## Try these

1. 7, 11, 15, …: the 40th term and the sum of the first 40
2. 6, 12, 24, …: the sum of the first 10
3. 18 + 6 + 2 + … for ever
4. Sₙ = 440 with a = 5, d = 2. n?

*Answers: 163, 3400. 6138. 27. n² + 4n = 440: n = 19.07, so there isn't one.*

## For families

If there's a mortgage at home, let your student calculate it: balance, rate, repayment. How long will it still take? And with $20 more a week? The answer surprises nearly everyone. It's a real conversation about money, and geometric series suddenly have a purpose.

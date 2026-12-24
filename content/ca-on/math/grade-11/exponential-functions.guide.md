## Plus or times?

Job A pays $100 on day 1 and $10 more each day. Job B pays 1 ¢ on day 1 and *double* each day. Which one do you want for 30 days?

| Day | A | B |
| 1 | $100 | $0.01 |
| 10 | $190 | $5.12 |
| 20 | $290 | $5242.88 |
| 30 | $390 | $5 368 709.12 |

A adds. B multiplies. That's the difference between linear and **exponential**, and it's gigantic.

## Start and factor

**f(x) = a × b^(x)**

a is the start (at x = 0). b is what you multiply by at each step.

| b | What happens | From a percentage |
| more than 1 | growth | + 8%: b = 1.08 |
| between 0 and 1 | decay | − 8%: b = 0.92 |

::: Read it
? N = 350 × 0.85^(t)
Start: 350. 0.85 means 85% stays.
= it loses 15% each time
:::

In a table: *divide* neighbours. 5, 15, 45, 135: always × 3. If the differences are equal, it's linear. If the second differences are, it's quadratic. If the *ratios* are, it's exponential.

## The shape

!fn -3 4 0 16 1 2 2^x 0.5^x .,0,1 | 2^x climbs, 0.5^x falls. Both go through (0, 1), because b⁰ = 1.

- The domain is all real numbers, the range y > 0.
- The curve gets closer and closer to the x-axis, but never touches it: a horizontal **asymptote** at y = 0.
- 0.5^x is the mirror image of 2^x, since {1/2} = 2^(−1).

With + 3 at the end, the asymptote moves up to y = 3. Hot chocolate in a 20° room: T = 65 × 0.93^(t) + 20. It gets close to 20°, and not colder.

## Not every step is 1

Doubling every 3 hours: N = N₀ × 2^({t/3}). Halving every 8 days: A = A₀ × ({1/2})^({t/8}).

::: Medicine
? Iodine-131 has a half-life of 8 days. A hospital has 40 mg. How much is left after 20 days?
{20/8} = 2.5 half-lives
40 × 0.5^(2.5) is about 40 × 0.1768
= about 7.1 mg
:::

The exponent counts *how many times* it has halved. Not the days.

::: Bacteria
? 500 bacteria double every 20 min. After 2 hours?
120 ÷ 20 = 6 doublings
500 × 64
= 32 000
:::

## Compound interest, more often

If interest is added not yearly but monthly, divide the rate by 12 and take 12 times as many steps: A = P(1 + i)^(n).

::: Monthly
? $4000 at 6% per year, compounded monthly, 3 years
i = 0.06 ÷ 12 = 0.005 and n = 36
4000 × 1.005^(36) is about 4000 × 1.19668
= $4786.72
:::

Yearly it would be $4764.06. A bit more often, a bit more money.

## Careful with percentages

40% less, then 40% more: 0.6 × 1.4 = 0.84. You're 16% down. And 30% growth over 10 years isn't 3% a year: 1.03 to the power 10 is about 1.344. (The tenth root of 1.3 gives about 2.66%.)

## Coin decay

Throw 50 coins. Take out all the heads. Throw the rest again. Write down how many are left each time: 50, 24, 13, ... Plot it. Lay 50 × 0.5^(x) over it. Now do it with dice and take out the sixes. What's b this time, and after about how many throws is half gone? ({5/6}, nearly 4 throws.) Radioactive atoms do exactly that. Nobody can say which one is next, but everyone knows how many.

## For the course

MCR3U: distinguish exponential from linear and quadratic functions, explore the graph, solve problems with growth and decay. What you *can't* do yet: solve 2^(x) = 10 exactly. You can only try numbers or look at the graph. For that you'll get logarithms in Grade 12.

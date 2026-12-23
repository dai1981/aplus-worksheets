## The same percentage, not the same amount

A straight line adds the same amount in each step. An exponential function **multiplies** by the same number. In the beginning, you hardly see a difference. Later, nothing can keep up with it.

Fold a sheet of paper, and its thickness doubles. After 10 folds it would be as thick as your hand is wide. After 42 folds, it would reach the moon.

## Read the factor

In y = 800 × (0.93)^t, two numbers tell the story. 800 is the amount at the start, because (0.93)^0 = 1. And 0.93 is what remains after each step: 93 percent. So 7 percent are lost.

| Factor | Compare with 1 | Meaning |
| 1.04 | 0.04 more | 4 percent growth |
| 1.5 | 0.5 more | 50 percent growth |
| 2 | 1 more | 100 percent growth, it doubles |
| 0.88 | 0.12 less | 12 percent decay |
| 0.5 | 0.5 less | it halves |

::: Write the function
? A phone costs $900 and loses 18 percent of its value each year. What is it worth after 3 years?
82 percent remain: 900 × (0.82)^3.
= about $496
:::

A common mistake is 900 × (0.18)^3. That would be $5. The factor is what **remains**, not what goes away.

## The floor under the graph

!fn -4 5 -2 10 1 2 2^(x-1)+1 ~1 1,2 | y = 2^(x−1) + 1. On the left it comes closer and closer to 1, but it never gets there.

2^x is always positive, even for x = −100. So 2^(x−1) + 1 is always more than 1. The dashed line is the **asymptote**, and it is simply the number at the end of the formula. If the number in front is negative, the graph hangs below this line like a stalactite.

## Interest several times a year

You have $1,000 in the bank at 6 percent per year. If the bank pays once, you get $60. If it pays twice, you get 3 percent after half a year, and then 3 percent of a **larger** sum: 1,000 × (1.03)^2 = $1,060.90.

A = P(1 + {r/n})^(nt)

Divide the rate by the number of payments, and multiply the years by the same number.

::: Monthly
? $3,000 at 4.8 percent, paid monthly, for 5 years. How much is there at the end?
Rate per month: 0.048 ÷ 12 = 0.004. Number of months: 60.
3,000 × (1.004)^(60)
= about $3,811.92
:::

Type (1.004)^(60) as one piece, and do not round it to 1.27. With money, small rounding errors become dollars.

## Where e comes from

What if the bank pays every day, every hour, every second? Does the money explode? Take $1 at 100 percent for one year.

| Payments per year | At the end |
| 1 | $2.00 |
| 2 | $2.25 |
| 12 | $2.6130 |
| 365 | $2.7146 |
| 1,000,000 | $2.71828 |

It gets more, but not without limit. It stops at a number that starts with 2.71828. This number is **e**. Like π, it never ends and never repeats. It is the natural limit of growth that never takes a break.

For any rate r and any time t, continuous growth is A = Pe^(rt).

::: Without a pause
? $3,000 at 4.8 percent, compounded continuously, for 5 years.
rt = 0.048 × 5 = 0.24.
3,000 × e^(0.24)
= about $3,813.75
:::

Less than two dollars more than with monthly payments. So do not be impressed when an advertisement promises "daily interest". The rate matters much more than the number of payments.

If r is negative, it is decay. y = 200e^(−0.05t) loses about 5 percent per unit of time. Exactly, it is 1 − e^(−0.05) = 4.9 percent.

## Half and half again

::: Half-life
? A medicine has a half-life of 6 hours. You take 400 mg. How much is left after 15 hours?
How many half-lives? 15 ÷ 6 = 2.5.
400 × (0.5)^(2.5)
= about 71 mg
:::

Check with whole steps: after 12 hours 100 mg, after 18 hours 50 mg. So 71 for 15 hours is plausible. Note that it is **not** 75, the middle of 100 and 50. The curve is bent, and in the middle it lies below the straight line.

Doubling works in the same way: start × 2^(time ÷ doubling time).

A useful rule for the head: divide 70 by the percentage, and you know about how long doubling takes. At 7 percent, it is 10 years. At 2 percent, it is 35 years.

## Line or exponential?

::: Test a table
? x = 0, 1, 2, 3 and y = 40, 60, 90, 135. What kind of function is it?
Differences: 20, 30, 45. Not equal.
Quotients: 1.5, 1.5, 1.5. Equal!
= y = 40 × (1.5)^x
:::

Equal differences mean a line, and equal quotients mean an exponential function. With real measurements, the quotients are only roughly equal, and that is good enough.

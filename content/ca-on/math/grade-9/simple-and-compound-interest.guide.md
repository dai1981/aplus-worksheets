## Interest on interest

You put $1000 away at 5%. **Simple interest** gives you $50 each year, always on the first $1000. **Compound interest** pays on *everything* that's there, also on last year's interest.

| Year | Simple | Compound |
| 0 | $1000.00 | $1000.00 |
| 1 | $1050.00 | $1050.00 |
| 2 | $1100.00 | $1102.50 |
| 3 | $1150.00 | $1157.63 |
| 10 | $1500.00 | $1628.89 |
| 40 | $3000.00 | $7039.99 |

In year 2 it's only $2.50 more. After 40 years it's more than double. The first is a *line* (always + 50), the second a *curve* (always × 1.05).

!fn 0 40 0 8000 5 1000 1000+50*x 1000*1.05^x | Straight and curved. For a long time you hardly notice a difference.

## The multiplier

You don't need to calculate the 5% and then add it. 100% + 5% = 105%, so × 1.05. In one step!

| Change | Multiplier |
| 4% more | × 1.04 |
| 0.5% more | × 1.005 |
| 15% less | × 0.85 |
| 13% HST | × 1.13 |

After n years: **A = P × (1 + r)ⁿ**

::: Three years
? $8000 at 6%, compounded once a year
1.06 × 1.06 × 1.06 is about 1.191016
× 8000
= $9528.13
:::

The interest is $1528.13. Read carefully: do they want the *amount* or the *interest*?

**Typical mistake:** 6% three times is 18%. No, it's 19.1%.

## Down it goes

A phone costs $1000 and loses 25% of its value each year. After 1 year $750, after 2 years $562.50, after 3 about $422. It loses less and less, because it's always 25% of a smaller number. It never quite reaches zero.

Cars lose value (**depreciation**). A house or a rare hockey card can gain it (**appreciation**). Same formula, multiplier above or below 1.

## Borrowing is the same, but against you

::: The credit card
? You owe $600 at 1.65% a month (about 20% a year). You pay nothing for 12 months.
1.0165 to the power 12 is about 1.217
600 × 1.217
= about $730
:::

$130 for nothing at all. Compound interest is a good friend and a nasty enemy.

And cars: "0% down, only $129 every two weeks!" Multiply it out: 129 × 26 × 7 = $23 478. What does the car cost if you pay cash? A longer loan has smaller payments but costs *more*. A bigger **down payment** means you borrow less and pay less interest.

## The rule of 72

How long until your money doubles? 72 ÷ the interest rate.

- 3%: 24 years
- 6%: 12 years
- 8%: 9 years

It's only a rule of thumb, but surprisingly good: 1.06 to the power 12 is 2.012.

## Start early

Aisha saves $1000 a year from 18 to 27, ten times, and then stops. Ben starts at 28 and saves $1000 a year until he's 57, thirty times. Both get 6%. Who has more at 57? Build it in a spreadsheet: each row is (last row + 1000) × 1.06, for Aisha later without the + 1000. You'll have to look twice. Ben has about $83 800, Aisha about $80 200. Nearly the same, and she put in only $10 000 of her own, he put in $30 000!

In Canada you can open a TFSA when you turn 18. Interest in it isn't taxed. Before that, a youth account does the job.

## For grown-ups in Ontario

Financial literacy is its own strand in MTH1W. F1.2 is about *appreciation and depreciation*, F1.3 about how *interest rates, length of loan and down payments* change the cost of a purchase, F1.4 about budgets. Do you have a loan or a mortgage statement you'd be willing to show? One real one is worth ten made-up problems.

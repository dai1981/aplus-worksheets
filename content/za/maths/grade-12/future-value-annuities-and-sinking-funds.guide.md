## Money grows a little at each station

You pay x every month. The first payment grows longest, the last not at all. Together they form a **geometric series**, and its sum is the formula:

F = {x[(1 + i)ⁿ − 1]//i}

It holds if the payments are equal, the periods are equal, and the last payment is made on the day on which you look at the balance.

::: R500 at the end of each month for 20 years at 7,5% p.a. compounded monthly
? i and n belong to the *month*.
i = {0,075//12}, n = 240
F = 500[(1 + i)²⁴⁰ − 1] ÷ i
= R276 865,36
:::

Only R120 000 of it was paid in. The rest is interest.

## Do not round i

{0,075//12} = 0,00625. In other cases the decimals do not end. Type the fraction. A rounded i of 0,006 gives thousands of rand less.

## Three variations

| Situation | What to do |
| first payment *now*, last one at the end | one payment more: n + 1 |
| payments stop, money stays | × (1 + i)^(rest) |
| payment at the beginning of each month, none at the end | × (1 + i) |

Draw a time line T₀, T₁, … Tₙ and count the crosses. Everybody who guesses n loses.

## Sinking fund

A business needs a new minibus in 8 years.

1. Price of the new one with inflation: 180 000 × 1,08⁸
2. Value of the old one: 180 000 × 0,8⁸
3. Sinking fund = (1) − (2)
4. x from the F-formula

The question has four parts, and each of them is a formula which you already know. Inflation *up*, depreciation *down*, difference, annuity.

## Solve for x

x = F × i ÷ [(1 + i)ⁿ − 1]. Put in the numbers first and rearrange afterwards. For the payment always round to the cent.

## On the formula sheet

Both annuity formulae are given. Which one? *Future* value: saving, money at the end. *Present* value: loan, money at the beginning.

## The price of waiting

Two friends save for a pension at 9% p.a., monthly. Zanele pays R500 from 20 to 30 and then nothing more, but leaves the money. Karabo pays R500 from 30 to 60. Guess first. Then calculate both amounts at 60. Who has paid in more, and who gets more? Now take inflation of 5% into account: what will this money buy in today’s rand? Finally look for the real fees of a savings product (often 1% to 3% a year), subtract them from the rate and calculate again. How much does "only 2%" cost in forty years? Show the result to somebody who has just got a first job.

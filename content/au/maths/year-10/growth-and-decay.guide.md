## Interest on interest

You've got $1000 at 6%. After one year there's $60 interest. Next year you get 6% of $1060, that's $63.60. The $3.60 more is interest on your interest. It sounds like nothing. Now wait.

| Years | Simple interest | Compound interest |
| 10 | $1600 | $1790.85 |
| 20 | $2200 | $3207.14 |
| 30 | $2800 | $5743.49 |
| 40 | $3400 | $10 285.72 |

In 40 years, the same $1000 grows to three times as much as with simple interest. Nobody did anything. That's just time.

## One formula

Each year you multiply by 1.06. After n years you've done it n times. So

**A = P(1 + r)^n**

P is what you start with, r the rate as a decimal, n the number of *steps*, and A is what you end up with.

::: Straight in
? $4500 at 3.8% for 5 years, compounded yearly
4500 × 1.038^5 = 5422.49…
Interest: 5422.49 − 4500
= $5422.49, of which $922.49 is interest
:::

Read what's being asked: the *total* or only the *interest*?

## Every month

Most banks add interest monthly. Then there are more steps, and each one is smaller: **divide the rate by 12, and multiply the years by 12**.

::: Monthly
? $5000 at 4.8% p.a. for 3 years, compounded monthly
Per month: 4.8 ÷ 12 = 0.4%, so 1.004
Steps: 3 × 12 = 36
5000 × 1.004^36 = 5772.76…
= $5772.76 (yearly it would be $5755.11)
:::

"p.a." means *per annum*, per year. Whenever you see it, ask how often it's compounded.

It works against you too. If a credit card charges 1.5% per month, that isn't 18% a year. It's 1.015^12 = 1.1956…, so almost 19.6%.

## The rule of 72

How long until your money doubles? Divide 72 by the rate.

| Rate | 72 ÷ rate | Exactly |
| 3% | 24 years | 23.4 |
| 6% | 12 years | 11.9 |
| 8% | 9 years | 9.0 |
| 12% | 6 years | 6.1 |

A wonderful rule for your head. And it's good for prices too: with 3% inflation, everything costs twice as much in 24 years.

## Going down

For a loss you use 1 − r. Losing 18% means keeping 82%.

::: A ute
? A ute costs $32 000 and loses 18% of its value each year. What's it worth after 4 years?
32 000 × 0.82^4 = 14467.89…
= about $14 468, less than half
:::

It loses $5760 in the first year, but only $4723.20 in the second. The *percentage* is the same, but it's taken from less and less. So the value never quite reaches zero.

The same calculation: a medicine being broken down, light in deep water, radioactive substances. With carbon-14, half is left after about 5730 years. If a bone from an old campfire has {1/4} of it left, it's about 11 460 years old. Scientists have dated camp sites in Australia with methods like this one. (For the very oldest, over 50 000 years, there's not enough carbon-14 left, so they use a different clock.)

## Working backwards

::: What did it start with?
? How much do you have to invest today at 5% to have $10 000 in 8 years?
P × 1.05^8 = 10 000
10 000 ÷ 1.05^8 = 6768.39…
= about $6768.39
:::

::: Which rate?
? $2000 became $2590 in 6 years. What was the yearly rate?
(1 + r)^6 = 2590 ÷ 2000 = 1.295
The 6th root of 1.295 is 1.0440…
= about 4.4% p.a.
:::

::: How long?
? How long does it take at 4% until money has doubled?
Try: 1.04^17 = 1.947… and 1.04^18 = 2.025…
= 18 years
:::

For "how long", you can only try at this stage. There's a key called **log** that does it in one go. You'll get to know it soon.

## Start early or save more?

Two friends, both at 7% a year. Ayesha pays in $1000 a year from 20 to 29, ten times altogether, and then never again. Ben starts at 30 and pays in $1000 a year until he's 59, *thirty* times. Who has more at 60? Build a spreadsheet: one row for every year, last year's amount × 1.07, plus the payment.

You'll hardly believe it: Ayesha's ahead, with a third of the money. (That's the idea behind superannuation, too.)

## Three questions before you believe an ad

1. Is the rate per year or per month?
2. Is it simple or compound interest, and how often is it added?
3. Is it a "bonus" rate that ends after four months?

## A model has limits

If a colony of rabbits grows by 20% a month, then 500 rabbits become more than 4000 in a year and about 28 *million* in five. Of course it doesn't happen: the grass runs out. In 1859, 24 rabbits were released near Geelong. Within about 70 years there were billions. At the beginning it was very nearly exponential, and later it wasn't. A good modeller always asks how long the rule can hold.

## For parents and carers

Show your child a real statement: a savings account, a super fund or the mortgage. Look at the interest line together and find the rate. On a mortgage it's quite an eye-opener how much of the first repayments is interest. Nothing at school makes the topic as real as your own family's numbers do. You can cover up the balance if you like.

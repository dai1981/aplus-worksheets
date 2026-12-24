## A sausage sizzle that has to pay

In front of the hardware store Year 6 is selling sausages for the camp. The question isn't *How do you add?* but: **What happens if ...?**

| | A | B |
| **1** | Price per sausage | 3.50 |
| **2** | Cost per sausage | 1.20 |
| **3** | Hire of the barbecue | 60 |
| **4** | Sausages sold | 80 |
| **5** | Money in | =B1*B4 |
| **6** | Money out | =B2*B4+B3 |
| **7** | Profit | =B5-B6 |

::: What's in B5, B6 and B7?
3.50 × 80 = 280. 1.20 × 80 = 96, and 96 + 60 = 156.
= $280, $156, profit $124
:::

That's a **model**: a small machine made of numbers. At the top you turn the knobs, at the bottom you see what comes of it.

## Turn just one knob

::: It rains. Only 20 people come
? B4 = 20
In: 70. Out: 24 + 60 = 84.
= −$14. A loss!
:::

::: From how many sausages on is it worth it?
? For each one there's 3.50 − 1.20 = 2.30 left. That has to pay for the 60.
60 ÷ 2.30 = 26.08...
= From 27 on
:::

## Never type numbers into formulas

*=3.5*80* gives 280, too. But if the price goes up to $4, it stays at 280. **=B1*B4** moves along.

::: What do you have to change if the store wants $75 for the barbecue?
= Only B3. If somebody has typed 60 into B6, the model's lying from now on, and nobody notices
:::

## Copy down

You compare Saturday, Sunday, Monday in the columns B, C, D. Write the formula once, pull it across: from *=B1*B4* comes *=C1*C4*. The table counts along with you.

::: And if you pull *=SUM(B2:B6)* one to the right?
= *=SUM(C2:C6)*
:::

## Let the table judge

*=IF(B7>100,"Yippee","Try harder")*

::: What does it say with 80 sausages? And with 60?
? 60: 2.30 × 60 − 60 = 78
= Yippee · Try harder
:::

## What the model doesn't know

It thinks: with 200 people you sell 200 sausages. But the barbecue only holds 30 at a time! It thinks: at $9 just as many come as at $3.50. Ha.

::: What would you add?
= For example a cell *Sausages per hour* and one for *Hours*, so that it can never be more than fits
:::

Every model is a simplification. A good one tells you what it's left out.

## A picture for the parents

Columns, if you compare days. A line, if something changes over time. A pie, if it's about parts of a whole. Start the axis at **0**, or a tiny difference looks like a mountain.

## Your own model

Something that'll really happen: a cake stall, your savings for a bike, feed for the guinea pigs. Colour the cells you may turn **yellow**. Everything else is a formula. Then find out with it: what's the worst case in which you still don't make a loss? And tell somebody who has to decide.

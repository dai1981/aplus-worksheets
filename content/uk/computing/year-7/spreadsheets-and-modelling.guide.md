## Will the school disco make a loss?

The student council wants to know. Nobody can look into the future. But you can build a **model**, and turn its knobs.

| | A | B |
| **1** | Ticket price | 4 |
| **2** | Tickets sold | 120 |
| **3** | DJ | 180 |
| **4** | Drink per person | 0.75 |
| **5** | Money in | `=B1*B2` |
| **6** | Money out | `=B3+B4*B2` |
| **7** | Profit | `=B5-B6` |

::: Calculate the model
B5 = 4 × 120 = 480
B6 = 180 + 0.75 × 120 = 270
B7 = 480 − 270 = 210
= £210 profit
:::

Rows 1 to 4 are the **inputs**: the knobs. Rows 5 to 7 are formulas. Never type a number into a formula if it could be a knob!

::: Turn one knob
? Only 50 come. (Type 50 into B2. Nothing else.)
200 − (180 + 37.50) = −17.50
= £17.50 loss
:::

## The break-even point

How many tickets do you need so as not to lose money? Each guest brings in £4 and costs 75p, so £3.25 is left over. Those must cover the DJ.

::: Work it out
180 ÷ 3.25 is about 55.4
= 56 tickets. In a spreadsheet you can also try until B7 jumps from minus to plus, or let **Goal Seek** do it
:::

## The sign that nails a cell down

You want a table for various prices. The formula is copied downwards. But the DJ always stays in B3!

- `B3` is **relative**: when you copy down it becomes B4, B5 …
- `$B$3` is **absolute**: it stays where it is.

::: What happens?
? In C2 there is `=A2*$B$3`. You copy it to C3 and to C4.
= C3: `=A3*$B$3`, C4: `=A4*$B$3`
:::

::: The classic mistake
? A price list with 20% VAT. The rate is in E1. In C2 stands `=B2*E1`. C2 is right, but from C3 on there are noughts everywhere. Why?
= C3 multiplies by E2, and that is empty. It must be `$E$1`
:::

## A formula that decides

`=IF(B7>0,"Go ahead","Cancel")`

Read it as: **if** this is true, **then** this, **else** that.

::: What does it say?
? a) B7 is 210 b) B7 is −17.50 c) B7 is 0
= a) Go ahead b) Cancel c) Cancel: 0 is not greater than 0
:::

::: Count with a condition
? B2:B9 holds marks: 34, 71, 58, 90, 45, 66, 71, 29. What do `=COUNTIF(B2:B9,">=60")` and `=MAX(B2:B9)` give?
71, 90, 66, 71
= 4 and 90
:::

## Which chart tells the truth?

| You want to show | Take |
| a change over time | line graph |
| a comparison | bar chart |
| parts of a whole | pie chart, with at most 5 slices |
| whether two things hang together | scatter graph |

::: Look at the axis
? A bar chart of two snack bars’ takings: £980 and £1,000. One bar is twice as high as the other. How can that be?
= The axis begins at £960. From there it is 20 and 40. The figures are right, the picture cheats
:::

## Models are wrong, but useful

::: What does the disco model leave out?
= At a higher price fewer people come! Ticket price and number of guests are *not* two independent knobs
:::

Build that in: say `=200-20*B1` in B2.

::: The best price
? Try 4, 5, 6 and 7 pounds. (Guests: 120, 100, 80, 60)
4: 480 − 270 = 210
5: 500 − (180 + 75) = 245
6: 480 − (180 + 60) = 240
7: 420 − (180 + 45) = 195
= £5. Dearer is not always better
:::

::: Honest report
? What do you write for the head teacher?
= "At £5 we expect about £245, **if** some 100 pupils come. That number is an estimate from last year. Below 43 guests we make a loss." (180 ÷ 4.25 is about 42.4)
:::

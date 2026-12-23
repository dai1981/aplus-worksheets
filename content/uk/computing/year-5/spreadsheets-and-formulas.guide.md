## Planning the Year 5 camping trip

| | A | B | C | D |
| **1** | Item | How many | Price each | Cost |
| **2** | Tent pitch | 6 | £15 | |
| **3** | Coach seat | 32 | £9 | |
| **4** | Breakfast | 32 | £4 | |
| **5** | Torch battery | 20 | £1 | |

Four formulas would be a bore. So you type **one**, in D2: `=B2*C2`. Then you pull it down by the small square in its corner.

::: What does it say in D3 and D4?
= D3: `=B3*C3`, D4: `=B4*C4`. When you pull a formula down, it counts on by itself
:::

::: Work out the costs
D2 = 6 × £15 = £90
D3 = 32 × £9 = £288
D4 = 32 × £4 = £128
D5 = 20 × £1 = £20
= £90, £288, £128, £20
:::

## SUM: from here to there

`=D2+D3+D4+D5` is all right. But with 200 rows? `=SUM(D2:D5)` is better. The **colon** means *to*.

::: The total
90 + 288 + 128 + 20 = 526
? What does each of the 32 children pay?
526 ÷ 32 = 16.4375
= About £16.44. The teacher will probably take £17 and have a bit over
:::

::: How many cells?
? a) B2:B9 b) A1:C1 c) A1:B3
= a) 8 (not 7: both ends count!) b) 3 c) 6, a block of 2 by 3
:::

## Four helpers

Rain in one week, in millimetres, in B2 to B8: **0, 4, 12, 0, 7, 3, 2**.

| Formula | Asks | Answer |
| =SUM(B2:B8) | how much altogether? | 28 |
| =AVERAGE(B2:B8) | how much if every day had been the same? | 4 |
| =MAX(B2:B8) | the wettest day? | 12 |
| =MIN(B2:B8) | the driest? | 0 |

::: Check the average
0 + 4 + 12 + 0 + 7 + 3 + 2 = 28
28 ÷ 7 = 4
= 4 mm
:::

::: An empty cell is not a nought!
? On Tuesday nobody looked, and the cell is *empty*. Values: 0, empty, 12, 0, 7, 3, 2. What does AVERAGE do?
0 + 12 + 0 + 7 + 3 + 2 = 24
24 ÷ 6 = 4
= It leaves the cell out, and divides by 6. If you type 0 instead, it divides by 7
:::

## What if …?

Now the fun starts. The coach firm rings: £11 a seat.

::: Change one cell
? You put 11 into C3. Which cells change by themselves?
D3 = 32 × 11 = 352
352 − 288 = 64
= D3 and the total: it goes up by £64, to £590
:::

With pencil and paper you would have to rub out and work it all out again. A spreadsheet answers *What if?* in a blink.

## When the table grumbles

| You see | It means |
| **#####** | the column is too narrow; pull it wider |
| **#DIV/0!** | you are dividing by nought |
| **#NAME?** | a typing mistake: =SMU(…) |
| the formula itself | you forgot the **=** |

::: No grumble, but wrong all the same
? `=SUM(B2:B7)` for the rain of the whole week (B2 to B8).
28 − 2 = 26
= The last day is missing: 26 instead of 28. The table does **not** warn you. Always ask yourself: can that be right?
:::

**Rough check:** 7 days with around 4 mm each is about 28. Good!

## Your own table

Pocket money for 10 weeks: what comes in, what goes out, what is left. In the *left* column each row needs the one above it: `=C2+A3-B3`. After three rows pull it down, and look into the future.

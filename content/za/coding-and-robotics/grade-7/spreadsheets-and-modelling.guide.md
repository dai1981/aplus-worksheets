## A sheet that calculates for you

A spreadsheet is a grid. Columns have letters, rows have numbers, and each **cell** has an address such as B3: first the letter, then the number, as with a row and seat in the stadium, only the other way round.

::: Find the seat
? What is the address of the cell in the fourth column, seventh row?
A, B, C, D
= D7
:::

## The equals sign

If a cell begins with `=`, it calculates. Use **addresses**, not numbers:

| | A | B |
| 1 | wheels | 85 |
| 2 | motor | 140 |
| 3 | battery | 60 |
| 4 | total | =SUM(B1:B3) |

`=85+140+60` would give the same today. But if the battery gets dearer tomorrow, only `=SUM(B1:B3)` corrects itself.

::: What does B4 show?
? With the prices above
= 285
:::

`B1:B3` is a **range**: from … to. The colon means *up to and including*.

## Four functions, four questions

- `SUM`: how much altogether?
- `AVERAGE`: how much on average?
- `MAX`: which is the largest?
- `MIN`: which is the smallest?

::: Choose
? In C2 to C6 are the times of your robot on the course. Which function gives the best run?
The best time is the *shortest*.
= `=MIN(C2:C6)`
:::

## What is a model?

A **model** is a simplified copy of reality with which you may play without any harm being done. You cannot sell a thousand robots to see whether it pays. In a sheet you can.

**Input** (you decide it): price, number, cost of parts. **Formulas** (the sheet works it out): income, costs, profit.

| | A | B |
| 1 | price of a keyring | 25 |
| 2 | cost of one | 10 |
| 3 | hire of the 3D printer | 300 |
| 4 | number sold | 40 |
| 5 | profit | =B4*(B1-B2)-B3 |

::: Work it out
? What does B5 show?
40 × 15 = 600; 600 − 300
= R300 profit
:::

Now change *one* input and watch. That is called a **what-if question**.

::: What if?
? What if only 20 are sold?
20 × 15 = 300; 300 − 300 = 0
= no profit and no loss: the **break-even point**
:::

## A model is not reality

Our model does not know that it is raining on market day. It does not know that at R60 nobody buys any more. A good modeller says out loud *what he has left out*. Then others can judge how far to trust it.

::: What has been left out?
? A model says: one robot cleans one classroom in 10 minutes, so it does 48 in 8 hours.
= charging the battery, driving from room to room, chairs in the way, faults
:::

## Data from your robot

In robotics you measure the same thing several times, for no run is exactly like the last one. Five runs, five times, and then the average. If one number is quite different, do not simply delete it: look for the reason. Was the battery flat? Did someone push it?

Make a **line graph** if something changes over time, a **column graph** if you compare things.

## The class business

In groups plan a real little sale for one break: popcorn, bookmarks, phone stands. First build the model: inputs at the top in yellow cells, formulas below. Find the smallest number at which you do not lose money. Let another group ask three what-if questions that hurt: *What if the maize burns? What if the group next door sells the same thing for R2 less?* Then sell. Enter the real numbers beside the planned ones. The difference is the most interesting column of the whole sheet.

## The dollar is a nail

You write a formula once and drag it down 200 rows. Excel moves every reference with it. Usually you want that. Sometimes one cell has to stay: the VAT rate, the petrol price, the total. Then you nail it down: **$**.

| | A | B | C |
| 1 | VAT | 15% | |
| 2 | pie | 20 | =B2*$B$1 |
| 3 | juice | 14 | =B3*$B$1 |

Without the nail you would have =B3*B2 in the second row, and complete nonsense in the third.

**F4** puts the dollars in for you: click on the reference in the formula and press it. Keep on pressing: $B$1, B$1, $B1, B1.

::: Where does the nail go?
? In D2 to D31 each learner’s mark is divided by the total mark in D1. What stands in E2?
= `=D2/$D$1`
:::

::: Copied two rows down
? C4 holds =A4+$F$2. What does C6 hold?
= =A6+$F$2
:::

## Honest about the plan

In the South African plan for CAT, *absolute references*, *SUMIF*, *rounding* and *conditional formatting* belong to Grade 11, whereas **LOOKUP functions come in Grade 12**. So if VLOOKUP is still strange to you, you have missed nothing. Read it as a preview, and come back in a year.

## VLOOKUP: like a price list on the wall

You look down the *first* column until you find the item, then go to the right to the price.

`=VLOOKUP(A2, $F$2:$H$20, 3, FALSE)`

| Part | Question |
| A2 | What am I looking for? |
| $F$2:$H$20 | In which list? (nailed down!) |
| 3 | In which column of the list is the answer? |
| FALSE | Must it be an exact match? |

*FALSE* means exact. *TRUE* means *take the nearest below*, and for this the list must be sorted: just right for symbols, 40 to 49 = level 3.

::: Read the result
? The list: T1 pie 20 / T2 juice 14 / T3 chips 10. What does looking up T3 in column 2, exact, give?
Column 1 is the code, column 2 the article.
= chips
:::

`#N/A` means *not found*: a space after the code is often the reason. **XLOOKUP** in newer versions is simpler, as it can also look to the left.

## What if?

**Goal Seek** calculates backwards. You know the result you want and look for the way there. *Data → What-If Analysis → Goal Seek*:

- *Set cell*: the cell with the formula (profit)
- *To value*: 0
- *By changing cell*: number of tickets

::: The matric dance
? The hall costs R6 000, food is R80 per person, a ticket is R200. How many guests are needed to cover the costs?
R200 − R80 = R120 remain per guest.
6 000 ÷ 120 = 50
= 50 guests. Goal Seek finds the same.
:::

Goal Seek may answer 49,7 people. Then *you* must think: round **up**.

## Rounding or only looking rounded?

*Decrease Decimal* changes the appearance, `=ROUND(B2, 0)` changes the value. The difference becomes visible in the total: three cells with 3,4 all show 3, and the total below them shows 10. A client who checks the bill will phone.

::: Which one?
? Money is to be paid out in whole rand, and the total must agree with it.
= ROUND, for the value itself must change
:::

## The household model

Build a sheet for one month at home: income, rent, taxi, electricity, food, data. At the top in coloured cells the things which can change: *price of a taxi trip, price per kWh, number of school days*. All formulas refer to these cells with $. Then ask the sheet: what if the taxi goes up by R2? What if we save a tenth of the electricity? With Goal Seek: how much could be saved each month for R1 200 by December? Use invented numbers if you show it in class; your family’s income is nobody’s business.

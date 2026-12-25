## Sausages for the sizzle

Room 11 is having a sausage sizzle to raise money for camp. Before anybody buys a thing, they make a plan.

|  | A | B | C | D |
| 1 | Item | Price | How many | Cost |
| 2 | sausages (pack) | 9 | 8 | =B2*C2 |
| 3 | bread | 2 | 10 | =B3*C3 |
| 4 | onions (bag) | 4 | 2 | =B4*C4 |
| 5 | sauce | 5 | 3 | =B5*C5 |

::: Work it out
? What do the four cells in column D show?
= 72, 20, 8 and 15
? And =SUM(D2:D5)?
= 72 + 20 + 8 + 15 = 115 dollars
:::

The star means *times*. There is no × on the keyboard.

## Fill it down

They wrote only **one** formula, in D2. Then they pulled the corner of the cell down. The row number went along by itself: D3 has =B3*C3. Four items or forty, it is the same work.

::: What does the next one say?
? You pull it down into D6, and row 6 is empty.
= =B6*C6, and it shows 0. It is waiting for you
:::

## Four helpers

| Function | Asks | For 72, 20, 8, 15 |
| SUM | how much altogether? | 115 |
| MAX | what is the biggest? | 72 |
| MIN | what is the smallest? | 8 |
| AVERAGE | what if all were the same? | 28.75 |

::: Which helper?
? "How much is a normal item?" Is 28.75 a good answer here?
= AVERAGE. But it is not a good answer: no item costs anything like 28.75. The sausages pull it up. The average is always **right** and not always **useful**
:::

## The heading is not a number

::: Two wrong ranges
? Eli types =SUM(D2:D4). Paige types =SUM(D2:D6) and has the total itself in D6. What goes wrong?
= Eli forgets the sauce. Paige's cell tries to add itself to itself, and the program complains of a circle
:::

## What if?

They want to earn 200 dollars. They will sell 90 sausages.

::: The price
? At $3 each, what comes in? What is left when 115 is paid?
= 90 × 3 = 270. 270 − 115 = 155. That is not enough
? And at $4?
= 90 × 4 = 360. 360 − 115 = 245. Yes, if people still buy 90!
:::

In a spreadsheet you change **one** cell, and all of this is worked out again. That is the reason for formulas: not to add faster, but to try things out.

## For families

Plan something real in a spreadsheet: a birthday, a camping weekend, the food for the dog. Let your child put in the prices from the receipt, and then ask "What if two more people come?" Good plans have a cell for every *what if*.

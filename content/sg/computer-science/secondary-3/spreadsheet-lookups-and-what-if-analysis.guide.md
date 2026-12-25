## Copy down, and watch what moves

A bookshop in Bras Basah gives one discount on everything. The discount is in E1 and the prices are in column B. You write one formula and fill it down 40 rows. Will it work?

| Cell | Formula after filling down | Result |
| D2 | =B2*E1 | right |
| D3 | =B3*E2 | 0, because E2 is empty |
| D4 | =B4*E3 | 0, because E3 is empty |

Without a dollar sign E1 slides down as well, and from the second row on every discount is 0.

You want B to move and E1 to stay. The dollar sign is a nail: it holds the letter or the number **behind it**.

| Reference | Filled down | Filled to the right |
| B2 relative | B3 | C2 |
| $B$2 absolute | $B$2 | $B$2 |
| $B2 mixed | $B3 | $B2 |
| B$2 mixed | B$2 | C$2 |

So the shop needs `=B2*$E$1`.

::: From C3 to C6
? C3 contains =B3+$G$1. What is in C6 after filling down?
C3 to C6 is 3 rows down
B3 moves 3 rows: B6
$G$1 is nailed
= =B6+$G$1
:::

**When do you need a mixed reference?** When one formula has to fill a whole table in both directions. For a times table with numbers in row 1 and in column A, the formula in B2 is `=$A2*B$1`. Say it aloud: "always column A, always row 1."

## VLOOKUP is a person with a price list

Imagine an uncle with a printed list. You say a code. He runs his finger **down the first column** until he finds it, then slides **to the right** and reads out what you asked for.

`=VLOOKUP("C05", A2:C6, 3, FALSE)`

1. "C05": what he looks for
2. A2:C6: the list he holds
3. 3: which column of *his list* he reads, counted from its left edge
4. FALSE: only an exact match will do

The third number is where most marks go. If the list is D2:F6, the price in F is column 3, not column 6.

HLOOKUP is the same person with the list turned on its side: he runs along the **first row** and then goes down.

## TRUE is for ranges

Not every table lists each value. Postage, tickets and grades have bands. Then you write only the **start** of each band, from small to large, and use TRUE.

| From (minutes) | Fee |
| 0 | $0.00 |
| 11 | $1.20 |
| 61 | $2.40 |

::: Parking for 45 minutes
? =VLOOKUP(45, A2:B4, 2, TRUE)
45 is not in the list
the largest start that is not above 45 is 11
read column 2 in that row
= $1.20
:::

With FALSE the same formula gives an error. With TRUE but an unsorted list it gives a wrong answer without any warning, which is worse.

## When the code is not on the left

VLOOKUP cannot look to its left. If the names stand in B and the codes in A, you need two functions: `MATCH` finds the *place*, `INDEX` fetches the value at that place.

`=INDEX(A2:A6, MATCH("glue", B2:B6, 0))`

The place is counted inside the range. If glue is in B4, MATCH gives 3, because B4 is the third cell of B2:B6.

## Goal Seek: arithmetic backwards

You sell kueh for charity. Profit = price × number − cost. You know the profit you want. Which price do you need? Guessing takes many tries. **Goal Seek** does the guessing for you. Tell it three things:

- *Set cell*: the cell with the profit **formula**
- *To value*: 300
- *By changing cell*: the cell with the price, which must be a plain number

::: Check the result with your own algebra
? 120 pieces of kueh, cost $60, target profit $300.
120 × price − 60 = 300
120 × price = 360
price = 3
= $3.00, and Goal Seek must say the same
:::

A formula in the changing cell, or a typed number in the set cell, is the usual reason why Goal Seek refuses to work.

## Before you hand it in

- Click on the last row you filled and read its formula. Are the right cells still in it?
- Look up the first and the last code of the list, and one code that does not exist.

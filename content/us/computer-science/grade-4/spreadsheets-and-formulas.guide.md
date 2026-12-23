## A range is a whole team

With `=B2+B3+B4+B5` you add four cells. And with a hundred? Nobody wants to type that. Say it as a **range**:

`B2:B5` means *from B2 to B5, and all in between*.

| | A | B |
| **1** | Day | Pages read |
| **2** | Mon | 12 |
| **3** | Tue | 8 |
| **4** | Wed | 20 |
| **5** | Thu | 4 |

| Formula | Shows | In words |
| `=SUM(B2:B5)` | 44 | all together |
| `=MAX(B2:B5)` | 20 | the most |
| `=MIN(B2:B5)` | 4 | the least |
| `=AVERAGE(B2:B5)` | 11 | if every day were equal |
| `=COUNT(B2:B5)` | 4 | how many numbers there are |

::: How many cells?
? How many cells are in B2:B5? Three, because 5 − 2 = 3?
Count on your fingers: B2, B3, B4, B5.
= Four! Both ends belong to it.
:::

## What does average mean?

!graph 5 20 Mon:12 Tue:8 Wed:20 Thu:4 | Take away from the tall bars and fill up the short ones until all are equal: 11.

::: By hand
? Find the average of 12, 8, 20, 4.
12 + 8 + 20 + 4 = 44
44 ÷ 4 = 11
= 11 pages a day. There was not one single day with exactly 11 pages, and that is fine.
:::

**Sum or average?** "How many pages did I read *in all*?" is the sum. "How many did I *usually* read a day?" is the average.

## Copy a formula, and it thinks along

| | A | B | C | D |
| **1** | Item | How many | Price | Cost |
| **2** | pen | 5 | $2 | `=B2*C2` |
| **3** | book | 3 | $6 | ? |

The star * means *times*. In D2 you see $10. Now copy D2 and paste it into D3. It does not say =B2*C2 any more but `=B3*C3`. The formula moved down by one row, and its cell names moved with it. That saves you a hundred formulas!

::: Fill in D3 and the total
? What does D3 show? Which formula gives the total cost?
3 × 6 = 18. Then add D2 and D3.
= $18. `=SUM(D2:D3)` shows $28.
:::

## "What if …?"

This is why grown-ups love spreadsheets. You plan a party. In one cell is the number of guests. All the other cells *use* that cell.

| | Per guest | 8 guests | 12 guests |
| pizza slices | 3 | 24 | 36 |
| cups of juice | 2 | 16 | 24 |

Change **one** cell from 8 to 12, and the whole table changes. If you had typed all the numbers by hand, you would have to begin again.

## When something looks odd

- `####` The column is too narrow. Make it wider.
- `#DIV/0!` You divided by an empty cell or by 0.
- The formula itself is shown: you forgot the **=**, or there is a space before it.
- The sum is much too big: is the *total* itself inside the range? Or is there a year such as 2025 in the column?

::: Find the mistake
? The numbers are in B2 to B6. Mia writes `=SUM(B2:B5)`. What happens?
= The last number is missing. The result looks quite normal, and that is what makes this mistake so mean. Always compare with a rough guess.
:::

## From table to question

A good chart answers *one* question. Look at your reading table again. Why did you read so much on Wednesday? *(No soccer practice?)* The sheet shows you **that** something is different. The **why** you must find out yourself.

**Try it:** Write down for one week how many minutes you play outside. Put it into a sheet. Calculate the sum, the average, and the largest number. Which day would you like to change?

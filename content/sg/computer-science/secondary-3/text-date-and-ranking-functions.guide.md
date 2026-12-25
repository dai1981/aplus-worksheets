## The code on the tag

A school tags its equipment: `LIM-23-CCA` means Mr Lim, item 23, belongs to a CCA. The office has 400 such tags in column A and wants the item numbers alone. Nobody types 400 numbers. Three functions cut text for you.

!cells noidx place: 1 2 3 4 5* 6* 7 8 9 10 / code: L I M - 2* 3* - C C A | =MID(A2, 5, 2) starts at place 5 and takes 2 characters: 23

- `=LEFT(A2, 3)` gives LIM.
- `=RIGHT(A2, 3)` gives CCA.
- `=MID(A2, 5, 2)` gives 23.

The first character has the number **1**. (In Python it is 0. Paper 2 uses both on the same day.)

## When the names are not equally long

`TAN-19-LIB` works, `RAHMAN-7-SCI` does not. So first ask where the dash is: `=FIND("-", A2)` gives 4 for LIM-23-CCA and 7 for RAHMAN-7-SCI. The name ends one place earlier.

::: The name, whatever its length
? A2 is RAHMAN-7-SCI
FIND("-", A2) is 7
one less is 6
LEFT(A2, 6) is RAHMAN
= =LEFT(A2, FIND("-", A2) - 1)
:::

`SEARCH` does the same as `FIND`, but does not care about capital letters. `LEN` counts all characters, spaces too. To glue pieces together use `&` or `CONCAT`: `="Gate " & MID(A2, 5, 2)` gives *Gate 23*. Mind the space inside the quotation marks.

What MID gives you looks like a number but is text. If you want to add with it, put it into a calculation, for example `=MID(A2, 5, 2) + 0`.

## Dates are numbers in disguise

A spreadsheet stores a date as the number of days since a fixed start. So dates can be subtracted.

`=DAYS(end, start)` wants the **end first**. If you turn them round, the answer is negative.

::: How long until the exam?
? Today is 3 March, the exam is on 20 March.
20 − 3 = 17
= =DAYS(exam, TODAY()) shows 17
:::

`TODAY()` gives the date, `NOW()` the date with the time. Both change by themselves whenever the sheet is recalculated, so do not use them for the day on which something *was* bought.

## Who is second?

Seven students play a quiz and score 64, 86, 96, 70, 52, 39 and 86.

| Question | Function | Result |
| best score | MAX or LARGE(…, 1) | 96 |
| third largest | LARGE(…, 3) | 86 |
| second smallest | SMALL(…, 2) | 52 |
| place of 70 | RANK.EQ(70, …) | 4 |
| the one in the middle | MEDIAN | 70 |
| most frequent | MODE.SNGL | 86 |

Check it by writing them in order: 96, 86, 86, 70, 64, 52, 39. Because 86 appears twice, both students are second and **nobody is third** in RANK.EQ. LARGE does not think like this. For LARGE the second 86 is the third largest value.

In sport the smallest time wins. Then add a 1: `=RANK.EQ(B2, $B$2:$B$8, 1)` ranks from small to large. The dollar signs are needed as soon as you fill down, or the group you compare with slides away.

## Rounding to something useful

| Formula | Shows | Use |
| =CEILING.MATH(83, 20) | 100 | full boxes to order |
| =FLOOR.MATH(83, 20) | 80 | what is certainly paid for |
| =ROUND(83.456, 1) | 83.5 | a tidy value |

CEILING always goes up and FLOOR always down, to a multiple of the second number.

## Finding a place, then a value

`MATCH` answers "in which place?", not "in which row?".

::: INDEX and MATCH together
? A2:A6 holds the codes F18, E05, C31, A12, B07, and B2:B6 the stock 24, 17, 7, 12, 27. How many A12?
MATCH("A12", A2:A6, 0) is 4, the 4th cell of the range
INDEX(B2:B6, 4) is the 4th stock
= 12
:::

The cell is in row 5 of the sheet, but MATCH says 4, since the range begins in row 2.

RAND() gives a random decimal from 0 up to 1, RANDBETWEEN(1, 6) throws a die. Press F9 and it throws again.

## Do it for real

Make a list of ten friends with birthdays. Let the sheet show the number of days each has lived, and who is the second oldest. (Careful: the oldest has the *largest* number of days but the *smallest* date.)

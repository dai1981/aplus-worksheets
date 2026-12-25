## A formula is a promise

Suppose you type 256 under a column of marks. It is right today. Tomorrow a mark is corrected and your 256 is wrong, and nobody notices. Type `=SUM(B2:B6)` instead, and the cell promises to be right whatever happens above it.

In Paper 2 of the SEC exam one task is done in a spreadsheet. You are asked for formulas and functions there, so a correct number that you worked out in your head and typed in is not what the task wants.

## Read a formula from the inside out

::: Bonus for the canteen quiz
? B2 is 64 and C2 is 71. What does =IF(AND(B2>=50, C2>=70), "Star", "Try again") show?
B2>=50: 64 ≥ 50 is true
C2>=70: 71 ≥ 70 is true
AND: both are true, so TRUE
IF: the first value is shown
= Star
:::

IF has three parts, separated by commas: the question, the value for *yes*, the value for *no*. Words need quotation marks. Numbers must not have them, or the sheet treats them as text.

If there are three results, put a second IF where the "no" belongs:

`=IF(B2>=70, "A", IF(B2>=50, "pass", "fail"))`

Start with the highest mark. If you asked >=50 first, a mark of 85 would stop there and never become an A.

## Four families

| What you want | Function | Example |
| add, but only some | SUMIF | total sales of one stall |
| count, but only some | COUNTIF | number of passes |
| average of some | AVERAGEIF | mean mark of 3E1 |
| count what is there | COUNT, COUNTA, COUNTBLANK | numbers, anything, empty |

COUNT and COUNTA are easy to mix up. If a teacher types "absent" instead of a mark, COUNT skips the cell and COUNTA counts it. The difference tells you how many students were away.

::: Count or add?
? B2:B6 holds 63, 33, 67, 70, 92. Compare COUNTIF and SUMIF for ">=65".
the cells that fit are 67, 70 and 92
COUNTIF counts them: 3
SUMIF adds them: 67 + 70 + 92 = 229
= 3 and 229
:::

Note the quotation marks around `">=65"`. The condition is a piece of text. To compare with a cell, join the two with `&`: `=COUNTIF(B2:B6, ">="&D1)`.

## Sharing things out

31 students go on a trip in groups of 4.

- `=QUOTIENT(31, 4)` shows 7, the number of full groups.
- `=MOD(31, 4)` shows 3, the students left over.
- `=CEILING.MATH(31/4, 1)` shows 8, the number of teachers if every group needs one.

The unit above also uses INT, which cuts off the decimal part. It is a real function, but it is not on the list of K349. QUOTIENT does the same work for positive numbers, so learn that one for the exam.

**ROUND changes the value**, while the button for fewer decimals only changes how it looks. If a price is 2.345 and you round it with `=ROUND(B2, 2)`, the sheet goes on calculating with 2.35. After many steps such small jumps add up. Round at the end, not in every step.

## Is it a number at all?

Some things are made of digits and still are not numbers:

- a postal code such as 018956 (the zero in front would vanish)
- a handphone number (you never add two of them)
- a class such as 3E1

A simple test: *does an average of these make sense?* If not, store text. A date is different. The sheet keeps it as a number of days, and that is why `=TODAY()` minus a birthday works.

## Colour that thinks

**Conditional formatting** colours a cell when a rule is true, for example red for all marks below 50. Change the mark to 52 and the red disappears by itself. In the exam you say three things: which cells, which rule, which colour.

## Check like a marker

1. Try your formula on a value that lies exactly on the edge: 50 for a pass mark of 50.
2. Try an empty cell.
3. Estimate. The average of marks between 40 and 90 cannot be 312.

## Rows, columns and a grid of addresses

In an old cinema you find your seat by a letter and a number. A spreadsheet works in the same way: columns have letters, rows have numbers, and C4 is where column C crosses row 4. The letter comes first, always. A **range** is a block of seats: B2:B6 means from B2 down to B6, both included, so five cells.

Whatever begins with `=` is worked out. Whatever does not is only written down. If a cell shows `SUM(B2:B6)` as text, the `=` is missing.

## The four that CBSE wants to see

The Class IX practical list asks for a sheet that uses MIN, MAX, SUM and AVERAGE. Here are the runs of one player in five matches of a school tournament.

| Cell | Match | Runs |
| row 2 | v. Kochi | 34 |
| row 3 | v. Salem | 7 |
| row 4 | v. Hubli | 81 |
| row 5 | v. Warangal | 56 |
| row 6 | v. Nellore | 22 |

| Formula | Result | Meaning |
| =SUM(C2:C6) | 200 | all runs together |
| =AVERAGE(C2:C6) | 40 | 200 ÷ 5 |
| =MAX(C2:C6) | 81 | the best day |
| =MIN(C2:C6) | 7 | the worst day |

Before you trust a sheet, estimate. An average must lie between the smallest and the largest value. If your sheet says 200 for the average, you have summed.

AVERAGE leaves empty cells out, but it counts a 0. A player who did not bat and one who was out for nothing are not the same thing, and the sheet treats them differently. Leave the cell empty for the first.

## IF: the sheet decides

`=IF(question, answer for yes, answer for no)`

With 7 in C3, `=IF(C3>=50, "Fifty", "Play on")` shows Play on. Texts stand in quotation marks, numbers do not. The commas matter; in some language settings the program wants semicolons instead.

::: Two conditions at once
? Test 1 is in B2 (58) and Test 2 in C2 (31). What does `=IF(AND(B2>=33, C2>=33), "Pass", "Try again")` show?
58 is at least 33: true.
31 is at least 33: false.
AND needs both.
= Try again
:::

With OR the same marks would lead to Pass, for one of them is enough. Decide first in plain words what the rule is, then choose the function.

## COUNTIF: how many are there?

`=COUNTIF(C2:C6, ">=50")` gives 2, for 81 and 56. The condition stands in quotation marks, sign included. It counts cells and does not add them. That is the difference between “how many matches with a fifty?” and “how many runs?”.

`=COUNTIF(B2:B40, "Absent")` counts words in the same way. Your class teacher will be interested.

## INT, ROUND and MOD

| Formula | Result | Use |
| =ROUND(46.678, 1) | 46.7 | one place after the point |
| =INT(46.678) | 46 | cuts the decimals of a positive number off |
| =MOD(47, 6) | 5 | what remains after dividing |

::: Buses for the picnic
? 47 students travel in vans with 6 seats. How many vans are full and how many students are left? How many vans are needed?
=INT(47/6) gives 7 full vans.
=MOD(47, 6) gives 5 students over, and they need a van as well.
= 7 full, 5 left over, 8 vans
:::

Rounding 7.83 would also have led to 8. But with 43 students 43/6 is about 7.17, ROUND says 7, and one child stays at the gate. Think about the picnic, not about the function.

## Data types: phone numbers are not numbers

| Column | Type | Reason |
| Runs | number | you add them |
| Date of match | date | you sort by it and count days |
| Name | text | words |
| Mobile number, PIN code | text | nobody adds them |

If you enter the PIN code of a place as a number, nothing bad happens in India, since no PIN begins with 0. A mobile number written with a leading 0 loses it. The rule is simple: if adding two of them makes no sense, store them as text.

## Charts for the lab test

The practical also asks for line, bar, area and pie charts. Choose by the question that the chart should answer.

- **Bar**: Which is larger? Runs in five matches.
- **Line**: How does it change? Temperature through a week.
- **Area**: like a line, when the amount below it matters, such as rain adding up.
- **Pie**: Which share of the whole? How the family spends 100 rupees.

A pie needs parts that make one whole. The runs of five matches can be drawn as a pie, but the temperatures of seven days cannot, since nobody can say what all the degrees together would mean.

Give every chart a title and name both axes. An examiner sees within a second whether that was done.

## Ledger of a week

Keep the pocket money of seven days in a sheet: date, item, amount. Add the total, the average for a day, the largest single expense, and a column with IF that writes “big” from ₹50 upwards. On the eighth day ask yourself which of the four figures surprised you. It is rarely the largest one.

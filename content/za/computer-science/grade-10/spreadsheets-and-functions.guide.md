## The equals sign wakes it up

Type `B2+B3` and Excel shows *B2+B3*. Type `=B2+B3` and it calculates. Everything that is worked out begins with **=**.

A **formula** is what you build yourself: `=C4*D4`. A **function** is a ready-made tool with a name: `=SUM(C4:C9)`. This difference has been asked in theory papers for years.

::: Function or formula?
? `=(B2+B3+B4)/3` and `=AVERAGE(B2:B4)`
= the first is a formula, the second uses a function; the answer is the same
:::

## The ones you need this year

| Function | Question it answers |
| SUM, AVERAGE | altogether? on average? |
| MAX, MIN | highest? lowest? |
| MODE, MEDIAN | most frequent? the middle one? |
| COUNT | how many **numbers**? |
| COUNTA | how many cells are **not empty**? |
| COUNTBLANK | how many are empty? |
| COUNTIF | how many meet a condition? |
| TODAY | which date is it? |
| RANDBETWEEN | a random whole number |

::: Three counts
? A2:A7 holds 45, *absent*, 60, (empty), 72, 60.
COUNT looks for numbers only; COUNTA for anything at all.
= COUNT 4, COUNTA 5, COUNTBLANK 1
:::

## COUNTIF: the quotation marks

`=COUNTIF(B2:B41, ">=30")`: condition in quotation marks, sign included. For a word: `=COUNTIF(C2:C41, "Yes")`. To compare with a *cell* you must glue the sign on: `=COUNTIF(B2:B41, ">=" & E1)`.

On many South African computers Excel wants a **semicolon** instead of the comma, because the comma is our decimal sign: `=COUNTIF(B2:B41; ">=30")`. Look at the yellow hint that appears while you type, and use whichever one it shows. That is also why *7.50* with a point may end up on the left of the cell: the computer takes it for text.

::: Text or number?
? In column D the amounts stand on the left and SUM gives 0.
= They have been entered as text, probably with the wrong decimal sign or with an R typed in front.
:::

Type `250` and choose the **currency format**. Never type the R yourself.

## What the error is telling you

| You see | It means |
| ##### | the column is too narrow |
| #DIV/0! | divided by nothing |
| #NAME? | function misspelt, or quotation marks missing |
| #VALUE! | text where a number is expected |
| #REF! | the cell has been deleted |

::: First aid
? `=AVRAGE(B2:B9)` shows #NAME?
= Correct the spelling: AVERAGE
:::

## Do not count, refer

Bad: `=45+60+72`. Good: `=SUM(B2:B4)`. If one mark changes, the first one is wrong and nobody notices. In the practical paper the instruction is often *“Use a function …”*. Typing in the correct answer gets no mark, even if it is right.

## IF, AND, OR: next year

Many questions above already use IF, AND, OR, ROUND or MOD. The Grade 10 plan does not include them; a simple IF comes in Grade 11 and nested ones in Grade 12. If you understand them now, so much the better: `=IF(B2>=30, "Pass", "Fail")` reads aloud as *if … then … otherwise*.

## The graph

In Term 4 come graphs: **pie** for parts of a whole, **line** for changes over time, **bar and column** for comparing. Without a title and axis labels a graph is a picture without a caption.

## The class shop

For a week count what is sold at your tuckshop (or at the taxi rank): five articles, each day. Enter it, and add totals, the best day, the article sold most, and a graph. Then use COUNTIF to find out on how many days fewer than ten pies were sold. Take the sheet to the person behind the counter with *one* sentence of advice. Did they believe the numbers?

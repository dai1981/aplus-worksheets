## What is a model?

A globe is a model of the earth. A toy train is a model of a train. A **spreadsheet model** copies a piece of the world with numbers and rules, so that you can *play with it*: "What happens if …?"

Let us build one: a car wash for the class trip.

| | A | B |
| **1** | Price per car | 6 |
| **2** | Number of cars | 25 |
| **3** | Cost for soap | 18 |
| **4** | Money earned | `=B1*B2` |
| **5** | **Profit** | `=B4-B3` |

::: Do the math as the sheet does
? Which values stand in B4 and B5?
6 × 25 = 150
150 − 18 = 132
= $150 and $132
:::

Three kinds of cells: **inputs** that you may change (B1 to B3), **formulas** (B4), and the **result** (B5). Color the inputs, and everybody knows where to play.

## Play "what if"

| Change | Profit |
| price 8 instead of 6 | 8 × 25 − 18 = 182 |
| but only 18 cars come then | 8 × 18 − 18 = 126 |
| rain: 5 cars at $6 | 6 × 5 − 18 = 12 |

A higher price is not always better! The model does not tell you how many cars *will* come. But it shows you clearly what depends on it.

::: At least how many cars?
? From how many cars on do you make a profit at $6?
18 ÷ 6 = 3. With 3 cars you are at exactly 0.
= from the 4th car on. The 3 is called the *break-even point*.
:::

If you had typed `=6*25`, you would have to retype every formula for each question. **References make a model out of a table.**

## Functions for ranges

Scores in B2:B6: 14, 9, 20, 9, 13

| Formula | Result |
| `=SUM(B2:B6)` | 65 |
| `=AVERAGE(B2:B6)` | 13 |
| `=MAX(B2:B6)` | 20 |
| `=MIN(B2:B6)` | 9 |
| `=COUNT(B2:B6)` | 5 |
| `=COUNTIF(B2:B6,">10")` | 3 |

::: Empty or zero?
? One more pupil was ill, and cell B7 stays empty. What is =AVERAGE(B2:B7)? And if you type 0 into it?
Empty cells are not counted: 65 ÷ 5. A 0 counts: 65 ÷ 6.
= 13, or about 10.8. Decide which one is fair *before* you type.
:::

## Formulas that move, and one that must not

You sell five things, and on each one there is a 7% tax. The rate stands in E1.

- In D2 you write `=C2*E1`. Copy it down to D3, and it becomes `=C3*E2`. But E2 is empty!
- With dollar signs it stays put: `=C2*$E$1` becomes `=C3*$E$1`.

The $ is like a nail that holds the reference in place.

## Decide in a cell

`=IF(B5>100,"trip is on","keep washing")`

The three parts: *question, what if yes, what if no*. It is the *if – else* that you know from Python, in one line.

## Clean the data first

::: Look before you calculate
? You asked how many minutes your classmates read per day: 20, 15, "about 10," 1500, 25, 20, 20. What do you do?
"About 10" is text, and the sheet leaves it out. 1500 minutes are 25 hours, and that is impossible.
= Turn the text into 10. Ask about the 1500 (perhaps 15 with two zeros too many). Do not just invent something, and write down what you have changed.
:::

**One wild value can spoil an average.** The average of 20, 15, 10, 1500, 25, 20, 20 is 230. Does that describe anybody in the class?

## Is the model any good?

Compare it with real life. Last year at $6 there were 22 cars. The model with 25 is not far off. If reality and model do not fit, improve the *rules*: more cars on Saturday than on Friday? Less when it is cold? To do so again and again is called **refining**.

Remember what every model leaves out. Ours knows nothing about sunburn, tired arms, or a water bill.

**Build it:** make the car wash sheet and add a row "helpers" and a row "profit per helper." Then find a price and a number of cars at which each of 12 helpers brings home at least $10.

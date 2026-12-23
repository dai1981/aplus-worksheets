## Battleships!

"C5!" – "Miss!" If you can play Battleships, then you can read a spreadsheet. Along first, then down.

| | A | B | C |
| **1** | Stall | Sold | Price each |
| **2** | Cakes | 24 | £1 |
| **3** | Plants | 15 | £2 |
| **4** | Books | 40 | £0.50 |

That is the table of the summer fair in Year 4.

::: Read the cells
? What is in a) A3, b) C2, c) B4? d) In which cell is the number of plants?
= a) Plants b) £1 c) 40 d) B3
:::

::: Somebody wrote 2B.
? What is wrong?
= The letter comes first: B2. The letter is the street, the number is the house
:::

## Let the table do the sums

How much money did the cakes bring in? 24 × £1. In D2 we type:

```text
=B2*C2
```

Three strange things:

- It begins with **=**. That means: "Don’t just write it down. Work it out!"
- The little star `*` means *times*. On a keyboard × would look too much like the letter x.
- It says **B2**, not 24.

::: Work out column D
D2 = 24 × £1 = £24
D3 = 15 × £2 = £30
D4 = 40 × £0.50 = £20
£24 + £30 + £20 = £74
= The fair made £74
:::

## Why B2, and not 24?

Then someone finds two more boxes of cakes that were sold: it was not 24, but 30!

::: Compare
? Tom had typed `=24*1`. Amy had typed `=B2*C2`. B2 is now changed to 30. What do they see in D2?
= Tom still sees 24. Amy sees 30 at once. Her formula *looks into the cell*
:::

That is what makes a spreadsheet so strong. Change one number, and everything that hangs on it changes too.

## Four signs

| In maths | On the keyboard | Example with B2 = 12 and C2 = 4 |
| + | + | `=B2+C2` → 16 |
| − | - | `=B2-C2` → 8 |
| × | `*` | `=B2*C2` → 48 |
| ÷ | / | `=B2/C2` → 3 |

::: What does it show?
? B2 is 20 and C2 is 5. a) =B2-C2 b) =B2/C2 c) =B2+5 d) B2+C2
= a) 15 b) 4 c) 25 d) just the words "B2+C2": the = is missing!
:::

## From table to chart

A **bar chart** shows at a glance who is ahead. A **line graph** shows how something changes, for example the temperature through a day.

::: Which chart?
? a) How tall the bean plant is, every Monday. b) How many children come by bus, by car, on foot.
= a) line graph b) bar chart
:::

## Rubbish in, rubbish out

::: Find the oddity
? Heights in Class 4: 131 cm, 128 cm, 1340 cm, 135 cm.
= 1340 cm would be more than 13 metres: taller than two giraffes, one on top of the other! It must be 134. A nought too many
:::

The computer did not complain. It adds up nonsense just as fast as good numbers. So look over your data **before** you draw a chart.

## Try it at home

Make a table of what your family throws away in a week: *paper, plastic, food*. One row for each, one column for each day. Let a formula find the totals. Which one could be smaller next week?

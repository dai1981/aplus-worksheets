## Counting birds from the kitchen window

Every winter, people all over New Zealand sit down for one hour and count the birds in their garden. One garden tells you very little. Thousands of tables, all filled in the **same way**, tell you which birds are doing well.

Here is one garden.

|  | A | B |
| 1 | Bird | How many |
| 2 | tauhou | 14 |
| 3 | sparrow | 23 |
| 4 | tūī | 3 |
| 5 | blackbird | 5 |

::: Read it
? What is in B4? Which cell says *sparrow*?
= 3. A3
:::

## Letter first, then number

**B4** means: go **along** to column B, then **down** to row 4. It is like your seat at the pictures. Say "B, four". Nobody finds "4B" in a spreadsheet.

::: The heading counts too
? There are four birds in the table. Why does the last one stand in row 5?
= Row 1 is the heading
:::

## Let the table do the adding

Type **=** and the computer knows: here comes a sum.

| You type | It shows |
| B2+B4 | the words B2+B4, because the = is missing |
| =B2+B4 | 17 |
| =SUM(B2:B5) | 45 |
| =14+3 | 17, but it never changes again |

::: Why not just type 17?
? A fourth tūī lands. You change B4 to 4. What do the lines in the table above show now?
= =B2+B4 shows 18 and the SUM shows 46, all by themselves. =14+3 still says 17, and now it is **wrong**
:::

The two dots in **B2:B5** mean "from here to there": B2, B3, B4 and B5.

## Keep it tidy

::: Spot the trouble
? Three children fill in one table. One writes *silvereye*, one *tauhou*, one *wax-eye*. All mean the same bird!
= The computer counts three kinds. Choose **one** name before you begin
:::

Put only the number in a number cell. *3 birds* is text, and the computer cannot add text.

## Row or column?

A **row** is everything about one thing: one bird, one pet, one day. A **column** is one kind of fact about all of them.

::: Think
? A pet table has the columns *Name, Animal, Age*. You get a new cat. Do you need a new row or a new column? And if you want to write down the colour of every pet?
= A new row for the cat. A new column for the colour
:::

## Ask it something

A table is only worth making if you ask it a question. Which bird came most? Are there more tūī when the kōwhai is out? You cannot answer the second one with one day. You need a table with **dates**.

## For families

Keep a small table on the fridge for a week: birds, rainfall or minutes to school. Let your child choose the columns, then ask a question that cannot be answered with them. Working out which column is missing teaches more than a perfect table.

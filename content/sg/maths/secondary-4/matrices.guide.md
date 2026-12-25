## A table that you can calculate with

Two school bookshops sell pens, files and notebooks. On Monday:

| | Pens | Files | Notebooks |
| Shop A | 20 | 5 | 12 |
| Shop B | 14 | 8 | 10 |

Leave out the words, keep the brackets, and you have a **matrix**: [[20, 5, 12; 14, 8, 10]]. Its **order** is 2 × 3: first rows, then columns. The meaning is in the position. That is why a matrix with labels in mind is worth more than one that is only calculated.

## Add, subtract, scale

Tuesday’s sales [[18, 6, 9; 11, 4, 15]] can be added, position by position, because the order is the same:

[[20, 5, 12; 14, 8, 10]] + [[18, 6, 9; 11, 4, 15]] = [[38, 11, 21; 25, 12, 25]]

A number in front multiplies **every** element. If prices rise by 8%, multiply the price matrix by 1.08.

## Why is multiplication so strange?

What did shop A take in if a pen costs $2, a file $3 and a notebook $4? 20 × 2 + 5 × 3 + 12 × 4 = $103. You go **along the row** of the quantities and **down the column** of the prices, multiply pairs and add. This is exactly the matrix product:

[[20, 5, 12; 14, 8, 10]] [[2; 3; 4]] = [[103; 92]]

So the rule was not invented to annoy you. It is a shopping bill.

**Row into column.** It works only if the row is as long as the column:

(2 × **3**) times (**3** × 1) gives 2 × 1. The inner numbers must match, the outer ones are the order of the answer.

::: 2 × 2 times 2 × 2
? [[3, −1; 2, 4]] [[5, 0; −2, 6]]
Row 1: 3 × 5 + (−1)(−2) = 17 and 3 × 0 + (−1) × 6 = −6
Row 2: 2 × 5 + 4 × (−2) = 2 and 2 × 0 + 4 × 6 = 24
= [[17, −6; 2, 24]]
:::

## Order matters

AB is usually not BA. Often BA does not even exist: (3 × 1) times (2 × 3) has inner numbers 1 and 2. Check the other way round with the example above and you will get [[15, −5; 6, 26]]. Quite different.

So A^2 means AA, not the squares of the elements:

::: Square
? A = [[1, 2; 0, 3]]. Find A^2.
Row 1: 1 × 1 + 2 × 0 = 1 and 1 × 2 + 2 × 3 = 8
Row 2: 0 and 9
= [[1, 8; 0, 9]]
:::

## Special ones

- **Zero matrix**: all elements 0
- **Identity matrix** I = [[1, 0; 0, 1]]: AI = IA = A. It plays the part of the number 1.
- **Row matrix** and **column matrix**: only one row, only one column

A row of ones adds up: [[1, 1]] [[103; 92]] = [[195]], the income of both shops together. A pretty exam trick.

## Say what it means

Section B questions often end with "Explain what the elements represent". The answer needs a number, an object and a unit.

::: Interpret
? P = [[5, 3; 4, 6]] shows the hours Ali (row 1) and Bala (row 2) worked on weekdays (column 1) and weekends (column 2). Q = [[12; 15]] is the hourly wage in dollars. Find PQ and explain it.
5 × 12 + 3 × 15 = 105 and 4 × 12 + 6 × 15 = 138
= [[105; 138]]. Ali earned $105 in total and Bala $138.
:::

"The total" alone is not enough. Total what, and of whom?

## Unknown elements

Two matrices are equal only if they agree in every position. One matrix equation is therefore several ordinary ones.

::: Find x and y
? [[2, x; y, 1]] [[3; 4]] = [[14; 19]]
6 + 4x = 14, x = 2
3y + 4 = 19, y = 5
= x = 2, y = 5
:::

## Common mistakes

1. Multiplying position by position
2. Column first. Say it aloud: "row, then column".
3. Order given as columns × rows
4. Prices and quantities matched wrongly: pens must meet the price of pens

## Check yourself

1. A is 2 × 3 and B is 3 × 4. Which of AB, BA exist?
2. 2[[1, −3; 0, 5]] − [[4, 1; −2, 3]]
3. [[4, 2]] [[3; −5]]
4. In which order must you multiply a 1 × 3 price matrix with a 3 × 2 matrix of quantities?

*(1: only AB, order 2 × 4. 2: [[−2, −7; 2, 7]]. 3: [[2]]. 4: prices first, giving 1 × 2)*

## A table without words

Two shops sell shirts and caps.

| | Shirts | Caps |
| Shop 1 | 12 | 7 |
| Shop 2 | 9 | 15 |

Leave out the words, and you have a matrix: [[12 7; 9 15]]. Each place still has its meaning. That is why the order matters so much: 7 in the wrong corner would be somebody else's caps.

The size is always "rows × columns". Rows lie flat like the rows in a theater, and columns stand upright like the columns of a temple. A 2 × 3 matrix is flat, a 3 × 2 matrix is tall.

## Adding: place by place

If the first matrix is March and the second one is April, then their sum shows both months. Shirts of Shop 1 go with shirts of Shop 1. So the two matrices must have **exactly the same size**, or some numbers would have no partner.

::: Multiply first, then subtract
? A = [[2 −1; 0 5]] and B = [[3 4; −2 1]]. Find 3A − 2B.
3A = [[6 −3; 0 15]] and 2B = [[6 8; −4 2]].
−3 − 8 = −11, and 0 − (−4) = 4.
= [[0 −11; 4 13]]
:::

## Why is multiplying so strange?

You would expect to multiply place by place as well. But look at what a shop owner needs. Shirts cost $20 and caps cost $8. What did Shop 1 earn? 12 × 20 + 7 × 8 = 296. A whole **row** met a whole **column** of prices.

[[12 7; 9 15]][[20; 8]] = [[296; 300]]

This is matrix multiplication. It always calculates such totals: this many of the first thing plus this many of the second thing.

::: Row by column
? Find [[1 3; −2 4]][[5 0; 2 −1]].
Row 1, column 1: 5 + 6 = 11.
Row 1, column 2: 0 − 3 = −3.
Row 2, column 1: −10 + 8 = −2.
Row 2, column 2: 0 − 4 = −4.
= [[11 −3; −2 −4]]
:::

Move your left finger along the row, and your right finger down the column at the same time. Where row 2 meets column 1, there you write the result. It is easier than it sounds, and after five examples your fingers know it.

## Does it fit?

Write the two sizes next to each other. The **inner** numbers must be equal. The **outer** ones tell the size of the answer.

- 2 × **3** times **3** × 4: fits, and the result is 2 × 4.
- 3 × **2** times **3** × 2: does not fit.

The inner numbers are the length of a row and the length of a column. If they differ, one finger arrives too early.

## AB is not BA

::: Turn it around
? A = [[0 1; 0 0]] and B = [[0 0; 0 1]]. Find AB and BA.
AB: row 1 of A is 0 1, and column 2 of B is 0 1. This gives a 1.
BA: every product is 0.
= AB = [[0 1; 0 0]] and BA = [[0 0; 0 0]]
:::

That is one more surprise: BA is zero, although neither A nor B is. With numbers this can never happen. So be careful with habits from algebra. (A + B)^2 is A^2 + AB + BA + B^2, and you must not write 2AB.

What stays true: A(BC) = (AB)C, and A(B + C) = AB + AC.

And A^2 means A × A. It does **not** mean that you square each number.

## The matrix that does nothing

[[1 0; 0 1]] is the identity matrix I. Multiply with it, and nothing changes, just as with the number 1. Try it with your fingers: the 1 picks up one number, and the 0 throws the other one away.

## Pictures that turn

A point (x, y) can be written as a column. Now multiply it from the left.

| Matrix | What it does to the picture |
| [[−1 0; 0 1]] | mirror, left and right |
| [[2 0; 0 2]] | twice as large |
| [[0 −1; 1 0]] | a quarter turn to the left |

::: Turn a point
? Where does the point (3, 1) go with the matrix [[0 −1; 1 0]]?
0 × 3 − 1 × 1 = −1.
1 × 3 + 0 × 1 = 3.
= (−1, 3)
:::

!geo O=0,0 -P=3,1 -Q=-1,3 OP>>:(3,1) OQ>>:(−1,3) <POQ | The arrow has made a quarter turn.

Every time a figure in a game turns its head, thousands of points are multiplied by such a matrix, sixty times per second. The graphics card in a computer is mainly a machine for multiplying matrices.

And now you also understand why AB is not BA. Turn first and then mirror, or mirror first and then turn: try it with your hand. It ends up differently.

## Next month's customers

There are two pizza places. Each month, 80 percent of Anna's customers stay with her and 20 percent go to Ben. Of Ben's customers, 70 percent stay and 30 percent go to Anna. In the beginning, each has 500.

::: One month later
? Find [[0.8 0.3; 0.2 0.7]][[500; 500]].
Anna: 400 + 150 = 550.
Ben: 100 + 350 = 450.
= 550 and 450
:::

Multiply again for the month after: 575 and 425. If you go on, the numbers settle at 600 and 400, and then nothing changes any more, although people still move back and forth. A search engine ranks websites with the same idea, only with a matrix that has billions of rows.

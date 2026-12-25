## Tables in the canteen

One square table seats 4 pupils. Push two together in a row: 6 seats. Three: 8 seats. How many tables in a row do you need for 50 pupils? Drawing them all would take long. A formula takes two lines.

!draw 360 90 ; r 20 36 26 26 #f6d48c 0 ; o 33 24 6 B ; o 33 74 6 B ; o 8 49 6 B ; o 58 49 6 B ; r 100 36 26 26 #f6d48c 0 ; r 126 36 26 26 #f6d48c 0 ; o 113 24 6 B ; o 139 24 6 B ; o 113 74 6 B ; o 139 74 6 B ; o 88 49 6 B ; o 164 49 6 B ; r 212 36 26 26 #f6d48c 0 ; r 238 36 26 26 #f6d48c 0 ; r 264 36 26 26 #f6d48c 0 ; o 225 24 6 B ; o 251 24 6 B ; o 277 24 6 B ; o 225 74 6 B ; o 251 74 6 B ; o 277 74 6 B ; o 200 49 6 B ; o 302 49 6 B | 4, 6, 8 … Each new table brings 2 more seats.

**See the structure:** each table has 2 seats (top and bottom), and there are always 2 more at the ends. So n tables have 2n + 2 seats. For 50 seats: 2n + 2 = 50, n = 24.

## Two kinds of rule

- **Term to term:** "add 2". Good for the next number, bad for the 100th.
- **By position:** T_n = 2n + 2. It takes you anywhere at once.

## Constant difference

If the difference is always d, the formula begins with dn. Then compare with the first term.

::: Find T_n
? 7, 11, 15, 19, …
Difference 4, so 4n + c
n = 1: 4 + c = 7, c = 3
= T_n = 4n + 3
:::

::: Falling
? 20, 17, 14, 11, …
Difference −3: −3n + 23
= T_n = 23 − 3n
:::

::: Does 150 belong to 7, 11, 15, …?
? 4n + 3 = 150
4n = 147, n = 36.75
= No, n must be a positive integer
:::

**Why does dn work?** From the first to the nth term you make n − 1 jumps of d. So T_n = T_1 + (n − 1)d. Expand it, and the coefficient of n is d.

## When the differences change

| n | 1 | 2 | 3 | 4 | 5 |
| T_n | 1 | 4 | 9 | 16 | 25 |
| squares moved by 2 | 3 | 6 | 11 | 18 | 27 |

The last row is n^2 + 2. Know these by sight:

- squares: 1, 4, 9, 16, 25: n^2
- cubes: 1, 8, 27, 64: n^3
- triangular numbers: 1, 3, 6, 10, 15: {n(n + 1)//2}
- powers of 2: 1, 2, 4, 8, 16: each term is doubled

::: Triangular numbers explained
? Why {n(n + 1)//2}?
Lay two equal staircases together, one upside down: a rectangle with n rows and n + 1 columns.
Half of it is one staircase.
= {n(n + 1)//2}
:::

::: Look at the factors
? 2, 6, 12, 20, 30, …
1 × 2, 2 × 3, 3 × 4, 4 × 5, 5 × 6
= T_n = n(n + 1)
:::

## Patterns of equations

O-Level papers often show lines like these:

- line 1: 1 × 3 + 1 = 4
- line 2: 2 × 4 + 1 = 9
- line 3: 3 × 5 + 1 = 16

Line n: n(n + 2) + 1 = (n + 1)^2. Go column by column, and ask what each number has to do with the line number. The last part usually asks for a certain line, such as the one with 400 on the right: (n + 1)^2 = 400, line 19.

## Explain, not only guess

A formula from four numbers is a guess. A formula from the **structure** is a proof. Take a border of square tiles around a square pond with side n. You may count 4n + 4 (four sides and four corners), or 4(n + 1), or (n + 2)^2 − n^2. All three agree. Can you see each one in the picture?

A warning: join points on a circle in all ways. The circle is cut into 1, 2, 4, 8, 16 regions for 1 to 5 points. For 6 points everyone expects 32. It is 31!

## Check yourself

1. T_n for 5, 12, 19, 26, …
2. Which term of this sequence is 250?
3. T_n for 0, 3, 8, 15, 24, …
4. The sum of the first n odd numbers?

*(1: 7n − 2. 2: the 36th. 3: n^2 − 1. 4: n^2)*

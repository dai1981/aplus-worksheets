## First the row, then the column

!draw 330 170 ; t 122 20 "0" 14 ; t 172 20 "1" 14 ; t 222 20 "2" 14 ; t 272 20 "3" 14 ; t 78 56 "0" 14 ; t 78 101 "1" 14 ; t 78 146 "2" 14 ; r 97 30 50 42 #fff+K ; r 147 30 50 42 #fff+K ; r 197 30 50 42 #fff+K ; r 247 30 50 42 #fff+K ; r 97 75 50 42 #d7efdf+K ; r 147 75 50 42 #d7efdf+K ; r 197 75 50 42 #fbc97f+K ; r 247 75 50 42 #d7efdf+K ; r 97 120 50 42 #fff+K ; r 147 120 50 42 #fff+K ; r 197 120 50 42 #fff+K ; r 247 120 50 42 #fff+K ; t 122 57 "3" 16 ; t 172 57 "8" 16 ; t 222 57 "1" 16 ; t 272 57 "5" 16 ; t 122 102 "9" 16 ; t 172 102 "2" 16 ; t 222 102 "7" 16 ; t 272 102 "4" 16 ; t 122 147 "6" 16 ; t 172 147 "0" 16 ; t 222 147 "8" 16 ; t 272 147 "2" 16 ; t 35 101 "row 1" 14 | m[1][2] is 7. The whole green line is m[1], an ordinary array.

A 2D array is an **array of arrays**. Everything else follows from this:

- number of rows: `m.length`
- number of columns: `m[0].length`
- one whole row: `m[1]`, of the type int[]

::: Without counting
? `int[][] g = new int[5][8];` How many elements? The last element? g.length? What is in g[4][0]?
= 40, g[4][7], 5, and 0 (default value)
:::

## Two directions

```java
int[][] m = {{3, 8, 1, 5}, {9, 2, 7, 4},
             {6, 0, 8, 2}};
for (int r = 0; r < m.length; r++) {
    for (int c = 0; c < m[0].length; c++) {
        System.out.print(m[r][c] + " ");
    }
}
System.out.println();
for (int c = 0; c < m[0].length; c++) {
    for (int r = 0; r < m.length; r++) {
        System.out.print(m[r][c] + " ");
    }
}
---
3 8 1 5 9 2 7 4 6 0 8 2
3 9 6 8 2 0 1 7 8 5 4 2
```

The first is **row-major** (like reading), the second **column-major**. Only the order of the for lines has changed. *m[r][c]* stays the same in both.

With for-each: the outer variable is a whole *row*.

```java
int[][] m = {{3, 8, 1, 5}, {9, 2, 7, 4}};
int sum = 0;
for (int[] row : m) {
    for (int x : row) {
        sum += x;
    }
}
System.out.println(sum);
---
39
```

::: The most frequent error
? In a 3 × 4 array: `for (int r = 0; r < m[0].length; r++)`, and inside it `m[r][c]`
r goes up to 3, but there are only rows 0 to 2.
= ArrayIndexOutOfBoundsException. With a square array the mistake would not even be noticed! So always test with a non-square one.
:::

## One row, one column

| Sum of | Loop over | Term |
| row 1 | c, up to `m[0].length` | `m[1][c]` |
| column 2 | r, up to `m.length` | `m[r][2]` |
| main diagonal | i, up to `m.length` | `m[i][i]` |
| other diagonal | i | `m[i][m.length - 1 - i]` |

What stays *fixed* stands as a number, what moves as a variable.

::: The best row
? Which row has the largest sum? Where must `int sum = 0;` stand?
A fresh sum for each row: inside the outer loop, in front of the inner one.
= Outside, the sums of all rows would run together.
:::

```java
int[][] m = {{3, 8, 1, 5}, {9, 2, 7, 4},
             {6, 0, 8, 2}};
int best = 0;
int bestSum = -1;
for (int r = 0; r < m.length; r++) {
    int sum = 0;
    for (int c = 0; c < m[r].length; c++) {
        sum += m[r][c];
    }
    if (sum > bestSum) {
        bestSum = sum;
        best = r;
    }
}
System.out.println(best + " " + bestSum);
---
1 22
```

(−1 as a starting value is fine only because no sum is negative here. In general take the sum of the first row, or Integer.MIN_VALUE.)

## Neighbors

A field m[r][c] has the neighbors above (r − 1), below (r + 1), left (c − 1), right (c + 1). At the edge some of them are missing. The check must come **first**:

`if (r > 0 && m[r - 1][c] == 1)`

With the parts turned around it crashes. Short-circuit evaluation helps you only in the right order.

## FRQ 4: a grid of objects

> # The task
> A Theater has a Seat[][] seats. Seat has isFree(). Write a method findPair() that returns the row number of the first row with two free seats next to each other, or −1 if there is none.

1. *First row* → row-major, and return at once when found
2. *Next to each other* → c and c + 1, so `c < seats[r].length - 1`
3. *None* → `return -1` only **after both loops**

```java norun
public int findPair() {
  for (int r = 0; r < seats.length; r++) {
    for (int c = 0;
         c < seats[r].length - 1; c++) {
      if (seats[r][c].isFree()
          && seats[r][c + 1].isFree()) {
        return r;
      }
    }
  }
  return -1;
}
```

::: Where does it go wrong?
? Someone writes `else return -1;` in the inner loop.
= After the very first pair of seats the search is over. "Nowhere" can be known only when everything has been seen.
:::

::: Turn the index around
? A cinema numbers its seats 1, 2, 3 … row by row, with 8 per row. In which r and c is seat number 21?
Start at 0: 20. Then `20 / 8` and `20 % 8`
= row 2, column 4
:::

**Take it further:** write *transpose*: rows become columns. A 2 × 3 array becomes a 3 × 2 array: `t[c][r] = m[r][c]`. What size must the new array have? And when can you do it without a second array?

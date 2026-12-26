## Row 7, seat C

On a bus ticket there are two coordinates. One tells you how far to walk, the other where to sit. A two-dimensional array is a bus: `seat[row][column]`, **row first**. Both count from 0.

```java
int[][] seat = {
  {1, 1, 0, 1},
  {0, 1, 1, 1},
  {1, 0, 0, 1}
};
System.out.println(seat[0][2]);
System.out.println(seat.length);
System.out.println(seat[0].length);
---
0
3
4
```

1 is taken, 0 is free. `seat.length` counts the rows. `seat[0].length` counts the seats in the first row.

## It is an array of arrays

`seat[1]` is a complete row: `{0, 1, 1, 1}`. This explains a lot. It explains why the number of columns is the length of **a row**. And it explains how the enhanced loops are written:

```java
int[][] seat = {{1, 1, 0, 1}, {0, 1, 1, 1}, {1, 0, 0, 1}};
int free = 0;
for (int[] row : seat) {
  for (int s : row) {
    if (s == 0) free++;
  }
}
System.out.println(free);
---
4
```

First take a row, then the seats in it.

## Two ways to walk

| Row by row | Column by column |
| outer loop: rows | outer loop: columns |
| like reading a page | like checking the window seats from front to back |

In both cases the access is `seat[r][c]`. Only the **order of the loops** changes, not the order of the brackets.

::: Sales of three stalls
? Rows are stalls, columns are the days Mon to Fri. How do you get Friday’s total?
the day stays: column 4
the stall changes: `r` from 0 to 2
= `for (int r = 0; r < sales.length; r++) sum += sales[r][4];`
:::

Say before each loop: *What stays the same? What changes?* What changes gets the loop.

## Table with a border

```java
int[][] sales = {{300, 450}, {200, 250}, {500, 100}};
for (int r = 0; r < sales.length; r++) {
  int sum = 0;
  for (int c = 0; c < sales[r].length; c++) {
    System.out.print(sales[r][c] + "\t");
    sum += sales[r][c];
  }
  System.out.println("= " + sum);
}
---
300	450	= 750
200	250	= 450
500	100	= 600
```

`sum` is declared **inside** the outer loop so that each stall begins at zero. If it stood outside, the second stall would inherit the money of the first.

## Neighbors on a map

In games and maps you look at the field on the left, on the right, above and below: `[r][c-1]`, `[r][c+1]`, `[r-1][c]`, `[r+1][c]`. At the edge one of them does not exist. Test **first** whether the neighbor is inside: `if (r > 0 && map[r - 1][c] == 1)`. Thanks to short-circuit evaluation, Java never touches row −1.

## Not every row must be equal

`int[][] steps = {{1}, {2, 3}, {4, 5, 6}};` is legal. That is one more reason for `sales[r].length` instead of `sales[0].length`: the first asks the row in which you are standing.

## Your classroom as an array

Draw your seating plan, number rows and columns from 0, and write a 1 for everyone with glasses. Then let a classmate find by loop: how many in the front row? In which column are the most? Where are two of them side by side?

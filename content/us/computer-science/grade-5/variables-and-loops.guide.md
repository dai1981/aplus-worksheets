## Do not run the program in your head

Your head is too small for it. Take a pencil. A **trace table** has one column for each variable and one row for each step. It is the best tool that a programmer has, and it costs nothing.

```blocks
set total to 10
set n to 1
repeat 4
  change total by n
  change n by 1
say total
```

| Round | total | n |
| start | 10 | 1 |
| 1 | 11 | 2 |
| 2 | 13 | 3 |
| 3 | 16 | 4 |
| 4 | 20 | 5 |

The sprite says **20**. Look at round 2: total grows by the n that is there *at this moment* (2). Only after that n becomes 3.

::: Swap the two lines
? What if *change n by 1* comes first in the loop?
n is 2, 3, 4, 5 when it is added.
10 + 2 + 3 + 4 + 5 = 24
= 24. The order inside the loop matters!
:::

## Three jobs for a variable in a loop

| Job | Start value | In the loop |
| **counter**: how many times? | 0 | change by 1 |
| **total**: how much together? | 0 | change by the new number |
| **best so far** | the first number | if the new one is bigger, set it |

::: Which job?
? A game asks five questions. You want to know (a) how many were right and (b) the longest time for one answer.
= (a) a counter that goes up only *if* the answer is right. (b) a "best so far."
:::

**The start value goes *before* the loop.** If *set total to 0* is inside, the total is wiped out in every round. In the end you have only the last number.

## A shortcut for simple loops

If the same number is added each time, you need no table:

**end = start + rounds × change**

::: Use it
? set lives to 3, repeat 7: change lives by 2. And: set water to 50, repeat 6: change water by −8.
3 + 7 × 2 = 17
50 − 6 × 8 = 2
= 17 lives; 2 units of water
:::

::: Use it backward
? points starts at 8. After a loop with *change points by 5* it is 33. How many rounds?
33 − 8 = 25 and 25 ÷ 5 = 5
= 5 rounds
:::

## Three kinds of loops

- **repeat 10:** you know the number *before* you begin.
- **repeat until …:** you know only *when* it is over. "Until the glass is full."
- **forever:** never over (a clock, a game that watches the keys).

```blocks
set money to 0
set weeks to 0
repeat until money > 40
  change money by 7
  change weeks by 1
say weeks
```

::: How many weeks must you save?
? Go around the loop until it stops.
7, 14, 21, 28, 35, 42. Now 42 > 40.
= 6 weeks
:::

**The endless loop.** If *change money* were missing, money would stay 0. The loop would never end. The computer "hangs." Something inside the loop must bring you closer to the end!

## Nested loops with a variable

```blocks
set stars to 0
repeat 3
  repeat 5
    change stars by 1
  say stars
```

::: What does the sprite say?
? It speaks three times.
After each outside round 5 more.
= 5, 10, 15. If *say* stood below both loops, you would hear only 15.
:::

## Find the bug

Kim wants to add the numbers from 1 to 5 (that is 15). Her program: *set sum to 0, set n to 0, repeat 5: change sum by n, change n by 1.* She gets 10.

::: Help her
? Trace it: which numbers were added?
0 + 1 + 2 + 3 + 4 = 10
= n started too early. Set n to 1, or put *change n by 1* before *change sum by n*.
:::

This kind of mistake is so common that it has its own name: **off by one**. You meet it when you count fence posts, days between two dates, or the seats from row 3 to row 9. *(How many rows are that? 7.)*

## Try it

Write a program for this old story: A king promised a man one grain of rice for the first square of a chessboard, 2 for the second, 4 for the third, and so on. How many grains are on square 10? Which start value do you need, and what happens in each round? *(Start with 1 and double it 9 times: 512.)*

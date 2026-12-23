## Savings in a jam jar

There are £10 in the jar. Every Saturday you put in £3. How much is there after 6 weeks?

```blocks
set jar to 10
repeat 6
  change jar by 3
say jar
```

::: Two ways to the answer
Step by step: 10, 13, 16, 19, 22, 25, 28
All at once: 10 + 6 × 3 = 28
= £28
:::

The second way is a rule: **start + times × change**. Good for checking!

::: Use the rule
? *set x to 50. repeat 8: change x by −4.*
50 + 8 × (−4) = 50 − 32 = 18
= 18
:::

## When the change changes

```blocks
set total to 0
set n to 1
repeat 5
  change total by n
  change n by 1
say total
```

Now the simple rule is no help. Make a **trace table**.

| Turn | total before | n | total after |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 2 | 3 |
| 3 | 3 | 3 | 6 |
| 4 | 6 | 4 | 10 |
| 5 | 10 | 5 | 15 |

::: What does it work out?
1 + 2 + 3 + 4 + 5 = 15
= The sum of the numbers from 1 to 5. 1, 3, 6, 10, 15 are the **triangular numbers**
:::

::: Swap two lines
? What if *change n by 1* comes **before** *change total by n*?
2 + 3 + 4 + 5 + 6 = 20
= 20. The order inside the loop matters
:::

## The most expensive chessboard

An old story: a king wants to reward a wise man. "Put **one** grain of rice on the first square of the chessboard, two on the second, four on the third, always double." The king laughs.

```blocks
set grains to 1
repeat 9
  set grains to grains * 2
```

::: How many on the 10th square?
1 → 2 → 4 → 8 → 16 → 32 → 64 → 128 → 256 → 512
= 512
:::

On the 21st square there are more than a million. For the 64th all the rice in the world would not be enough. That is how quickly doubling grows. A loop shows you, without your having to count grains.

## Say it in the loop, or after it?

```blocks
set a to 0
repeat 3
  change a by 5
  say a
```

::: Compare
? What do you see here? And if *say a* stands under the loop, outside?
= inside: 5, 10, 15; outside: only 15
:::

## Set in the wrong place

```blocks
repeat 4
  set score to 0
  change score by 10
```

::: Why is the score only 10 in the end?
= In each turn it is set back to 0. *set score to 0* must be **before** the loop
:::

If a result is too small, first look for a *set* that has crept into the loop.

## How often do you have to turn?

::: Until it is full
? A 100-litre bath. 12 litres come out of the tap every minute. *set water to 0. repeat until water > 99: change water by 12.* How often does the loop run?
12 × 8 = 96, not yet; 12 × 9 = 108
= 9 times. In the end it says 108: the last bit runs over the edge
:::

::: Never-ending
? *set n to 1. repeat until n = 10: change n by 2.*
1, 3, 5, 7, 9, 11 … it jumps over the 10
= It runs for ever. Safer: *repeat until n > 9*
:::

## A times table machine

::: Write it
? The program should ask for a number, and then say its first 12 multiples.
= *ask "Which number?" set step to answer. set x to 0. repeat 12: change x by step, say x for 1 second*
:::

::: Test it with 7
= 7, 14, 21 … 84. If it begins with 0, then *say* comes too early. If it stops at 77, one turn is missing
:::

Then make it better: let it ask *you*, and count how many of the twelve you get right.

## Be the computer, slowly

A program prints 21 and you expected 15. Reading the code again will not help much, because you read what you *meant* to write. A trace table forces you to read what is really there. You play the processor: one line at a time, no guessing, no skipping.

## How to draw it

Give every variable its own column. If the program prints, add a column "output". For a while loop a column for the condition is worth the space.

```py
n = 13
count = 0
while n > 1:
  if n % 2 == 0:
    n = n // 2
  else:
    n = n - 1
  count = count + 1
print(count)
---
5
```

| n | count | n > 1? |
| 13 | 0 | True |
| 12 | 1 | True |
| 6 | 2 | True |
| 3 | 3 | True |
| 2 | 4 | True |
| 1 | 5 | False, stop |

One row for one round. Read the last row aloud: "n is 1, count is 5, the question is false, so print 5."

Notice the final check. A while loop looks at its condition **one more time** than it runs the body. Here the body ran 5 times and the question was asked 6 times.

## for loops: write the list first

`range(1, 7)` is the most expensive bracket in the exam. Before anything else, write down which values i takes.

| In the program | Values of i |
| range(5) | 0 1 2 3 4 |
| range(1, 7) | 1 2 3 4 5 6 |
| range(2, 12, 3) | 2 5 8 11 |
| range(10, 0, -4) | 10 6 2 |

The stop value itself never appears.

::: The last number printed
? for i in range(2, 12, 3): print(i * 4)
i takes 2, 5, 8, 11
the last i is 11
11 × 4 = 44
= 44, not 48
:::

## "After the line has run"

Many questions ask for a value in the middle, such as *x when i = 3, after the line inside the loop has run*. Two traps lie here.

First, i = 3 is not always the third round. With `range(1, 6)` it is, with `range(6)` it is the fourth.

Second, *before* and *after* the line are different moments.

::: Halfway through
? x = 1, then for i in range(1, 6): x = x * 2 + 3. What is x when i = 3, after the line?
i = 1: 1 × 2 + 3 = 5
i = 2: 5 × 2 + 3 = 13
i = 3: 13 × 2 + 3 = 29
= 29. Before the line it was still 13.
:::

On the right-hand side of `=` you always use the **old** value. Only then is the new one stored.

## Swapping two values

What does this do?

```py
a = 8
b = 3
a = b
b = a
print(a, b)
---
3 3
```

| Line | a | b |
| a = 8, b = 3 | 8 | 3 |
| a = b | 3 | 3 |
| b = a | 3 | 3 |

The 8 disappeared in the third line. You need a third place to keep it for a moment, like pouring two drinks into each other’s cups: `temp = a`, `a = b`, `b = temp`.

## Finding the bug

A trace table shows you *where* it goes wrong. Write what you expected next to what you get. The first row that differs points at the guilty line.

The program should average three marks: 60, 70, 80.

```py
marks = [60, 70, 80]
total = 0
for m in marks:
  total = m
print(total / 3)
---
26.666666666666668
```

Expected totals: 60, 130, 210. Found: 60, 70, 80. The second row already differs, so look at the line that changes total. It should be `total = total + m`.

This is a **logic error**. Python does not complain. Only your table does.

## Three habits

1. Cover the lines below with a piece of paper so that you cannot run ahead.
2. Write a value down when it *changes*, never earlier.
3. Trace with small numbers. If a loop runs 100 times, change it to 4 for the test.

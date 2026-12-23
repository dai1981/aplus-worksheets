## Be slower than the computer

When a program does something strange, most people stare at the code and see what they *wanted* to write. A trace table forces you to see what is really there. You only need a pencil.

**The rules:**

1. One column for each variable, one for each condition, one for the output.
2. Write a new row only when something *changes*.
3. Read only **one line at a time**. Never "I know what this does."
4. Old values are gone. Always use the last one in the column.

## A complete example

```py n
a = 3
b = 10
while a < b:
    a = a + 2
    b = b - 1
print(a, b)
---
9 7
```

| Line | a | b | a < b? | Output |
| 1 | 3 | | | |
| 2 | | 10 | | |
| 3 | | | true | |
| 4 | 5 | | | |
| 5 | | 9 | | |
| 3 | | | true | |
| 4 | 7 | | | |
| 5 | | 8 | | |
| 3 | | | true | |
| 4 | 9 | | | |
| 5 | | 7 | | |
| 3 | | | **false** | |
| 6 | | | | 9 7 |

Look at the last round: after line 4, a is already 9 and b is still 8. The loop does *not* stop there. The question is asked only in line 3.

## Shorter: one row per round

With practice you put a whole round into one row. This is what most tests expect.

```py
x = 4
for i in range(1, 5):
    x = x * 2 + 2
```

| i | x |
| start | 4 |
| 1 | 10 |
| 2 | 22 |
| 3 | 46 |
| 4 | 94 |

::: Read the question carefully
? What is x (a) when i is 2, *after* the line in the loop? (b) *before* it?
= (a) 22 (b) 10
:::

## Nested loops

The inner loop variable starts anew each time.

```py
c = 0
for i in range(1, 4):
    for j in range(i):
        c = c + 1
print(c)
---
6
```

| i | j takes | c afterward |
| 1 | 0 | 1 |
| 2 | 0, 1 | 3 |
| 3 | 0, 1, 2 | 6 |

Here the number of inner rounds *grows*. So 3 × 3 = 9 would be wrong.

## Find the bug with a table

This program should print the average of the numbers. For 4, 8, 6 it should be 6.

```py n
nums = [4, 8, 6]
total = 0
for v in nums:
    total = total + v
    avg = total / 2
print(avg)
---
9.0
```

| v | total | avg |
| 4 | 4 | 2.0 |
| 8 | 12 | 6.0 |
| 6 | 18 | 9.0 |

::: What does the table tell us?
? Which column is right, and which one not?
*total* grows as it should: 4, 12, 18. But 18 is divided by 2 and not by 3.
= Line 5 must be *total / len(nums)*. And it belongs *behind* the loop, for it is needed only once.
:::

## From flowchart to table

!chart Start ; n_=_20 ; loop n_>_5? => print_n,_then_n_=_n_−_6 ; End | Here, too: one row for each trip around the loop.

::: What is printed?
? Trace it.
20 > 5 yes: 20, n = 14. Then 14, n = 8. Then 8, n = 2. 2 > 5 no.<!--wrong-->
= 20, 14, 8. In the end n is 2, but it is not printed.
:::

## Pseudocode

You can plan without caring about commas and colons:

```text
best ← first number
FOR EACH number v IN the list
    IF v > best THEN
        best ← v
OUTPUT best
```

Pseudocode belongs to no language. Therefore no computer runs it, but *every* programmer can read it. And a trace table works on it just as well.

## When is it finished?

*Do we have to trace all 1,000 rounds?* No. Do three or four, and look for a **pattern**.

::: The pattern
? s = 0; for i in range(1, 1001): s = s + 4
After 1 round 4, after 2 rounds 8, after 3 rounds 12: always 4 × i.
= 4 × 1,000 = 4,000
:::

Then test the *first* and the *last* round by hand. That is where the mistakes sit.

**Modern trace tables:** the *debugger* of your IDE does the same thing. Set a breakpoint, go line by line, and watch the variables. If you can trace on paper, you will understand it at once.

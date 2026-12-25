## The detective's notebook

A good detective writes down everything, even what seems obvious. The culprit is often in a line that everybody thought was clear. A **trace table** is the notebook for programs: one column for each variable, one line for each change.

```py
a = 3
b = 10
while a < b:
    a = a + 4
    b = b + 1
print(a, b)
---
15 13
```

| Line | a | b | a < b? |
| start | 3 | 10 | true |
| round 1 | 7 | 11 | true |
| round 2 | 11 | 12 | true |
| round 3 | 15 | 13 | false |

::: Before you read on
? How often was the question asked? How often was the loop run?
= Asked 4 times, run 3 times. The last question is the one that lets it out
:::

## Three rules

1. **One line at a time.** Do not skip because you "can see what it does".
2. Write down a value **only when it changes**, at just that line.
3. **Output gets its own column.**

## Order matters

```py
x = 2
y = 5
for i in range(3):
    x = x + y
    y = x - y
    print(x, y)
---
7 2
9 7
16 9
```

::: The trap
? In round 1, which x does the second line use: 2 or 7?
= 7, because x has just been changed. Whoever takes the 2 gets y = −3
:::

## Selection in the loop

```text
n ← 6
steps ← 0
WHILE n > 1
    IF n MOD 2 = 0 THEN
        n ← n DIV 2
    ELSE
        n ← 3 × n + 1
    END IF
    steps ← steps + 1
END WHILE
OUTPUT steps
```

::: Do it
? Write down n after each round.
= 3, 10, 5, 16, 8, 4, 2, 1. So steps = 8
? Try n = 7.
= 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1: 16 steps
:::

Nobody knows for certain whether it comes to 1 for **every** number. Mathematicians have been trying to prove it since the 1930s, and you have just done the experiment.

## Finding a bug with it

This should work out the average of the numbers in a list:

```py
values = [4, 8, 6]
total = 0
for v in values:
    total = total + v
    average = total / 2
print(average)
---
9.0
```

::: What does the notebook say?
? The average of 4, 8 and 6 is 6. Trace *total* and *average*.
= total: 4, 12, 18. average: 2, 6, 9. In round 2 it was right by chance! It divides by 2 and not by the number of values. And the line belongs after the loop
? How do you mend it?
= *average = total / len(values)*, without the indent
:::

A test that is right by chance is worse than no test. Never test with only one example.

## Flowcharts can be traced too

!chart Start ; count_←_0 ; /Input_mark ; ?mark_≥_50? => count_←_count_+_1 => Do_nothing ; /Output_count ; End

::: Three marks
? The marks 50, 49 and 80 come one after the other. But what is wrong?
= There is no arrow back. It reads **one** mark and stops: output 1. The trace shows it at once
:::

## Let the computer do it

Write *print(i, total)* into the loop, and you have a trace table for nothing. Most programming environments also have a **debugger** that goes from line to line. But in an exam there is only paper, and whoever can do it on paper understands what the debugger shows.

## At home

Trace something with money: a loan of $500, each month 2% is added, and then you pay back $50. After how many months are you done? How much did you pay altogether? (Take the trace to the end. It surprises most people that it is not ten.)

## Try it yourself

1. `p = 1` and then `for k in range(1, 6): p = p * k`. Trace p.
2. What changes with *p = 0* at the start?
3. Write a five-line program for a friend with one trap in it. If they fall in, explain it with the table and not with words.

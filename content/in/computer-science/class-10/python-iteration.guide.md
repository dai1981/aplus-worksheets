## One hundred and eight beads

A mala has 108 beads. Whoever counts with it does the same small thing 108 times, and the fingers know when it is finished. Nobody would write down the instruction 108 times. In programming, repeating is called **iteration**, and Python has two kinds of it. If you know **how often**, take `for`. If you only know **until when**, take `while`.

| Situation | Loop |
| print the table of 7 up to 10 | for |
| ask again until the PIN is right | while |
| go through all the names on a list | for |
| fill the tank until it is full | while |

## range: the last number stays outside

```py
for i in range(5):
    print(i, end=" ")
print()
for i in range(2, 7):
    print(i, end=" ")
print()
for i in range(10, 0, -3):
    print(i, end=" ")
---
0 1 2 3 4 
2 3 4 5 6 
10 7 4 1 
```

`range(start, stop, step)` begins at start and never reaches stop. If start is missing, it is 0. How many rounds are there with step 1? Simply stop − start: `range(2, 7)` makes five.

::: Tables without the end
? Ila wants the table of 6 up to 60 and writes `for i in range(1, 10): print(6 * i)`. What is missing?
i runs from 1 to 9, for 10 stays outside.
The last line shows 54.
= 60 is missing; it must be range(1, 11)
:::

This slip is so common that it has a name: the **off-by-one error**.

## The collecting box

A sum over many numbers always has the same three parts: an empty box **before** the loop, one line **in** the loop that puts something in, and the result **after** it.

```py
total = 0
for i in range(1, 6):
    total = total + i * i
print(total)
---
55
```

That was 1 + 4 + 9 + 16 + 25. For a product the box must begin with 1, since 0 times anything remains 0.

| Mistake | What you see |
| `total = 0` stands in the loop | only the last value |
| `print` stands in the loop | a growing list of partial sums |
| the box is missing | NameError in the first round |

## while: somebody must move the hand

```py
n = 84
steps = 0
while n % 2 == 0:
    n = n // 2
    steps = steps + 1
print(n, steps)
---
21 2
```

The condition is asked before every round, also before the first. If it is False at once, the loop does not run at all.

Follow a while loop with a table. It costs a minute and saves your marks.

| Before the round | n | n % 2 == 0? |
| 1st | 84 | True |
| 2nd | 42 | True |
| 3rd | 21 | False, stop |

If nothing in the loop changes the condition, it runs for ever. On the screen the cursor blinks and the fan grows louder. Ctrl+C stops it. Ask before each while: *Which line brings it closer to the end?*

::: Below zero
? `n = 40`, then `while n > 0: n = n - 7`, then `print(n)`. What is shown?
40, 33, 26, 19, 12, 5: all more than 0, so it goes on.
5 − 7 = −2, and −2 > 0 is False.
= −2, not 5: the value after the loop is the one that ended it
:::

## A loop within a loop

A calendar has weeks, and each week has days. The inner loop runs through completely in **each** round of the outer one.

```py
for row in range(1, 5):
    for col in range(row):
        print("*", end=" ")
    print()
---
* 
* * 
* * * 
* * * * 
```

Outside 4 rounds, inside 1, 2, 3 and then 4: together 10 stars. If the inner number does not depend on the outer one, just multiply: `range(3)` around `range(5)` makes 15 rounds.

The lonely `print()` ends the line. Move it further in, and every star stands on a line of its own. Try it.

## Leaving early

With `break` you leave the loop at once, with `continue` you skip only the rest of this round. A search needs `break`: whoever has found the key does not look into the other pockets.

```py
for n in range(20, 30):
    if n % 7 == 0:
        print("First:", n)
        break
---
First: 21
```

## What it has to do with Class X

Your board paper in Computer Applications (165) has no loops in it. They stand in the programming unit of Class XI, with exactly the examples from here: patterns, sums of series, factorials. If you solve the hundred questions above now, you will find that chapter short.

## Loops on the staircase

Count the stairs at home. Write a program that prints a line for every stair, and at the landing the word “rest”. Then turn it round for the way down. Then for two floors, with a loop within a loop. At the end somebody in the family must walk the output, step by step, while you read it aloud. Off-by-one errors are found with the foot.

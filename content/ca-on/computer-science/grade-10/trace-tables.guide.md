## Be the computer, slowly

When a program gives a strange answer, most people stare at it and change something at random. A trace table is the calm way: you play the computer with a pencil and write down **every** change.

## Maple syrup in a loop

It takes about 40 L of sugar maple sap to boil down to 1 L of syrup. A family collects sap for a few days.

```py n
sap = 0
day = 1
while sap < 40:
    sap = sap + 9 * day
    day = day + 1
print(day - 1, "days,", sap, "L")
---
3 days, 54 L
```

| Line | day | sap | sap < 40? | Output |
| 1 | | 0 | | |
| 2 | 1 | 0 | | |
| 3 | 1 | 0 | True | |
| 4 | 1 | 9 | | |
| 5 | 2 | 9 | | |
| 3 | 2 | 9 | True | |
| 4 | 2 | 27 | | |
| 5 | 3 | 27 | | |
| 3 | 3 | 27 | True | |
| 4 | 3 | 54 | | |
| 5 | 4 | 54 | | |
| 3 | 4 | 54 | False | |
| 6 | 4 | 54 | | 3 days, 54 L |

Why does line 6 print day − 1? The table shows it: day went up to 4 before the loop checked again. This is the kind of detail that you don’t see when you only read the code.

## Rules that save marks

1. One column for each variable, one for the condition, one for the output.
2. A new row whenever a line runs.
3. **Right side first.** In sap = sap + 9 the old value goes into the sum, then the new value is stored.
4. Write the output exactly, with its spaces and commas.
5. Go back to the top of the loop and test the condition **again**. Don’t assume.

::: Only the values, please
? n = 11, then twice: n = n // 2
First time: 11 // 2 = 5
Second time: 5 // 2 = 2
= n is 2
:::

## for loops: range writes the column for you

```py
total = 0
for k in range(3, 11, 4):
    total = total + k
print(total)
---
10
```

| k | total |
| | 0 |
| 3 | 3 |
| 7 | 10 |

The next k would be 11, but 11 is where range stops, so it is **not** used. Change the 11 to 12 and one more round slips in: 3 + 7 + 11 = 21. One digit, double the answer. That is why you trace the *last* round with extra care.

## A trap: two variables that swap

```py
home = "Leafs"
away = "Sens"
home = away
away = home
print(home, away)
---
Sens Sens
```

| home | away |
| Leafs | |
| Leafs | Sens |
| Sens | Sens |

In the third row “Leafs” is gone for good. Keep a copy before you overwrite it: `spare = home`, or let Python do both at once: `home, away = away, home`.

## Finding the bug with a table

A program should count the days below −20 °C: −25, −18, −20, −31. It says 3. Your table says:

| t | t <= −20? | count |
| −25 | True | 1 |
| −18 | False | 1 |
| −20 | True | 2 |
| −31 | True | 3 |

The task said *below* −20, and −20 itself isn’t below. The row for −20 shows where the program and the task part ways: <= has to be <.

## Two minutes with a partner

One person is the *program* and reads a line aloud. The other is the *memory* and writes the new value on a sticky note, putting it on top of the old one. At the end, peel the notes off. You have the whole history of the variable, which is just what a column in a trace table is.

## A week of rain

Somebody in Belmullet writes the rainfall of each day into a small file, in millimetres. One of the four applied tasks in Leaving Certificate Computer Science is about exactly this: take **data**, work on it, and find something out.

```text
Mon,12
Tue,0
Wed,7
Thu,31
Fri,7
Sat,2
Sun,4
```

This is a **CSV** file (comma-separated values). One record per line, and a comma between the fields. Every spreadsheet can open it, and Met Éireann offers its measurements to the public in this form too.

## From the file into a list

```text
days = []
rain = []
with open("rain.csv", "r") as f:
    for line in f:
        parts = line.strip().split(",")
        days.append(parts[0])
        rain.append(int(parts[1]))
```

Four things happen to a line, and each has a reason:

!flow "Mon,12" with a newline at the end ; strip() removes the newline ; split(",") makes a list of two strings ; int() turns "12" into a number

Leave out `int`, and the program will later try to add up strings. Leave out `strip`, and there are blank lines all over your output.

`with` closes the file by itself, even if something goes wrong in between. If you open it without *with*, you have to write `f.close()`, or the last lines may never reach the disk.

| Mode | Meaning | Look out |
| "r" | read | the file must exist |
| "w" | write | **deletes** what was in it |
| "a" | append | adds at the end |

More than one pupil has lost a term’s data with "w".

## What does the week say?

```py
rain = [12, 0, 7, 31, 7, 2, 4]
total = sum(rain)
mean = total / len(rain)
ordered = sorted(rain)
median = ordered[len(ordered) // 2]
print(total, mean, ordered, median, max(rain))
---
63 9.0 [0, 2, 4, 7, 7, 12, 31] 7 31
```

Mean 9, median 7, and the commonest value (the **mode**) is 7 as well. Why is the mean larger? Because of one wet Thursday. The median does not care how wet it was. If you want to describe a *normal* day, take the median. If you want to know how much water the tank has to hold, you need the total.

With an even number of values there is no middle one. Then you take the mean of the two in the middle.

## Tables: lists in a list

Three stations, four days:

```py
grid = [[12, 0, 7, 31],
        [5, 1, 3, 18],
        [2, 0, 0, 9]]
print(grid[1][3])
print(len(grid), len(grid[0]))
column = 0
for row in grid:
  column = column + row[3]
print(column)
---
18
3 4
58
```

**First the row, then the column**, both counted from 0. `grid[1]` alone is a whole list. Then `[3]` chooses out of that list. If you read it in two steps like this you cannot mix them up.

For the sum of a *row* the row stays and the column runs. For the sum of a *column* it is the other way round, as above. For *everything* you need two loops, one inside the other.

## Off by one

::: How many, and which is the last?
? marks has 6 entries.
the indexes are 0, 1, 2, 3, 4, 5
marks[6] gives an IndexError
the last one is marks[5], or marks[len(marks) - 1], or simply marks[-1]
= There are as many entries as the length says, but the last index is one less.
:::

## Two names for one list

This one surprises people even after years.

```py
a = [1, 2, 3]
b = a
b[0] = 99
print(a)
c = a.copy()
c[1] = 50
print(a, c)
---
[99, 2, 3]
[99, 2, 3] [99, 50, 3]
```

`b = a` does not copy anything. It sticks a second label on the same list. If you want a second list, say `copy()`.

A word about words: a true **array** has a fixed length, and all its elements are of the same type. A Python **list** can grow and may mix types. In the exam the two are treated as close relatives. Know the difference if you are asked.

## Before you trust the data

Real files have gaps, typing errors and a heading in the first line. Look at the first five lines with your own eyes. Count the records. Look at the smallest and the largest value. A rainfall of 310 mm in one day in Mayo is not weather. It is a missing decimal point.

## Check yourself

1. t = [[3, 8], [5, 1], [9, 4]]. What is t[2][0]?
2. Why does `"12" + "7"` from a file not give 19?
3. The values are 3, 40, 5, 6. Find the mean and the median.

*Answers: 1. 9. 2. They are strings and are joined to 127. 3. Mean 13.5, median 5.5.*

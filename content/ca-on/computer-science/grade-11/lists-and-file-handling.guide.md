## Thirty variables or one list?

You could store the class marks in m1, m2, m3 … m30. Then the average takes a line that is half a page long. A list needs one name and a loop.

```py
marks = [72, 85, 64, 91]
marks.append(78)
print(len(marks), marks[0], marks[-1])
print(sum(marks) / len(marks))
---
5 72 78
78.0
```

## Two kinds of loops through a list

| Loop | Gives you | Use it when |
| for m in marks: | the value | you only read |
| for i in range(len(marks)): | the position | you change items or need the neighbour |

Look what happens if you pick the wrong one:

```py
marks = [72, 85, 64]
for m in marks:
    m = m + 5
print(marks)
for i in range(len(marks)):
    marks[i] = marks[i] + 5
print(marks)
---
[72, 85, 64]
[77, 90, 69]
```

In the first loop, m is a copy of the value. Changing the copy doesn’t change the list.

## Tables: a list of lists

Three rinks, four time slots, and the number of skaters in each:

!cells Rink_0: 12 30 25 8 / Rink_1: 5 18 41* 22 / Rink_2: 0 9 14 6 | skaters[1][2] is row 1, column 2: the green cell, 41

```py
skaters = [[12, 30, 25, 8], [5, 18, 41, 22], [0, 9, 14, 6]]
print(skaters[1][2])
for row in skaters:
    print(sum(row))
evening = 0
for row in skaters:
    evening += row[3]
print("Last slot:", evening)
---
41
75
86
29
Last slot: 36
```

A row total walks **along** one inner list. A column total takes the **same index from every** inner list. If you mix up the order, skaters[2][1] gives 9 rather than 41.

## Files: lists that survive the night

When a program ends, its lists are gone. A file stays.

| Mode | What it does | Danger |
| "r" | read | an error if the file isn’t there |
| "w" | write | **empties** an existing file first |
| "a" | append at the end | you may add the same thing twice |

```py
with open("rink.txt", "w") as f:
    f.write("Mon,42\n")
    f.write("Tue,17\n")

total = 0
with open("rink.txt") as f:
    for line in f:
        day, n = line.strip().split(",")
        total += int(n)
print(total)
---
59
```

Three things to notice. `with` closes the file for you, even if something goes wrong. `strip()` takes away the invisible line break. And `int()` is there because a file holds only text.

::: What goes wrong?
? The program prints “Mon42” and then an empty line after each entry
The line still has its \n at the end
print adds one more
= Use strip() before you print
:::

## Never lose an old copy

Suppose the power fails in the middle of writing. With "w" the old file is already empty and the new one is half finished. Careful programs write to a **new** file first and rename it at the end. For your own project it is enough to keep yesterday’s file under another name, with the date in it.

## Practise on real numbers

Ontario and the federal government publish open data as .csv files: daily temperatures, bus stops, tree inventories. Pick a small one, open it in a text editor and answer first: What separates the columns? Is the first line a heading? Are there gaps? Only then write the loop. Most of the work with data is finding out how untidy it is.

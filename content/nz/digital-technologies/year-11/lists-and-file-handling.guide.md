## The hut book

In every backcountry hut there is a book. People write down who they are, where they come from and where they are going. If you type it all in and switch off the computer, everything in RAM is gone. So a program needs two things: a **list** to work with, and a **file** to remember with.

## A table is a list of lists

```py
nights = [
    [4, 7, 2],
    [0, 5, 9],
    [6, 6, 1]]
print(nights[1][2])
print(len(nights), len(nights[0]))
---
9
3 3
```

Rows are huts, columns are Friday, Saturday, Sunday. Always say it aloud: **row first, then column**.

::: Point to it
? What are nights[0][1], nights[2][0] and nights[2]?
= 7. 6. The whole row [6, 6, 1]
? Which of these crashes: nights[3][0], nights[0][-1]?
= The first: there are only rows 0, 1 and 2. The second is the last of row 0, which is 2
:::

## Along the rows, down the columns

```py
nights = [[4, 7, 2], [0, 5, 9], [6, 6, 1]]
for row in nights:
    print(sum(row), end=" ")
print()
for day in range(3):
    total = 0
    for hut in range(3):
        total = total + nights[hut][day]
    print(total, end=" ")
---
13 14 13 
10 18 12 
```

::: Check yourself
? Both lines add up the same numbers. What do you test?
= 13 + 14 + 13 = 40 and 10 + 18 + 12 = 40. If the two do not agree, there is a mistake
:::

## Into the file and out again

```py
people = ["Moana,4", "Fritz,2"]
with open("hut.txt", "w") as f:
    for p in people:
        f.write(p + "\n")

with open("hut.txt", "a") as f:
    f.write("Ngaio,5\n")

total = 0
with open("hut.txt") as f:
    for line in f:
        name, count = line.strip().split(",")
        total = total + int(count)
        print(name)
print(total)
---
Moana
Fritz
Ngaio
11
```

| Mode | Does |
| "r" | reads; crashes if the file is not there |
| "w" | writes; **wipes everything that was there** |
| "a" | adds at the end |

::: The most expensive letter
? A program opens the hut book with "w" to add one person. What is left of last season?
= Nothing. The file is emptied as soon as it is opened, even before the first word is written
:::

*with* closes the file by itself, even if something goes wrong in between. Without it you have to write *f.close()*, or some of it may never reach the disk.

## Why strip()?

At the end of each line stands an invisible "\n". Without *strip*, "Moana" from a file is not the same as "Moana" in your program, and the search finds nobody.

## A list has two names

```py
a = [1, 2, 3]
b = a
b.append(4)
print(a)
c = a.copy()
c.append(5)
print(a, c)
---
[1, 2, 3, 4]
[1, 2, 3, 4] [1, 2, 3, 4, 5]
```

*b = a* makes no second list. It is a second **name** for the same one.

## Is it worth a merit?

For the NCEA Level 1 standard on creating a program (AS92004), the programs that get further are usually not longer. They keep things that belong together in one structure and not in ten variables, they use no mystery numbers, and they say what they do when the file is missing.

```py
try:
    with open("does_not_exist.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("No hut book yet. Starting a new one.")
---
No hut book yet. Starting a new one.
```

## At home

Keep something for two weeks in a text file that your program adds to: rain, sleep, the price of petrol. Then write a second program that only reads and tells you the highest, the lowest and the trend.

## Try it yourself

1. Find the hut and the day with the most people, and print both.
2. What does your program do with an empty line in the file? With *Moana;4*?
3. Swap rows and columns: make the new table without touching the old one.

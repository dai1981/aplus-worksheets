## A table in memory: the 2D list

```py
scores = [[17, 7, 12],
          [19, 27, 10],
          [ 8, 1, 16]]
print(scores[1][2])
print(scores[2])
print(len(scores), len(scores[0]))
---
10
[8, 1, 16]
3 3
```

Read `scores[1][2]` from left to right. `scores[1]` is the whole row [19, 27, 10]. And `[2]` takes the third one out of it. **Row first, then column.**

*A memory trick:* in the movie theater you also look for the row first and then for the seat.

::: Mixed up
? What are scores[0][2] and scores[2][0]?
Row 0, column 2, and the other way around
= 12 and 8
:::

### Along a row, down a column

```py
t = [[30, 12, 17], [22, 20, 9], [9, 15, 10]]
print(sum(t[1]))
down = 0
for row in t:
    down += row[0]
print(down)
high = [max(row) for row in t]
print(high)
---
51
61
[30, 22, 15]
```

A row is easy, because it *is* a list. For a column you must pick one item from each row.

### All cells

```py
t = [[30, 12], [22, 20], [9, 15]]
for r in range(len(t)):
    for c in range(len(t[r])):
        if t[r][c] > 20:
            print("row", r, "column", c)
---
row 0 column 0
row 1 column 0
```

Number of rounds: rows × columns = 3 × 2 = 6.

## The most dangerous line for beginners

```py
grid = [[0] * 3] * 2
grid[0][0] = 9
print(grid)
good = [[0] * 3 for r in range(2)]
good[0][0] = 9
print(good)
---
[[9, 0, 0], [9, 0, 0]]
[[9, 0, 0], [0, 0, 0]]
```

The first line makes *one* row and puts it in the list twice. Change one, and the "other" changes as well, because there is no other.

## Changing a list while you walk through it

```py
nums = [4, 4, 7]
for v in nums:
    if v == 4:
        nums.remove(v)
print(nums)
---
[4, 7]
```

One 4 has survived! After the first *remove* everything moves up, and the loop jumps over it. **Build a new list instead:**

```py
nums = [4, 4, 7]
nums = [v for v in nums if v != 4]
print(nums)
---
[7]
```

## Files: what stays after the program ends

Variables live in RAM. When the program ends, they are gone. If the high score should still be there tomorrow, it must go into a **file**.

| Mode | Does | If the file … |
| `"r"` | read | is missing: error |
| `"w"` | write **new** | exists: the old content is **deleted at once** |
| `"a"` | append at the end | is missing: it is created |

```py
with open("club.txt", "w") as f:
    f.write("Jack,15\n")
    f.write("Ava,17\n")
with open("club.txt", "a") as f:
    f.write("Finn,16\n")
with open("club.txt") as f:
    for line in f:
        name, age = line.strip().split(",")
        if int(age) > 15:
            print(name)
---
Ava
Finn
```

- **\n** is the line break. *write* does not add it by itself.
- **strip()** takes it off again when reading. Without it "17\n" comes along.
- Everything from a file is **text**. So *int(age)*.
- **with** closes the file by itself, even after a crash.

::: Append or write?
? A game should add each result to a list of results. What happens with "w"?
= Only the last result is left. You need "a".
:::

::: Why must a file be closed?
? The program ran, but the last lines are missing in the file.
For speed, Python first collects the data in RAM and writes it in larger portions.
= Only *close()* (or the end of *with*) guarantees that everything has been written.
:::

## CSV: tables as text

"Jack,15" is a line of a CSV file: *comma-separated values*. Every spreadsheet can open and save it. So you can export grades from a spreadsheet and work on them with Python!

But what about the name "King, Jr."? It contains a comma. For such cases there is Python's module *csv*, which knows about quotation marks.

## Step by step: count words

```py
text = "the cat and the dog and the bird"
count = {}
for w in text.split():
    count[w] = count.get(w, 0) + 1
print(count["the"], len(count))
---
3 5
```

Here a **dictionary** helps. A list asks by *number*: "What is at place 2?" A dictionary asks by *name*: "How many times is there 'the'?"

::: List or dictionary?
? (a) temperatures of the last 30 days in order (b) phone numbers by name (c) a chessboard
= (a) list (b) dictionary (c) 2D list
:::

**Project: a vocabulary trainer.** Save the word pairs in a CSV file. The program reads them, asks in random order, and writes the wrong ones into a second file. The next day it asks only those. With this program you will learn two languages at the same time!

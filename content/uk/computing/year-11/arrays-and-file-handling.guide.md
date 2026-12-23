## A block of flats

One variable is a detached house. A **one-dimensional array** is a street. A **two-dimensional** one is a block of flats: to find a door you need two numbers, floor and flat.

Rainfall in mm at four weather stations in three months, as `rain`:

| | 0 Oban | 1 Leeds | 2 Dover | 3 Tenby |
| 0 Jan | 180 | 62 | 70 | 118 |
| 1 Feb | 135 | 48 | 51 | 84 |
| 2 Mar | 140 | 51 | 47 | 79 |

::: Read off, first the row, then the column
? In OCR style: a) `rain[1, 0]` b) `rain[2, 3]` c) Which one is Dover in January?
= a) 135 b) 79 c) `rain[0, 2]`
:::

The question paper tells you *which number comes first*. Look for the sentence! In Python you write `rain[1][0]`.

## Walk through all the flats

```py
rain = [[180, 62, 70, 118], [135, 48, 51, 84], [140, 51, 47, 79]]
for month in range(3):
    total = 0
    for station in range(4):
        total = total + rain[month][station]
    print(month, total)
---
0 430
1 318
2 317
```

::: One change, another question
? How do you get the total for each *station* rather than each month?
= Swap the two loops: *station* outside, *month* inside. What you want to have **one result for** belongs in the outer loop
:::

::: How many?
? An array with 6 rows and 8 columns: how many values? What is the last one called?
6 × 8 = 48
= 48, and `[5, 7]`
:::

## Array or list?

In the exam an **array** has a fixed length and only one data type. A Python *list* can grow, and mix things. If it says "array", you should not simply hang something onto the end.

::: Array out of bounds
```text
array names[4]
names[4] = "Zoe"
```
? What happens?
= An error. There are four places: 0, 1, 2, 3
:::

## Files: open – use – close

Why do we need them? **When the program ends, all variables are gone.** The high scores should still be there tomorrow.

```text
myFile = open("scores.txt")
while NOT myFile.endOfFile()
    print(myFile.readLine())
endwhile
myFile.close()
```

::: What does each line do?
= Opens the file; as long as the end hasn’t been reached; read *one* line and show it; close. We don’t know how many lines there are, so *while*, not *for*
:::

Writing in the exam language: `myFile = open("scores.txt")`, `myFile.writeLine("Priya 340")`, `myFile.close()`. To make a new, empty file: `newFile("scores.txt")`.

In real Python:

```py
with open("scores.txt", "w") as f:
    f.write("Priya 340\n")
    f.write("Tom 275\n")

with open("scores.txt", "a") as f:
    f.write("Mei 410\n")

best = 0
with open("scores.txt") as f:
    for line in f:
        name, points = line.strip().split()
        if int(points) > best:
            best = int(points)
            winner = name
print(winner, best)
---
Mei 410
```

- `"w"` **overwrites** everything that was there. Careful!
- `"a"` hangs it on at the end.
- `strip()` removes the invisible line break. If you forget it, comparisons often fail for no visible reason.

::: Why `int(points)`?
? What would happen when comparing "90" and "410" as text?
= "90" would win, as 9 comes after 4. Everything that comes out of a file is **text**
:::

## A four-mark question

> *Write an algorithm that reads all the numbers from* `temps.txt` *and prints how many are below 0.*

::: Tick off your marks: open and close, loop until the end, compare as a number, count and print
```text
count = 0
f = open("temps.txt")
while NOT f.endOfFile()
    t = int(f.readLine())
    if t < 0 then
        count = count + 1
    endif
endwhile
f.close()
print(count)
```
= The four things in the title are the four marks. Practise until the frame comes of its own accord; only the *if* in the middle changes from question to question
:::

## Two ways of sending a wardrobe

You move from Nagpur to Pune. You can send the wardrobe **whole**, wrapped in cloth; only a carrier of the same kind can unload it, but nothing has to be put together. That is a **binary file** with `pickle`. Or you take it apart and write a **list** of the pieces; everybody can read it, but whoever wants the wardrobe must build it again. That is a **CSV file**.

| | Binary file (pickle) | CSV file |
| Holds | Python objects as they are | rows of text |
| Readable in Notepad? | no | yes |
| Numbers come back as | numbers | **strings** |
| Module | `pickle` | `csv` |

## Binary: dump and load

The mode needs a **b**: `wb`, `rb`, `ab`, `rb+`. And look at the order of the arguments: first the thing, then the file.

```py keep
import pickle
rec = [[1, "Asha", 82], [2, "Omar", 67]]
with open("stud.dat", "wb") as f:
    for r in rec:
        pickle.dump(r, f)
with open("stud.dat", "rb") as f:
    print(pickle.load(f))
    print(pickle.load(f))
---
[1, 'Asha', 82]
[2, 'Omar', 67]
```

One `load` fetches one `dump`. A third `load` here would find nothing and raise an **EOFError**. As you seldom know how many records there are, this error becomes the sign to stop.

```py keep
import pickle
def show(limit):
    n = 0
    f = open("stud.dat", "rb")
    try:
        while True:
            r = pickle.load(f)
            if r[2] > limit:
                print(r[1])
                n += 1
    except EOFError:
        f.close()
    return n
print(show(70))
---
Asha
1
```

This frame, `while True` in `try` and `except EOFError`, is the skeleton of nearly every binary file question. Learn it so well that your hand writes it by itself. Then the marks lie in the one line with the condition.

## Append, search, update

**Append**: open with `ab`, dump, done. The old records stay.

**Update**: a record in the middle cannot simply be written over, for the new one may be longer. Read all of them into a list, change the right one, write all of them back.

```py keep
import pickle
L = []
with open("stud.dat", "rb") as f:
    try:
        while True:
            L.append(pickle.load(f))
    except EOFError:
        pass
for r in L:
    if r[0] == 2:
        r[2] += 5
with open("stud.dat", "wb") as f:
    for r in L:
        pickle.dump(r, f)
print(L)
---
[[1, 'Asha', 82], [2, 'Omar', 72]]
```

::: One dump or many?
? A program writes a list of 50 records with a single `pickle.dump(L, f)`. How many `load`s does the reader need?
One dump put one object into the file, namely the whole list.
= one; afterwards a for loop goes through the list
:::

Before you write a reading function, always look at how the writing one did it.

## CSV: a writer with a pen

```py keep
import csv
with open("m.csv", "w",
          newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "marks"])
    L = [["Asha", 82], ["Omar", 67]]
    w.writerows(L)
with open("m.csv") as f:
    r = csv.reader(f)
    head = next(r)
    t = 0
    for row in r:
        t += int(row[1])
print(head, t)
---
['name', 'marks'] 149
```

Four things in here bring marks:

- `newline=""` when writing. Without it, Windows shows an empty line after each row.
- `writerow` takes one row, `writerows` a list of rows.
- `next(r)` steps over the heading.
- `int(row[1])`: whatever comes out of a CSV file is text.

::: What goes wrong?
? `w.writerow("Asha")` was meant to write one name. What stands in the file?
writerow goes through the thing it gets, element by element.
A string has letters as elements.
= A,s,h,a; it should be w.writerow(["Asha"])
:::

::: Text against number
? `if row[1] > 70:` stops the program. Why?
row[1] is a string such as '82', and 70 is an int.
= TypeError; write int(row[1]) > 70
:::

Another separator is possible: `csv.writer(f, delimiter="\t")`. The reader then needs the same.

## Text, binary or CSV: which one for what?

::: Three jobs
? (a) A diary. (b) Attendance that the head wants to open in a spreadsheet. (c) A game that saves a dictionary with lists inside.
(a) running text. (b) a table for other programs. (c) nested objects.
= (a) text file, (b) CSV, (c) binary file with pickle
:::

One warning belongs to `pickle`: never load a file from a stranger. It can carry commands that are run while it is being read.

## A checklist for the 5-mark question

1. Is the module imported?
2. Is there a b in the mode of the binary file?
3. Does the function open the file itself, and does it close it?
4. Does it `return` the count if the question says “return”, and `print` it if it says “display”?
5. Is the file name exactly the one in the question?

## The library of your house

Enter ten books of your family with number, title, language and year. Save them once with pickle and once as CSV. Look at both files in Notepad. Then add an eleventh book to each, without losing the ten. Finally hand the CSV file to somebody with a spreadsheet and ask how many books are older than you. If the answer arrives in ten seconds, you have understood what CSV is for.

## Forty marks, forty variables?

`mark1`, `mark2`, `mark3`... By `mark7` you would give up. A **list** keeps them all under one name and gives each a number. A **file** keeps them when the program has ended. The two belong together: read a file into a list, work with the list, write the result back.

## The list, box by box

!cells 12 25 15 31* 13 | nums = [12, 25, 15, 31, 13]: nums[3] is 31

- first element: `nums[0]`
- last element: `nums[-1]` or `nums[len(nums) - 1]`
- change one: `nums[1] = 26`
- add at the end: `nums.append(40)`

`nums[5]` stops the program with *IndexError: list index out of range*. Five elements, last index 4.

## Two ways to walk through

```py
names = ["Mei", "Ravi", "Siti"]
for name in names:
  print(name)
for i in range(len(names)):
  print(i + 1, names[i])
---
Mei
Ravi
Siti
1 Mei
2 Ravi
3 Siti
```

Take the first when you only need the values. Take the second when you also need the position, for example to change an element or to compare two lists with the same index.

## Tables: lists in a list

A seating plan or a board has rows and columns. Read `board[3][2]` from left to right: *first go to row 3, then take number 2 in it.* Both count from 0.

::: Find board[1][2]
? board = [[25, 26, 25], [1, 4, 9], [4, 16, 14]]
row 0 is [25, 26, 25], row 1 is [1, 4, 9]
in row 1, index 2 is 9
= 9
:::

In coordinates in mathematics you go across first and then up. Here you go **down first and then across**. Tapping the table with your finger prevents the mix-up.

## Files: open, work, close

```py
f = open("queue.txt", "w")
for name in ["Mei", "Ravi", "Siti"]:
  f.write(name + "\n")
f.close()

f = open("queue.txt", "r")
names = []
for line in f:
  names.append(line.strip())
f.close()
print(names, len(names))
---
['Mei', 'Ravi', 'Siti'] 3
```

| Mode | What it does | If the file exists |
| "r" | read | reads it |
| "w" | write | **empties it first** |
| "a" | append | adds at the end |

"w" is the dangerous one. More than one student has opened the data file of the exam with "w" and looked at an empty page. Make a copy first.

`\n` is the character "new line". `write` does not add it for you. When you read, each line still has it at the end, and `strip()` cuts it off. Without strip, `"Mei\n" == "Mei"` is False, and your search never finds anybody.

What you read is always **text**. For marks write `int(line.strip())`.

## Several values in one line

Many files look like `Mei,63`. Split at the comma:

```py
lines = ["Mei,63", "Ravi,48", "Siti,75"]
passed = 0
for line in lines:
  parts = line.split(",")
  if int(parts[1]) >= 50:
    passed = passed + 1
print(passed)
---
2
```

## Filtering: a new list for the chosen ones

::: Which are over 20?
? nums = [12, 25, 15, 31, 13]
start: result = []
12 no, 25 yes, 15 no, 31 yes, 13 no
= result is [25, 31], and nums is unchanged
:::

Do not remove elements from a list while you walk through it. The others move up and the loop skips one. Building a new list is safe.

## A checklist for Paper 2

1. Is the text file in the same folder as the program?
2. Did you close every file? What you wrote may not be saved otherwise.
3. Did you convert numbers with `int()` or `float()`?
4. Did you try an empty file?

## Your own data

Write down the temperature at breakfast for a week, one number in each line of a text file. Let a program find the average, the warmest day and the number of days above 28.

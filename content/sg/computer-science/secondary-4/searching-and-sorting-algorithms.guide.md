## What the syllabus asks, and what is extra

K349 wants you to *write* a search in Python: go through a list or a text and find what is asked for, without ready-made functions. Binary search and the sorting methods in the questions above do not appear in the syllabus for 2027. They come back at A-Level, and they train your eye for steps. So learn part one for the exam, and part two because it is beautiful.

## One, first or all?

A linear search looks at one item after the other. But what does the task want?

| Task | What you keep | When you stop |
| Is Siti in the list? | True or False | when found |
| Where is Siti? | the position | when found |
| Which marks are below 50? | a new list | at the end |

```py
def find(items, wanted):
  for i in range(len(items)):
    if items[i] == wanted:
      return i
  return -1

queue = ["Mei", "Ravi", "Siti", "Jun"]
print(find(queue, "Siti"))
print(find(queue, "Dev"))
---
2
-1
```

The commonest bug is an `else: return -1` inside the loop. Then the program gives up after the very first person. "Not found" may only be said **after** the loop, when everybody has been asked.

The value −1 is a habit of programmers for "nowhere". It works because no position is counted as −1 here.

::: How many looks?
? A linear search for 30 in [45, 43, 28, 44, 26, 11, 30, 10]
count from the left, starting with 1
45, 43, 28, 44, 26, 11, 30
= 7 items are checked (the *index* would be 6)
:::

Read the question twice: "how many are checked" and "which index" differ by one.

**That was the exam part. From here on it is extra.**

## Guess a number from 1 to 1000

You would not begin with 1, 2, 3. You say 500, and hear "higher". Half of the numbers are gone. That is **binary search**. It needs a sorted list, for otherwise "higher" would mean nothing.

::: Search 18 in [13, 18, 43, 47, 56, 61, 74]
? The middle is at (low + high) // 2.
low 0, high 6: middle 3 holds 47. 18 is smaller
low 0, high 2: middle 1 holds 18
= Found after 2 comparisons
:::

| Items | Linear, at worst | Binary, at worst |
| 7 | 7 | 3 |
| 1000 | 1000 | 10 |
| 6 000 000 | 6 000 000 | 23 |

The last row is about the number of people in Singapore. 23 questions are enough to find any one of them in a sorted list.

Why not always binary? Because sorting costs time as well. For one search in an unsorted list, plain linear search wins.

## Sorting, seen with playing cards

**Bubble sort** compares neighbours and swaps them if they are in the wrong order. After one pass the largest card is at the end.

::: One pass over [32, 46, 5, 22, 16, 42]
? Compare from left to right.
32, 46: fine
46, 5: swap, then 46 and 22: swap
46, 16: swap, then 46 and 42: swap
= [32, 5, 22, 16, 42, 46]
:::

Follow the 46: it is carried along like a passenger on a travellator.

**Insertion sort** is what most people do with cards in the hand. The left part is always sorted. Take the next card and push it into its place.

**Merge sort** splits the pile until single cards remain and then joins sorted piles. For joining you only ever compare the *two front cards*. For long lists it is much faster than the other two, but it needs extra space.

```py
def merge(a, b):
  out = []
  while len(a) > 0 and len(b) > 0:
    if a[0] <= b[0]:
      out.append(a.pop(0))
    else:
      out.append(b.pop(0))
  return out + a + b

print(merge([4, 5, 41], [19, 21, 49]))
---
[4, 5, 19, 21, 41, 49]
```

## How to tell them apart in a question

- the largest value is at the end, the rest only partly in order: bubble sort, one pass
- the *left* part is in order, the right part is untouched: insertion sort
- small sorted groups of 2 or 4: merge sort

## In class

Ten students stand in a row in any order. One student is the "processor" and may only compare two people at a time. Sort them by birthday with bubble sort and count the comparisons. Then do it with merging. Who has fewer?

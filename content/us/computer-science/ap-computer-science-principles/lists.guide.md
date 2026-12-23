## One name for many values

Without a list you would need score1, score2, … score30 and 30 lines for the sum. A list is a **data abstraction**: you give the whole a name and need not think about the single parts. In the Create task you must show a list that *manages the complexity* of your program. Ask yourself: "What would my code look like without it?"

## Index from 1!

!cells 35 30 23 37 noidx / 1~ 2~ 3~ 4~ noidx | scores. In the exam language the first place is 1, in Python it is 0.

`scores[1]` is 35. The last one is `scores[LENGTH(scores)]`. `scores[0]` and `scores[5]` cause an error, and the program stops.

## Three operations that move things

::: Do it step by step
? aList ← [17, 9, 7, 11, 6]
INSERT(aList, 4, 18): the 11 and 6 move to the right → [17, 9, 7, 18, 11, 6]
aList[1] ← 15: only replaces → [15, 9, 7, 18, 11, 6]
REMOVE(aList, 2): the rest closes up → [15, 7, 18, 11, 6]
APPEND(aList, 3) → [15, 7, 18, 11, 6, 3]
= Write down the *whole* list after each line. Whoever keeps it in his head loses count.
:::

| | Length | Others |
| `a[i] ← v` | same | stay |
| `INSERT(a, i, v)` | + 1 | from i on: one to the right |
| `APPEND(a, v)` | + 1 | stay |
| `REMOVE(a, i)` | − 1 | after i: one to the left |

::: The order of removing
? [A, B, C, D]. REMOVE(…, 2), REMOVE(…, 2). What is left? And with REMOVE(…, 2), REMOVE(…, 3)?
First: B goes, then C is number 2 and goes, too.
Second: B goes: [A, C, D], number 3 is D.
= [A, D] and [A, C]
:::

## Two ways through a list

**FOR EACH:** you get the *values* one after the other. Short and safe.

**With an index:** you also know the *place*, and can look at neighbors or change something.

```csp
a ← [4, 9, 9, 12, 3]
ups ← 0
i ← 1
REPEAT LENGTH(a) - 1 TIMES {
  IF (a[i + 1] > a[i]) {
    ups ← ups + 1
  }
  i ← i + 1
}
DISPLAY(ups)
---
2
```

::: Why − 1?
? What would happen with REPEAT LENGTH(a) TIMES?
On the last trip i is 5, and a[6] does not exist.
= An error. Five elements have only four neighboring pairs.
:::

::: Does this change the list?
? Every x is doubled, isn’t it?
```csp norun
FOR EACH x IN aList {
  x ← x * 2
}
```
x is a copy of the element.
= No. To change the list you have to write `aList[i] ← aList[i] * 2`.
:::

## Building a new list

```csp
nums ← [12, 3, 11, 13, 8]
big ← []
FOR EACH n IN nums {
  IF (n > 10) {
    APPEND(big, n)
  }
}
DISPLAY(big)
DISPLAY(LENGTH(big))
---
[12, 11, 13] 3
```

This is a *filter*. Without the IF, and with `APPEND(big, n * 2)`, it would be a *map*: every value is changed.

## The remove trap

Delete all the 0s from [0, 0, 5]:

```csp
a ← [0, 0, 5]
i ← 1
REPEAT UNTIL (i > LENGTH(a)) {
  IF (a[i] = 0) {
    REMOVE(a, i)
  }
  i ← i + 1
}
DISPLAY(a)
---
[0, 5]
```

One 0 is still there! After the REMOVE the second 0 moves to place 1, but i is already going to place 2. **Repair:** only go on if nothing has been removed (put i ← i + 1 into an ELSE). Or go through the list from the back to the front.

## Copies

In the exam language, `bList ← aList` makes a *copy*:

```csp
a ← [1, 2]
b ← a
APPEND(b, 3)
DISPLAY(a)
DISPLAY(b)
---
[1, 2] [1, 2, 3]
```

(Careful if you know Python: there both names would mean the *same* list. In the exam the reference sheet counts.)

## The maximum and its place

```csp
a ← [35, 30, 23, 37, 37]
best ← 1
i ← 2
REPEAT LENGTH(a) - 1 TIMES {
  IF (a[i] > a[best]) {
    best ← i
  }
  i ← i + 1
}
DISPLAY(best)
DISPLAY(a[best])
---
4 37
```

::: First or last?
? 37 appears at places 4 and 5. What changes with ≥ instead of >?
= Then an equal value also replaces the old one: 5 is displayed. On the exam a single sign can make the difference between two answers.
:::

## Two lists side by side

names ← ["Ana", "Ben"], ages ← [16, 15]. The same index belongs to the same person. That works as long as you change *both* each time. If you sort only one of them, Ben is suddenly 16.

**Exercise with cards:** lay five cards in a row and give each other orders such as "INSERT at 2," "REMOVE 4," "swap 1 and 5." Each time write down the list *before* you do it. Were you right?

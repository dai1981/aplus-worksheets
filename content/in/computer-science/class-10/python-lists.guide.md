## A row of clay lamps

On the wall stand diyas in a row. You can name them one by one, or you can say: the third one from the left. A **list** is such a row. It has one name and many places.

```py
lamps = ["red", "blue", "gold", "green"]
print(lamps[0])
print(lamps[2])
print(len(lamps))
print(lamps[-1])
---
red
gold
4
green
```

Python counts places from **0**. The number says how many lamps you must *pass*. For the first you pass none. So the last of four stands at place 3, that is `len(lamps) - 1`. With `-1` you come from the right-hand side.

`lamps[4]` ends in **IndexError: list index out of range**. Four lamps, but no place 4.

## Through the row: two ways

```py
marks = [41, 28, 36]
for m in marks:
    print(m, end=" ")
print()
for i in range(len(marks)):
    print(i, marks[i], end="; ")
---
41 28 36 
0 41; 1 28; 2 36; 
```

Take the first way if you only need the values. Take the second if you need the place too, or if you want to change something. In the first, `m` is the value and not the number of the place. `marks[m]` in it would be an accident.

## Three questions, one pattern

Nearly all the exercises above ask for a sum, a count or the largest. Look at how alike they are.

| Question | Before the loop | In the loop |
| Sum | `t = 0` | `t = t + v` |
| How many above 30? | `c = 0` | `if v > 30: c = c + 1` |
| Largest | `m = marks[0]` | `if v > m: m = v` |

::: Count or add?
? `data = [12, 45, 30, 8, 33]`. The loop has the line `if v > 30: c = c + 1`. What is c at the end?
45 is more than 30: c is 1. 30 is not more than 30.
33 is more: c is 2.
= 2 (not 78, for nothing was added but ones)
:::

Why does the largest begin with `marks[0]` and not with 0? Think of the temperatures in Drass in January: −18, −23, −15. With 0 as a start the program would claim that the warmest day had 0 degrees. No day had that.

## Follow the largest

::: Written down round by round
? `t = [31, 27, 44, 44, 19]` and `if v > m: m = v`, with m = t[0]. How many times does m change?
31: not more than itself. 27: no.
44: yes, m is 44. The next 44 is not *more* than 44.
= once
:::

With `>=` it would be twice. The result stays the same, but if you store the *place* as well, you get the first 44 in one case and the last in the other. In a race that is the difference between two winners.

## A list can grow

| Order | Effect on [5, 8, 3] |
| `a.append(9)` | [5, 8, 3, 9] |
| `a.insert(1, 7)` | [5, 7, 8, 3] |
| `a.remove(8)` | [5, 3] |
| `a.pop()` | takes out the 3 and gives it to you |
| `a[0] = 6` | [6, 8, 3] |
| `a.sort()` | [3, 5, 8] |

Here is a trap that catches even students of Class XII:

```py
a = [5, 8, 3]
b = a.sort()
print(a)
print(b)
---
[3, 5, 8]
None
```

`sort()` puts the list itself in order and returns nothing. If you want a new list, write `b = sorted(a)`.

## Two names, one wall

```py
a = [1, 2, 3]
b = a
b[0] = 99
print(a)
---
[99, 2, 3]
```

`b = a` does not build a second wall. It hangs a second name on the same one. A real copy is `b = a[:]` or `b = a.copy()`.

## Average without a crash

```py
runs = [34, 7, 81, 56, 22]
total = 0
for r in runs:
    total = total + r
if len(runs) > 0:
    print(total / len(runs))
else:
    print("No matches yet")
---
40.0
```

The question with `len` looks excessive until the day on which a new player joins the team. Without it Python would divide by 0 and stop. `sum(runs)` does the adding for you, and `max` and `min` exist as well. Learn the loop all the same: in Class XI you will be asked to find the largest *without* using max.

::: What is left in the list?
? `q = [4, 9, 2, 7]`, then `q.append(5)`, `q.remove(9)`, `print(q[2])`. What is shown?
After append: 4, 9, 2, 7, 5.
After remove: 4, 2, 7, 5. The others move up.
Place 2 is the third one.
= 7
:::

## A register for your street

Lists are not in the Class X syllabus of Computer Applications; think of this page as the door to Class XI. Go through the door with real data: note for ten days how many minutes the power was off at home, zeros included. Let a program tell you the sum, the longest cut and the number of days without a cut. Then show the result to the family. A list that somebody wants to see is a list worth writing.

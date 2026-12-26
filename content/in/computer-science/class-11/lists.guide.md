## A list is a queue at the ration shop

People stand in a definite order. New ones join at the end. Somebody is let in between. One gives up and goes home. The queue is still the *same* queue. In Python this is a **list**: ordered, of any length, and **mutable**. A string or a tuple would be a photograph of the queue; it can be looked at but not changed.

## Methods that change, functions that only look

This distinction decides more output questions than any other.

| Changes the list, returns None | Leaves it alone, returns a result |
| `append(x)` `insert(i, x)` `extend(L)` | `len(L)` `sum(L)` |
| `remove(x)` | `max(L)` `min(L)` |
| `sort()` `reverse()` | `sorted(L)` |
| (`pop()` changes *and* returns) | `L.index(x)` `L.count(x)` |

If you write `L = L.append(5)`, you have thrown the list away and kept `None`.

```py
L = [40, 10, 30]
L.append([5, 6])
print(L, len(L))
M = [40, 10, 30]
M.extend([5, 6])
print(M, len(M))
---
[40, 10, 30, [5, 6]] 4
[40, 10, 30, 5, 6] 5
```

`append` puts one thing at the end, even if that thing is a whole list. `extend` lets the guests in one by one.

::: Two ways of removing
? `L = [8, 3, 9, 3]`. What do `L.remove(3)` and, on a fresh copy, `L.pop(3)` leave behind?
remove looks for the *value* 3 and takes the first one: [8, 9, 3].
pop goes to *index* 3 and takes out the last 3: [8, 3, 9].
= [8, 9, 3] and [8, 3, 9]
:::

`del L[1]` deletes by index too, but gives nothing back. `remove` with a value that is not there ends in a ValueError.

## Slices with a step

```py
L = [11, 22, 33, 44, 55, 66]
print(L[1:4])
print(L[::2])
print(L[::-1])
print(L[-2:])
L[1:3] = [0]
print(L)
---
[22, 33, 44]
[11, 33, 55]
[66, 55, 44, 33, 22, 11]
[55, 66]
[11, 0, 44, 55, 66]
```

The last example shows what strings cannot do: one may **assign** to a slice, and the number of new elements need not be the same.

## Same list or a copy?

```py
a = [1, 2, 3]
b = a
c = a[:]
a[0] = 9
print(b, c)
---
[9, 2, 3] [1, 2, 3]
```

`b` is another name for the same queue. `c` is a second queue with the same people. In the examination look for a line such as `b = a`, and mark it at once.

Also note the difference between `L = L + [4]`, which builds a new list, and `L += [4]`, which lengthens the old one.

## The programs that are asked for

**Largest without max.** Begin with the first element, never with 0.

```py
L = [-7, -2, -15]
big = L[0]
for x in L:
    if x > big:
        big = x
print(big)
---
-2
```

**Linear search.** Go through with the index, since the question is *where*.

```py
L = [21, 35, 18, 35]
x = 35
pos = -1
for i in range(len(L)):
    if L[i] == x:
        pos = i
        break
print(pos)
---
1
```

**Swap even and odd places.** For a list with an even number of elements:

```py
L = [1, 2, 3, 4, 5, 6]
for i in range(0, len(L) - 1, 2):
    L[i], L[i + 1] = L[i + 1], L[i]
print(L)
---
[2, 1, 4, 3, 6, 5]
```

**Frequency.** `L.count(x)` tells you how often x occurs. To list each element only once, keep a second list of those already dealt with.

::: Never saw at the branch on which you sit
? `L = [2, 4, 6, 7]`, then `for x in L: if x % 2 == 0: L.remove(x)`. Why does [4, 7] remain?
First round: 2 is removed and all others move up. Now 4 stands at place 0.
The loop goes on to place 1, that is 6. The 4 was jumped over.
= the list changed under the loop; go through a copy, `for x in L[:]`
:::

## Nested lists

A timetable or a mark sheet is a list of lists.

```py
marks = [[67, 72], [81, 58], [49, 90]]
print(marks[1][0])
for row in marks:
    print(sum(row) / len(row))
---
81
69.5
69.5
69.5
```

Read `marks[1][0]` in two steps: first row 1, then place 0 in it. (That all averages are the same is a coincidence, or a sign that the teacher has a sense of humour.)

## Before you hand in

- Does an index reach `len(L)`? Then it is an IndexError.
- Did you store the result of a method that returns None?
- Does the list survive if it is empty? `max([])` does not.
- Did you mean the value or the place?

## A queue of your own

Write a menu program for a clinic: 1 new patient, 2 emergency (goes to the front), 3 next one, 4 someone leaves, 5 show all, 6 end. Each number is one method from this page. Take care of the case in which nobody is waiting. Then swap programs with a friend and try to make the other one crash. Report files are full of programs that work; a program that cannot be broken is rarer.

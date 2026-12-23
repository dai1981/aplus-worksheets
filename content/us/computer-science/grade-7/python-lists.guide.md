## One name for many values

Thirty scores in thirty variables? *score1, score2, score3 …* No. A **list** holds them all.

```py
nums = [7, 12, 5, 20]
print(nums[0])
print(nums[3])
print(len(nums))
---
7
20
4
```

!cells 7 12 5 20 | The small numbers below are the indexes.

**Why start at 0?** The index says how many steps you must go *from the beginning*. To the first one: 0 steps. In some countries the ground floor of a house is "floor 0" for the same reason.

- The **length** is 4, but the last **index** is 3: always *len − 1*.
- `nums[4]` gives an **IndexError**: there is nothing there.
- `nums[-1]` is the last one, `nums[-2]` the one before.

::: Two kinds of numbers
? For nums = [7, 12, 5, 20]: what is nums[1], and at which index is the 5?
Do not mix up the *place* and the *value*.
= nums[1] is 12. The 5 is at index 2.
:::

## Change a list

```py
pets = ["cat", "dog"]
pets.append("fish")
pets[0] = "bird"
pets.remove("dog")
print(pets)
---
['bird', 'fish']
```

- **append** puts something at the end.
- `pets[0] = …` *replaces* the value.
- **remove** takes away the first one with this value, and all behind it move up.

## Walk through a list

Two ways. Choose the first one if you need only the values:

```py
nums = [7, 12, 5]
for v in nums:
    print(v)
for i in range(len(nums)):
    print(i, nums[i])
---
7
12
5
0 7
1 12
2 5
```

In the first loop v is a **value** (7, 12, 5). In the second one i is an **index** (0, 1, 2). To mix up these two is the most common mistake with lists.

## Four recipes

### Add up

```py
scores = [8, 5, 9, 6]
total = 0
for v in scores:
    total = total + v
print(total, total / len(scores))
---
28 7.0
```

### Count what fits

```py
scores = [8, 5, 9, 6]
count = 0
for v in scores:
    if v > 5:
        count = count + 1
print(count)
---
3
```

::: Add or count?
? What is printed if you write *count = count + v* instead of + 1?
Now the values are added and not the hits: 8 + 9 + 6
= 23
:::

### Find the largest

```py
temps = [-4, -9, -2, -7]
best = temps[0]
for v in temps:
    if v > best:
        best = v
print(best)
---
-2
```

::: Why not start with best = 0?
? What would come out of this list then?
No number is greater than 0, so best would never change.
= 0, which is not even in the list! Start with the *first item*.
:::

### Make a new list

```py
words = ["ant", "horse", "bee", "camel"]
long = []
for w in words:
    if len(w) > 3:
        long.append(w)
print(long)
---
['horse', 'camel']
```

Python has ready-made helpers: *sum(nums), max(nums), min(nums), sorted(nums)*. Use them in projects. But in a test you must be able to do it by hand.

## Trace with a list

```py
a = [3, 1, 4]
for i in range(1, len(a)):
    a[i] = a[i] + a[i - 1]
print(a)
```

::: What does it print?
? i goes from 1 to 2.
i = 1: a[1] = 1 + 3 = 4, so [3, 4, 4]
i = 2: a[2] = 4 + 4 = 8 (the *new* a[1]!)
= [3, 4, 8]. Each item is now the sum of all up to there.
:::

## Two names, one list

```py
a = [1, 2]
b = a
b.append(3)
print(a)
---
[1, 2, 3]
```

Surprise! With numbers *b = a* made a copy. With a list both names point to the *same* list, like two keys for one locker. A real copy: *b = a.copy()*.

**Try it:** given a list of daily steps, print (1) the best day as an index, (2) how many days were over the average, (3) the longest list of days in a row over 8,000. The third one is tricky. Which *two* counters do you need?

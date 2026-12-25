## A recipe that leaves the kitchen clean

Some cooks use every bowl and leave them standing about. Others take something, work on it and hand on a clean result. In functional programming you try to be the second kind. A function gets values and gives back a value. It does not change anything else: no variable outside, no list that was handed to it, no file. One says it has **no side effects**.

Why is that good? If you know what goes in, you know what comes out, today and tomorrow. You can test it alone. And a hundred processors can work on it at once without getting in each other’s way, because nobody changes what somebody else is just reading.

(This way of programming is not part of the Leaving Certificate. You will find it useful all the same in the *analytics* task, because it is made for lists of measurements.)

## Three tools for lists

Take the wind speeds, in km/h, measured on seven days: 18, 42, 65, 30, 71, 12, 55.

| Tool | Question | Length of the result |
| map | what becomes of **each**? | the same |
| filter | **which** may stay? | the same or shorter |
| fold (reduce) | what comes of **all together**? | one single value |

```py
from functools import reduce
wind = [18, 42, 65, 30, 71, 12, 55]
strong = list(filter(lambda w: w >= 50, wind))
metres = list(map(lambda w: round(w / 3.6), strong))
top = reduce(lambda a, b: a if a > b else b, wind)
print(strong)
print(metres)
print(top)
print(wind)
---
[65, 71, 55]
[18, 20, 15]
71
[18, 42, 65, 30, 71, 12, 55]
```

The last line shows that the old list has not been touched.

`lambda w: w >= 50` is a small function without a name. Read it: *for a w, tell me whether it is at least 50.*

## Fold, slowly

Fold is the hardest of the three. It takes the first two, makes one out of them, takes that with the third, and so on.

::: fold (+) with start value 0 on [4, 7, 2]
? Step by step
0 + 4 = 4
4 + 7 = 11
11 + 2 = 13
= 13
:::

With (×) you must start with **1**. If you start with 0, everything is 0. And with minus the order matters: from the left, 20, 5, 3 gives (20 − 5) − 3 = 12. From the right it would be 20 − (5 − 3) = 18.

## Functions are values too

You can store a function in a variable, put it in a list, hand it over and give it back. It is a **first-class** citizen of the language.

```py
def twice(f, x):
  return f(f(x))

def add_three(n):
  return n + 3

print(twice(add_three, 10))
print(twice(lambda n: n * n, 3))
---
16
81
```

Look closely: `add_three` without brackets is the function itself. With brackets it would be its result. A function such as `twice`, which takes a function as input, is called a **higher-order function**. *map* and *filter* are others.

If you put functions one after another, that is **composition**. In (g ∘ f)(x) the inner one, f, goes *first*, just as in mathematics.

## Head and tail

A list can be seen as a first item plus a rest.

- head [6, 1, 8] is **6**, a value
- tail [6, 1, 8] is **[1, 8]**, a list
- tail [5] is [], the empty list
- head [] is an error

The difference between *a value* and *a list* costs many marks. `tail` is always a list, even with one item in it.

With this you can do without loops. *The sum of a list is its head plus the sum of its tail, and the sum of the empty list is 0.*

```py
def total(items):
  if items == []:
    return 0
  return items[0] + total(items[1:])

print(total([6, 1, 8]))
---
15
```

## Chains: read them from the inside

> fold (+) 0 (map (×2) (filter (<10) [12, 3, 9, 15, 4]))

Begin with the innermost bracket. The filter leaves [3, 9, 4]. The map makes [6, 18, 8]. The fold gives 32.

Would it be the same with map first and then filter? The map gives [24, 6, 18, 30, 8], and only [6, 8] are less than 10. The fold gives 14. **Order counts.**

## Pure Python for everyday life

Most people write a *list comprehension* for the same thing: `[w / 3.6 for w in wind if w >= 50]`. That is map and filter in a single line. Use what your classmates can read.

## Check yourself

1. What is map (+1) [0, 5, 9]?
2. What is the head of the tail of [7, 3, 1]?
3. Why can a filter never give a longer list?

*Answers: 1. [1, 6, 10]. 2. 3. 3. It only decides about each item whether it stays. It never makes new ones.*

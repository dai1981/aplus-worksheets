## A street with houses, starting at number 0

```py
birds = ["robin", "wren", "blackbird", "blue tit"]
print(birds[0])
print(birds[3])
print(birds[-1])
print(len(birds))
---
robin
blue tit
blue tit
4
```

Why 0? The index says **how many steps you have to go from the beginning**. To the first house: none at all.

!cells robin wren blackbird blue_tit | 4 items, index 0 to 3

::: What happens?
? a) `birds[4]` b) `birds[2]` c) `birds[-2]`
= a) `IndexError: list index out of range` b) blackbird c) blackbird: the second from the back
:::

::: Always true
? What is the index of the last item in a list with 250 items?
= 249, or simply −1
:::

## A list can change

```py
queue = ["Ada", "Ben", "Cai"]
queue.append("Dee")
queue.pop(0)
queue[0] = "Beth"
queue.insert(1, "Eva")
print(queue)
---
['Beth', 'Eva', 'Cai', 'Dee']
```

::: Follow it line by line
after append: Ada, Ben, Cai, Dee
after pop(0): Ben, Cai, Dee
after queue[0] = …: Beth, Cai, Dee
= insert(1, "Eva") pushes the others back by one
:::

| | |
| `append(x)` | at the end |
| `insert(i, x)` | at place i |
| `pop(i)` | takes out place i, and gives it to you |
| `remove(x)` | looks for the *value* x and throws out the first one |
| `x in list` | True or False |

::: pop or remove?
? `nums = [2, 9, 5]`. What is left after a) `nums.pop(2)` b) `nums.remove(2)`?
= a) [2, 9]: the item in *place* 2 has gone. b) [9, 5]: the *value* 2 has gone
:::

## Two ways to walk down the street

```py
temps = [14, 17, 12, 19]
for t in temps:
    print(t, end=" ")
print()
for i in range(len(temps)):
    print(i, temps[i], end="; ")
---
14 17 12 19
0 14; 1 17; 2 12; 3 19;
```

Take the **first** if only the values matter. Take the **second** if you need the *place* too, or want to change something.

## Four patterns for everything

**Sum, count, highest, filter.** With these you can solve nine out of ten tasks.

```py
marks = [54, 71, 38, 90, 66]
total = 0
passed = 0
best = marks[0]
high = []
for m in marks:
    total = total + m
    if m >= 50:
        passed = passed + 1
    if m > best:
        best = m
    if m >= 70:
        high.append(m)
print(total / len(marks), passed, best, high)
---
63.8 4 90 [71, 90]
```

::: Why `best = marks[0]` and not `best = 0`?
= If all values were negative (temperatures!), 0 would win, although it isn’t in the list
:::

::: Change it
? How do you find the *place* of the best?
= Remember `place = 0`, go with `for i in range(len(marks))`, and when `marks[i] > marks[place]`, set `place = i`
:::

## Two lists side by side

```py
names = ["Ola", "Pip", "Rhys"]
points = [12, 30, 21]
for i in range(3):
    if points[i] > 20:
        print(names[i], "goes through")
---
Pip goes through
Rhys goes through
```

The same index joins what belongs together. But careful: sort *one* of the lists, and the points belong to the wrong people.

## A trap for the wide awake

```py
a = [1, 2, 3]
b = a
b.append(4)
print(a)
c = a[:]
c.append(5)
print(a, c)
---
[1, 2, 3, 4]
[1, 2, 3, 4] [1, 2, 3, 4, 5]
```

::: Why has *a* changed too?
= `b = a` makes no copy. It gives the *same* list a second name. A real copy is `a[:]` or `a.copy()`
:::

::: And never do this
? You remove items from a list while you are walking through it with *for*. What goes wrong?
= Everything behind moves up one, and the loop skips one. Better: build a **new** list with what you want to keep
:::

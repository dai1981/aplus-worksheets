## One box, many drawers

Your robot measures the distance twenty times. Twenty variables, *d1, d2, d3 …*? No: **one list**.

```py
distances = [31, 28, 40, 12]
print(distances[0])
print(distances[3])
print(len(distances))
---
31
12
4
```

The first drawer has the number **0**. In many tall buildings here it is just the same: you come in on the ground floor, and the first floor is above it.

::: Which drawer?
? towns = ["Ulundi", "Springbok", "Knysna"]. What is `towns[1]`?
0 is Ulundi, 1 is Springbok.
= Springbok
:::

## One past the end

Four items have the numbers 0 to 3. `distances[4]` leads to **IndexError**: *list index out of range*. The last one is always `len(…) - 1`, or simply `[-1]`.

::: The last number
? A list has 25 readings. What is the index of the last one?
= 24
:::

## Walking through

```py
marks = [45, 72, 38, 60]
total = 0
for m in marks:
    total = total + m
print(total / len(marks))
---
53.75
```

In each round *m* becomes the next value. You do not even have to know how long the list is.

## Three patterns that solve almost everything

**Adding up**: begin with 0, add each one.
**Counting**: begin with 0, add 1 *if* something is true.
**The largest**: begin with the *first* item, replace it when a larger one comes.

```py
marks = [45, 72, 38, 60]
passed = 0
best = marks[0]
for m in marks:
    if m >= 40:
        passed = passed + 1
    if m > best:
        best = m
print(passed, best)
---
3 72
```

::: Why not begin with 0?
? Three temperatures from a night in Sutherland: [−4, −7, −1]. Somebody begins the search for the *highest* with `best = 0`. What comes out?
No value is larger than 0, so 0 remains.
= 0, although it was never measured. Begin with the first item.
:::

## A list can grow

```py
stops = ["Bara", "Park Station"]
stops.append("Alex")
stops[0] = "Baragwanath"
print(stops)
---
['Baragwanath', 'Park Station', 'Alex']
```

`append` puts something at the end. With `stops[0] = …` you replace something.

## Smoothing out a nervous sensor

Cheap distance sensors sometimes jump: 31, 30, **2**, 31. If the robot believes the 2 it brakes for a ghost. So take the last three readings and use the **middle** one:

```py
last = [31, 2, 30]
last.sort()
print(last[1])
---
30
```

The ghost has gone. That is how real vehicles do it too, only with more readings.

::: What would the average do?
? (31 + 2 + 30) ÷ 3
63 ÷ 3
= 21: the ghost would still be in there
:::

## The radio station

Make a list of ten songs that you know. Write a program which (1) counts how many there are, (2) prints them with numbers beginning at **1** and not 0, (3) finds the longest title with `len`, (4) adds a new one if the user wishes. Then let two people exchange their lists and find the songs that appear in *both*. For that you need a loop in a loop, or the little word `in`. Try both ways.

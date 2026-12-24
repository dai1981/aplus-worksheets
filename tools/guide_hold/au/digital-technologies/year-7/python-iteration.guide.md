## Counting sheep, properly

A farmer has 5 paddocks and 40 sheep in each. **for** knows beforehand how often:

```py
total = 0
for paddock in range(5):
    total = total + 40
    print(paddock, total)
---
0 40
1 80
2 120
3 160
4 200
```

*range(5)* counts **0, 1, 2, 3, 4**. Five numbers, but no 5. If you want 1 to 5, write *range(1, 6)*.

::: What does range give?
? a) *range(3)* b) *range(2, 6)* c) *range(0, 20, 5)* d) *range(5, 0, -1)*
= a) 0 1 2 b) 2 3 4 5 c) 0 5 10 15 d) 5 4 3 2 1
:::

## while: until the rain comes

With the drought you don't know how many days it'll last. **while** asks before every round: *Is it still true?*

```py
hay = 100
days = 0
while hay >= 15:
    hay = hay - 15
    days = days + 1
print(days, hay)
---
6 10
```

::: Check it
? 100, 85, 70, 55, 40, 25, 10
= 6 rounds, and with 10 bales it's not enough any more
:::

::: And if *hay = hay - 15* was missing?
= *hay* would stay 100, and the condition would stay true. An **endless loop**. Ctrl + C stops it
:::

## Which one do I take?

| Situation | |
| every sheep in the list | for |
| 12 months | for |
| until the password's right | while |
| until the user types *stop* | while |

::: Which?
? a) print a 7 times table b) throw dice until there's a 6
= a) for b) while
:::

## A bucket in front of the loop

Almost every loop collects something. The **bucket** stands **in front**, gets something **inside**, and is emptied **afterwards**.

```py
rain = [0, 12, 3, 0, 25]
wet = 0
for mm in rain:
    if mm > 0:
        wet += 1
print("Wet days:", wet)
---
Wet days: 3
```

::: Change it so that it adds up the millimetres
= *wet = 0* → *total = 0*, no *if*, and *total += mm*. Result 40
:::

::: What comes out if *wet = 0* stands inside the loop?
= 1. It's emptied in every round, and only the last day (25 mm) counts
:::

## A loop in a loop: planting trees

```py
for row in range(3):
    line = ""
    for tree in range(4):
        line = line + "T "
    print(line)
---
T T T T 
T T T T 
T T T T 
```

::: How many times is *line + "T "* carried out? And *print*?
= 12 times, 3 times
:::

## Off by one

Fence posts! For 100 m with a post every 10 m you need **11** posts, not 10. If your result is always wrong by exactly one, look at the beginning and the end: *<* or *<=*? *range(n)* or *range(n + 1)*?

## Drought planner

Write a program that asks for the number of sheep, bales, and bales per day for each sheep. It counts day by day and warns when less than a week's supply is left. Then add rain: every 10th day (*day % 10 == 0*) the feed grows by 20 bales. Does it ever run out now? Try to find the number of sheep for which it's just enough.

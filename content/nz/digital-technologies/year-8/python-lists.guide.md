## Seven traps, seven numbers

A trapping group checks seven traps for rats and writes the catch in one row:

```py
catch = [2, 0, 5, 1, 0, 3, 1]
print(catch[0])
print(catch[2])
print(len(catch))
---
2
5
7
```

Not *catch1*, *catch2*, *catch3* … One name for the whole row. That works for seven traps and for seven thousand.

## Why does it start with 0?

!cells 2 0 5 1 0 3 1 | The index tells how far you walk from the start

The first trap is no steps away. So its index is 0.

::: The far end
? Which index does the last trap have? What happens with catch[7]?
= 6, or len(catch) − 1. catch[7] gives *IndexError*: there is no such trap
? What is catch[-1]?
= The last one, 1. Python counts backwards from the end
:::

Do not mix up **where** and **what**. catch[3] asks: what is at place 3? The answer is 1, and it has nothing to do with the number 3.

## Walk along the row

```py
catch = [2, 0, 5, 1, 0, 3, 1]
total = 0
empty = 0
for rats in catch:
    total = total + rats
    if rats == 0:
        empty = empty + 1
print(total, empty)
---
12 2
```

This is the most useful pattern in the whole year: **start value, walk along, look at each**.

::: Biggest of all
? How do you find the biggest number without *max*?
= Remember the first one. Walk along: if the next one is bigger, remember that instead. For this row: 2, 2, 5, 5, 5, 5, 5
? Why should you not start with 0?
= If all of the numbers are below zero, such as winter temperatures, 0 would win although it is not in the list
:::

## I need to know which one

```py
catch = [2, 0, 5, 1, 0, 3, 1]
for i in range(len(catch)):
    if catch[i] == 0:
        print("Check the bait in trap", i + 1)
---
Check the bait in trap 2
Check the bait in trap 5
```

People count from 1 and Python from 0. That is why there is a *+ 1* where a person reads it, and only there.

## Changing a list

| Write | Does |
| catch.append(4) | puts 4 at the end |
| catch[1] = 2 | puts 2 in place 1, the old value is gone |
| catch.insert(0, 9) | puts 9 at the front, all others move along |
| catch.remove(5) | takes out the first 5 |
| catch.sort() | puts them in order |

::: Think before you sort
? After *catch.sort()* the row is 0, 0, 1, 1, 2, 3, 5. What have we lost?
= We no longer know which trap was which. Work with a copy: sorted(catch)
:::

## Two rows side by side

```py
names = ["creek", "ridge", "hut"]
catch = [2, 0, 5]
best = 0
for i in range(len(catch)):
    if catch[i] > catch[best]:
        best = i
print("Most rats at the", names[best])
---
Most rats at the hut
```

We remember **the place** and not the number. With the place we can look into both rows.

## At home

Keep a list for a week: steps, the minutes the bus was late, how many tūī come to the feeder. Seven numbers are enough for total, average, biggest, and "how many days above 5?". Ask each question first with your finger on paper and then in Python.

## Try it yourself

1. How many values are **above** the average in catch? (The average is 12 ÷ 7, about 1.7. So 3.)
2. Print the list backwards without *reverse*.
3. What does the loop do if the list is empty? Try it. A good program does not fall over.

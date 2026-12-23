## A fence and its posts

`range(1, 6)` gives 1, 2, 3, 4, 5. The 6 is the wall you run up to, without touching it. Mixing this up is so common that it has a name: the **fence-post error**.

```py
print(list(range(5)))
print(list(range(2, 6)))
print(list(range(0, 20, 5)))
print(list(range(10, 0, -3)))
---
[0, 1, 2, 3, 4]
[2, 3, 4, 5]
[0, 5, 10, 15]
[10, 7, 4, 1]
```

::: How many times?
? a) `range(5)` b) `range(2, 6)` c) `range(3, 30)`
30 − 3 = 27
= 5, 4 and 27: end minus start
:::

::: The other way round
? You want 1 to 100, with both ends.
= `range(1, 101)`
:::

## Collecting in a loop: the bucket

```py
total = 0
for day in range(1, 8):
    total = total + day * 10
print(total)
---
280
```

Three parts, always the same: an **empty bucket** *before* the loop; *pour in* **inside** it; *look* **after** it.

::: Trace the first three turns
? day, and total afterwards
day 1: 0 + 10 = 10; day 2: 10 + 20 = 30; day 3: 30 + 30 = 60
= 10, 30, 60 …
:::

::: Bug hunt
? Someone puts `total = 0` *into* the loop. What is printed?
In the last turn: 0 + 70 = 70
= 70. The bucket is emptied every day
:::

**Counting** works in the same way, with `count = count + 1`.

## while: until something happens

*for* when you know how often. *while* when you **don’t**.

```py
savings = 50
weeks = 0
while savings < 180:
    savings = savings + 15
    weeks = weeks + 1
print(weeks, savings)
---
9 185
```

::: Check with a sum
180 − 50 = 130
130 ÷ 15 is about 8.7
= 9 weeks: right
:::

::: for or while?
? a) print a times table b) ask again until the password is right c) roll a die until a six comes d) greet each of 30 pupils
= for: a, d. while: b, c
:::

## A loop that never stops

```text
n = 10
while n > 0:
    print(n)
```

::: What is missing?
= `n = n - 1`. Nobody changes n, so 10 stays greater than 0 for ever. In an emergency press **Ctrl + C**
:::

::: Harder to see
? `n = 10`, `while n != 0:`, `n = n - 3`
10, 7, 4, 1, −2 …
= It jumps over the 0. Use `while n > 0:`
:::

## Asking stubbornly

```py
# input: 12
# input: 0
# input: 4
n = int(input("A number from 1 to 5: "))
while n < 1 or n > 5:
    print("Not allowed")
    n = int(input("Again: "))
print("Thank you:", n)
---
Not allowed
Not allowed
Thank you: 4
```

This is called **validation**. The first `input` stands *before* the loop, so that the condition has something to look at.

## Loops in loops: a seating plan

```py
for row in range(1, 4):
    line = ""
    for seat in range(1, 5):
        line = line + str(row) + "-" + str(seat) + "  "
    print(line)
---
1-1  1-2  1-3  1-4
2-1  2-2  2-3  2-4
3-1  3-2  3-3  3-4
```

::: How many seats?
3 × 4 = 12
? Which line is run most often?
= 12. The one furthest to the right
:::

::: A triangle of stars
? Write a program that prints 1, 2, 3, 4 stars underneath one another.
= `for n in range(1, 5):` and in it `print("*" * n)`. No second loop needed
:::

## Every minute?

::: Estimate
? A loop runs a million times, and each turn takes a thousandth of a second. How long is that?
1,000,000 ÷ 1,000 = 1,000 seconds
= Nearly 17 minutes. So take everything out of the loop that has to be done only once
:::

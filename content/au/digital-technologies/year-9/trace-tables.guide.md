## Follow the tracks

A good tracker doesn't guess where the animal went. He goes from print to print, and only claims what he sees. A **trace table** is the same thing for programs: one column for each variable, one line for each step, and **you** don't jump ahead.

```py
a = 3
b = 1
while a > 0:
    b = b * 2
    a = a - 1
print(b)
---
8
```

| a > 0? | b | a | output |
| | 1 | 3 | |
| yes | 2 | 2 | |
| yes | 4 | 1 | |
| yes | 8 | 0 | |
| no | | | 8 |

::: What does the program do altogether?
= It works out 2 to the power of a. You only see that when the table's finished
:::

## The rules of tracking

1. Only write something when it **changes**.
2. The right side of = is worked out with the **old** values.
3. After the last line of the loop you go **up** and check the condition again. That "no" is part of it as well.
4. Don't correct in your head what you think was *meant*.

::: Old or new?
```py
x = 5
y = 2
x = x + y
y = x - y
x = x - y
print(x, y)
---
2 5
```
x = 7. y = 7 − 2 = 5. x = 7 − 5 = 2
= They've swapped places, without a third variable
:::

## A trace with a list

```py
nums = [4, 9, 2, 7]
total = 0
big = nums[0]
for n in nums:
    total += n
    if n > big:
        big = n
print(total, big)
---
22 9
```

| n | total | n > big? | big |
| | 0 | | 4 |
| 4 | 4 | no | |
| 9 | 13 | yes | 9 |
| 2 | 15 | no | |
| 7 | 22 | no | |

## Find the culprit

It's supposed to add up the numbers from 1 to 5. That should be 15.

```py
s = 0
for i in range(1, 5):
    s = s + i
print(s)
---
10
```

::: Where does the track end too soon?
i: 1, 2, 3, 4. s: 1, 3, 6, 10
= The 5 never appears. *range(1, 6)*
:::

::: And here? It should count the even numbers in 3, 8, 6, 5
```py
c = 0
for n in [3, 8, 6, 5]:
    c = 0
    if n % 2 == 0:
        c += 1
print(c)
---
0
```
c: 0 | 0, 1 | 0, 1 | 0
= *c = 0* is inside the loop, so everything's forgotten each time
:::

## Two loops in each other

```py
for r in range(1, 4):
    line = ""
    for c in range(r):
        line += "*"
    print(line)
---
*
**
***
```

| r | c | line |
| 1 | 0 | one star |
| 2 | 0, 1 | one, two stars |
| 3 | 0, 1, 2 | one, two, three |

The inner one always runs to its end before the outer one takes a step.

::: How often is the inner line carried out?
= 1 + 2 + 3: six times
:::

## Is it worth it?

It's slow, and that's the point. In an exam you'll get marks for each right line. And at home: if a program does something silly, trace **one** short example by hand. Mostly you've found the bug by the third line.

## Lay a track

Write a program with 5 to 8 lines, one loop and one *if*, with a **mistake** hidden in it. Say what it's **supposed** to do. Swap, trace, find. You're not allowed to run it. Whoever needs the fewest lines of table wins.

## for: you know how often

```py
for i in range(3):
    print("row", i)
---
row 0
row 1
row 2
```

**range(3)** gives three numbers: 0, 1, 2. It begins with 0 and stops *before* 3. The variable i is called the **loop variable**. In each round it gets the next number, all by itself.

| You write | Numbers | How many? |
| `range(5)` | 0 1 2 3 4 | 5 |
| `range(2, 6)` | 2 3 4 5 | 6 − 2 = 4 |
| `range(1, 11)` | 1 to 10 | 10 |
| `range(0, 20, 5)` | 0 5 10 15 | steps of 5 |
| `range(5, 0, -1)` | 5 4 3 2 1 | backward |

Think of a train that goes "to Boston, but the doors do not open in Boston": you are out one stop earlier.

::: The last number
? `for i in range(4, 12): print(i * 3)` What is printed last?
The last i is 11, not 12.
11 × 3 = 33
= 33
:::

## while: you know only when to stop

```py
money = 50
weeks = 0
while money < 100:
    money = money + 15
    weeks = weeks + 1
print(weeks, money)
---
4 110
```

| Round | money < 100? | money | weeks |
| start | | 50 | 0 |
| 1 | true | 65 | 1 |
| 2 | true | 80 | 2 |
| 3 | true | 95 | 3 |
| 4 | true | 110 | 4 |
| | false | | |

The question is asked only **at the top** of each round. In the middle of round 4 money is already over 100, and still the rest of the round is finished. So we end with 110 and not with exactly 100.

::: How many numbers are printed?
? Start with `x = 5`. While `x < 60`: print x, then double it.
5, 10, 20, 40. Then x = 80, and 80 < 60 is false.<!--wrong-->
= 4 numbers. The 80 is never printed.
:::

## for or while?

- *Print all 30 names in the class* → for
- *Ask for the password until it is right* → while
- *Throw a die until you get a six* → while

Each *for* loop could be written as a *while* loop. You would need three things that *for* does for you: a start value, a condition, and a step.

```py
i = 1
while i < 4:
    print(i)
    i = i + 1
---
1
2
3
```

Forget the last line, and i stays 1 forever: an **infinite loop**. (Stop it with Ctrl + C.) So ask of every while loop: *What changes in here, and does it bring me closer to the end?*

## The pattern "collect"

```py
total = 0
for i in range(1, 6):
    total = total + i
print(total)
---
15
```

Start value **before** the loop, change **in** the loop, result **after** the loop. For a *product* begin with 1, because 0 × anything is 0.

::: 5 factorial
? `p = 1`, then `for i in range(1, 6): p = p * i`. What is p?
1 × 1 = 1, × 2 = 2, × 3 = 6, × 4 = 24, × 5 = 120
= 120
:::

## Indentation decides

```py
for i in range(2):
    print("tick")
    print("tock")
print("ring")
---
tick
tock
tick
tock
ring
```

Push *ring* in by four spaces, and it rings twice.

## Loops in loops

```py
for row in range(1, 4):
    line = ""
    for col in range(1, 5):
        line = line + str(row * col) + " "
    print(line)
---
1 2 3 4 
2 4 6 8 
3 6 9 12 
```

The inner loop runs through *completely* for each value of the outer one: 3 × 4 = 12 products.

## Digits of a number

This little loop appears in many tasks:

```py
n = 583
while n > 0:
    print(n % 10)
    n = n // 10
---
3
8
5
```

`n % 10` takes off the last digit, and `n // 10` throws it away. The loop ends when nothing is left.

::: Change one line
? How do you get the *sum* of the digits, that is, 16?
Start with s = 0 before the loop. Instead of printing, collect.
= s = s + n % 10
:::

**Your turn:** (1) Print the even numbers from 2 to 20 in two ways, once with a step and once with *if*. (2) A ball falls from 100 feet and always comes back up to half the height. After how many bounces does it rise less than 1 foot? *(7)*

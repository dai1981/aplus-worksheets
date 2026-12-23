## Five questions for every line of code

If you do not understand a program, go through it with these questions:

1. Is a value **created** or **changed**? (=)
2. Is something **asked**? (if, while)
3. How **often** does it run? (for, while)
4. What **type** is the value?
5. What does the user **see**? (print)

## Operators: the small print

| | Example | Result | Look out! |
| `/` | `8 / 2` | 4.0 | always a float |
| `//` | `17 // 5` | 3 | cuts off the rest |
| `%` | `17 % 5` | 2 | only the rest |
| `**` | `2 ** 5` | 32 | not `^` |
| `==` | `4 == 4.0` | True | compares |
| `!=` | `3 != 3` | False | not equal |

**What is % good for?** More than you think.

- *Even?* `n % 2 == 0`
- *Every 10th round?* `i % 10 == 0`
- *Around in a circle:* 10 o'clock plus 5 hours: `(10 + 5) % 12` gives 3
- *The last digit:* `n % 10`

::: Seconds into a clock
? 7,384 seconds. How many hours, minutes, seconds?
`7384 // 3600` gives 2, and 184 are left over
`184 // 60` gives 3, and 4 are left over
= 2 h 3 min 4 s
:::

## Constants

A value that never changes gets a name in capitals:

```py
TAX = 0.08
price = 50
print(price * (1 + TAX))
---
54.0
```

If the tax goes up, you change *one* line. And *TAX* tells the reader more than a lonely 0.08.

## Which loop, which branch?

!tree Do_you_repeat?(Is_the_number_known?(for,while),More_than_one_way?(if,just_steps)) yn | Choose the construct before you write the first line.

::: Name the construct
? (a) Throw dice until the sum is over 100. (b) Print a ticket for each of 40 guests. (c) Three prices depending on age. (d) Swap two variables.
= (a) while (b) for (c) if – elif – else (d) sequence
:::

## elif or a new if?

```py
mark = 95
if mark >= 60:
    print("pass")
if mark >= 90:
    print("excellent")
---
pass
excellent
```

```py
mark = 95
if mark >= 60:
    print("pass")
elif mark >= 90:
    print("excellent")
---
pass
```

In the second program "excellent" can **never** appear. Whoever has 90 has already been caught at 60. *So: in an elif chain begin with the strictest condition.*

## Fill in the blank: calculate backward

Many tasks give you the output and hide a number.

::: Which number is missing?
? b = 11, x = 5. Then `b = x`, then `x = b`, then `print(b + x * ?)`. It prints 55.
After the first line b is 5. Then x becomes 5 again (the 11 is gone!).
5 + 5 × ? = 55, so 5 × ? = 50
= 10
:::

::: Behind a loop
? `s = 0`, then `for i in range(1, ?): s = s + 4`. In the end s is 20.
20 ÷ 4 = 5 rounds. range(1, n) has n − 1 rounds.
= 6
:::

## Swap two values

b = 11, x = 5. The task above shows why *b = x, x = b* does not swap. There are two ways out:

```py
a, b = 3, 8
hold = a
a = b
b = hold
print(a, b)
a, b = b, a
print(a, b)
---
8 3
3 8
```

The second way works only in Python. The first one with a third variable works in every language.

## Loops: count exactly

| Loop | Rounds |
| `range(n)` | n |
| `range(a, b)` | b − a |
| `range(a, b, s)` | (b − a) ÷ s, rounded **up** |
| two nested loops | first × second |

::: How many stars?
? `for i in range(3, 20, 4):` and in it `for j in range(5):` print a star
i: 3, 7, 11, 15, 19 → 5 values. (17 ÷ 4 = 4.25, rounded up to 5.)
5 × 5
= 25
:::

## A program with everything

```py
SECRET = 37
# input: 50
# input: 30
# input: 37
tries = 0
guess = -1
while guess != SECRET:
    guess = int(input())
    tries += 1
    if guess < SECRET:
        print("too low")
    elif guess > SECRET:
        print("too high")
print("Right after", tries)
---
too high
too low
Right after 3
```

Find in it: the constant, the counter, the start value that makes the loop run at least once, and the place where text becomes a number.

**Make it better:** let the program stop after 7 tries. (Now the while loop needs *two* conditions. Is it *and* or *or*?)

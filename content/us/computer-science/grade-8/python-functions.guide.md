## A machine with a name

You have used functions for years: *print*, *input*, *len*. Now you build your own. A function is like a juice machine: you put something in, it does its work, and something comes out.

```py
def double(n):
    return n * 2

print(double(7))
print(double(10) + 1)
---
14
21
```

- **def** builds the machine. Nothing happens yet!
- `double(7)` switches it on. That is a **call**.
- **n** is the *parameter*: an empty slot. **7** is the *argument*: what you put into the slot.
- **return** puts the result in place of the call. So `double(10) + 1` becomes 20 + 1.

::: In what order?
? A program has 3 lines in a function and below it two normal lines. Which line runs first?
Python only *notes* the function. It runs it when it is called.
= the first normal line after the function
:::

## return or print?

This is the most common mistake in this topic. Compare:

```py
def show(n):
    print(n * 2)

def give(n):
    return n * 2

a = show(5)
b = give(5)
print(a)
print(b)
---
10
None
10
```

*show* writes 10 on the screen and hands back **nothing** (None). *give* writes nothing, but you can go on calculating with its result.

*Picture it:* you ask a friend for the time. *print* = he writes it on the board. *return* = he tells it to you, and you can use it.

After **return** the function is over. Lines below it are never reached:

```py
def grade(points):
    if points >= 50:
        return "pass"
    return "try again"

print(grade(72), grade(30))
---
pass try again
```

No *else* is needed, because with 72 points we are gone before the last line.

## Several slots

```py
def area(width, height):
    return width * height

print(area(4, 6))
print(area(height=6, width=4))
---
24
24
```

The **order** counts: the first argument goes into the first slot. For *area* it does not matter, but for `minus(3, 10)` it does.

::: Which slot gets which?
? `def f(a, b): return a * 10 + b`. What are f(3, 4) and f(4, 3)?
3 × 10 + 4 and 4 × 10 + 3
= 34 and 43
:::

## Functions in functions

Work from the **inside** to the outside.

::: f(f(2))
? `def f(x): return x * x + 1`
Inside: f(2) = 4 + 1 = 5
Outside: f(5) = 25 + 1 = 26
= 26
:::

::: Two functions
? add3(n) returns n + 3, and twice(n) returns n * 2. What are twice(add3(4)) and add3(twice(4))?
(4 + 3) × 2, and 4 × 2 + 3
= 14 and 11. The order makes a difference!
:::

## What happens in there stays in there

```py
total = 100

def add(a, b):
    total = a + b
    return total

print(add(2, 3))
print(total)
---
5
100
```

The *total* inside is a different one. It is a **local variable**: it is born with the call and forgotten at the end. That is good! In a big team nobody has to know which names the others use in their functions.

## Why bother?

Without functions:

```py norun
print("-" * 10)
print("MENU")
print("-" * 10)
print("-" * 10)
print("SCORE")
print("-" * 10)
```

With one:

```py
def title(text):
    print("-" * 10)
    print(text)
    print("-" * 10)

title("MENU")
title("SCORE")
---
----------
MENU
----------
----------
SCORE
----------
```

1. **Write once, use often.** A bug must be fixed in only one place.
2. **Read like a book.** The names tell you what is going on.
3. **Test small parts.** If *area* is right for three examples, you can forget about it.
4. **Share the work.** You write *draw_board*, and your friend writes *check_winner*.

::: Make it general
? You have wall_a(), which calculates 4 * 2.5, and wall_b(), which calculates 6 * 2.5. What would be better?
What is different becomes a parameter.
= `def wall(length): return length * 2.5`
:::

## Check your function

Before you use it, write down what must come out. Then let Python compare:

```py
def is_leap(y):
    if y % 400 == 0:
        return True
    if y % 100 == 0:
        return False
    return y % 4 == 0

for y in [2024, 2023, 1900, 2000]:
    print(y, is_leap(y))
---
2024 True
2023 False
1900 False
2000 True
```

Four tests, one for each way through the function.

**Your turn:** write (1) *bigger(a, b)*, which returns the larger number without *max*; (2) *count_even(nums)* for a list; (3) *fare(age, km)*: 2 dollars plus 20 cents per kilometer, and half of it under 14. First write down three test cases for each.

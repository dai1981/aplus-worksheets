## A machine with a funnel and a chute

Something goes in at the top, something comes out at the bottom. How it works inside need not interest the person who uses it.

```py
def vat(price):
    with_vat = price * 1.2
    return with_vat

print(vat(50))
bill = vat(20) + vat(10)
print(bill)
---
60.0
36.0
```

- `def` **builds** the machine. Nothing happens yet!
- `vat(50)` **uses** it. 50 is the *argument*, `price` inside is the *parameter*.
- `return` hands over the result, **and ends the function**.

::: What is printed?
? The program consists only of the three *def* lines.
= Nothing. A recipe is not a cake
:::

## return is not print

This is the most important difference on this page.

```py
def a(n):
    return n * 2

def b(n):
    print(n * 2)

x = a(5)
y = b(5)
print("x is", x)
print("y is", y)
---
10
x is 10
y is None
```

::: Explain the three lines
= `b(5)` *shows* the 10, but gives nothing back, so y is `None`. `a(5)` shows nothing, but x has the 10, and you can go on calculating with it
:::

*print* is for people. *return* is for the program.

## Where the line of the program goes

```py
def f(n):
    return n + 3

def g(n):
    return f(n) * 2

print(g(4))
print(f(g(1)))
---
14
11
```

::: Trace the second
g(1): f(1) is 4, times 2 is 8
f(8): 8 + 3 = 11
= 11. From the inside out, like brackets in maths
:::

## What happens in the function stays in the function

```py
score = 10

def cheat():
    score = 999
    print("inside:", score)

cheat()
print("outside:", score)
---
inside: 999
outside: 10
```

The *score* inside is a **local** variable, another box that happens to have the same name. When the function ends, it is gone.

::: How do you do it properly?
? The function should make the score 5 bigger.
= Put it in, and take it out: `def bonus(s): return s + 5`, and then `score = bonus(score)`
:::

## Several parameters, and default values

```py
def fare(miles, child=False):
    cost = 2.40 + miles * 1.10
    if child:
        cost = cost / 2
    return round(cost, 2)

print(fare(6))
print(fare(6, True))
print(fare(child=True, miles=2))
---
9.0
4.5
2.3
```

::: The order counts
? What happens with `fare(True, 6)`?
= No error, but nonsense: miles is True (which counts as 1), child is 6 (which counts as true). It returns 1.75
:::

## return in the middle

```py
def is_leap(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0

for y in [2024, 2026, 2000, 2100]:
    print(y, is_leap(y))
---
2024 True
2026 False
2000 True
2100 False
```

::: Why is no `else` needed?
= Because after a *return* it is over. Only those get to the last line who have not left already
:::

## Take a long program apart

A hangman game of 80 lines in one piece: nobody finds a mistake in it. As a plan with functions:

```text
word = choose_word()
while not finished(word, guessed):
    show(word, guessed)
    letter = ask_letter(guessed)
    guessed.append(letter)
show_result(word, guessed)
```

::: What are the advantages?
= You can read it like a table of contents. Each function can be **tested** on its own. Three people can write at the same time. And next time you can use *ask_letter* again
:::

**Test a function** with values whose result you know, edge cases included.

```py
def average(marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)

print(average([4, 6]) == 5)
print(average([7]) == 7)
print(average([]) == 0)
---
True
True
True
```

::: Which test would have crashed without the *if*?
= The empty list: dividing by 0
:::

::: Good names
? What would you call functions that a) say whether a password is long enough b) turn miles into km c) draw the board?
= For example a) `is_long_enough` b) `miles_to_km` c) `draw_board`. A verb, or *is_* for a question
:::

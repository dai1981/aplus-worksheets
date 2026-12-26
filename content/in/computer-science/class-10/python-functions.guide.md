## The tiffin service principle

You ring up a tiffin service and say: two rotis, no onion. An hour later the box arrives. You do not know how the kitchen works, and you need not. You gave something, something came back. That is a **function**.

```py
def tiffin(rotis, sweet):
    price = 40 + rotis * 6
    if sweet:
        price = price + 15
    return price

print(tiffin(2, True))
print(tiffin(4, False))
---
67
64
```

`def` gives the kitchen a name. In the brackets stand the **parameters**, that is `rotis` and `sweet`. The values that you hand over, `2` and `True`, are the **arguments**. With `return` the box goes back to the caller.

Defining is not cooking. If you leave out the two print lines, the program shows nothing at all. A function works only when it is **called**.

## return or print?

This is the point at which most people stumble.

```py
def a(n):
    return n * 2

def b(n):
    print(n * 2)

x = a(5)
y = b(5)
print(x, y)
---
10
10 None
```

The first 10 was shouted out by `b` itself. But `b` gives nothing back, and therefore `y` holds `None`, the Python word for *nothing*. With `x` you can go on calculating, with `y` you cannot. Rule: a function that works out something returns it. Printing is left to the program outside.

## A call inside a call

Work from the inside to the outside, as with brackets in algebra.

::: The onion
? `def f(n): return n * 3 - 2`. What is `f(f(4))`?
Inside: f(4) = 4 × 3 − 2 = 10.
Outside: f(10) = 10 × 3 − 2 = 28.
= 28
:::

A typical wrong answer is 20: somebody doubled the 10. The second call, however, goes through the entire machine once more.

If there is a gap in the function, put the choices in one after another and calculate.

::: The missing number
? `def g(n): return n * __ + 1`. The program prints `g(g(2))` and shows 22. Which number belongs in the gap?
Try 2: g(2) = 5 and g(5) = 11. Too small.
Try 3: g(2) = 7 and g(7) = 22. It fits.
= 3
:::

## What happens in the kitchen stays there

```py
total = 100

def add_tip(bill):
    total = bill + 10
    return total

print(add_tip(50))
print(total)
---
60
100
```

There are two variables called `total`. The one inside is **local**: it is born with the call and vanishes at the `return`. The one outside is **global** and does not notice anything. That is an advantage. Otherwise you would have to know all the names in the kitchen before ordering.

## After return the door is shut

```py
def sign(n):
    if n < 0:
        return "minus"
    if n == 0:
        return "zero"
    return "plus"
    print("Never reached")

print(sign(-4), sign(0), sign(9))
---
minus zero plus
```

At the first `return` the function ends. This is why no `else` is needed here. The last print is dead code; Python does not even complain about it.

## A loop in a function: watch the margin

::: Two versions, one space apart
? A function goes through 3, 5, 9 and adds them up. In version A the `return` stands under the `for`, in version B it stands under the line inside the loop. What do they return?
A: the loop ends first, then comes the return.
B: the return comes in the first round, when the sum is only 3.
= A returns 17, B returns 3
:::

If a function gives back the first value only, look at the margin of the `return`.

## Why bother?

- **Once written, often used.** The GST calculation stands in one place. If the rate changes, one line changes.
- **Tested in small pieces.** `tiffin(0, False)` must be 40. Three such tests take a minute.
- **Readable.** `if is_leap(year):` reads like a sentence.
- **Shared work.** You write one function, a friend the next.

A good function does one thing and has a verb in its name: `find_largest`, `count_vowels`, `is_even`.

## Where it is asked

The Computer Applications course in Class X does not test Python. In Computer Science, functions are at the heart of the Class XII paper, there with default values and with the word `global`. If you can explain today what `None` is doing in the output above, you have a head start of two years.

## A kitchen of your own

Write three functions for a shop: `cost(price, number)`, `discount(sum)`, which takes 10 % off from ₹500 upwards, and `bill(price, number)`, which uses the other two. Before you run it, write down on paper what `bill(120, 5)` must give. If the paper and the screen agree, both of you are probably right.

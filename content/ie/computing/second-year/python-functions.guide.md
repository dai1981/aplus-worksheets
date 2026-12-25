## A recipe card for the computer

If a cookery book had to explain how to make white sauce in every recipe that needs it, it would be twice as thick. So it explains white sauce once, gives it a name, and from then on it just says “see page 12”. A function is that page 12.

```py
def fare(adults, children):
  cost = adults * 7 + children * 3
  return cost

print(fare(2, 3))
print(fare(1, 0))
---
23
7
```

Read the two halves separately. The lines under `def` are the recipe. Nothing is cooked while Python reads them. The work happens on the line with `fare(2, 3)`, and that is the **call**.

!flow fare(2, 3) is called ; adults becomes 2, children becomes 3 ; cost is 23 ; return sends 23 back to the call

## Parameter or argument?

The names in the `def` line, *adults* and *children*, are **parameters**: empty boxes with a label. The values in the call, 2 and 3, are **arguments**: what you put into the boxes. They are matched by their position, so `fare(3, 2)` is a different family.

## return is not print

This is the point where most programs go wrong.

| | print(x) | return x |
| Who gets the value? | the person at the screen | the line that called the function |
| Can the program go on using it? | no | yes |
| What happens next in the function? | the next line | the function is over |

```py
def double_a(n):
  print(n * 2)

def double_b(n):
  return n * 2

x = double_a(5)
y = double_b(5)
print(x, y)
---
10
None 10
```

`double_a` showed 10, but it handed nothing back, so `x` is `None`. If you find *None* in your output, look for a missing return.

A subprogram that does something without giving a value back is often called a **procedure**. In Python both are written with `def`.

## Inside out

`f(f(2))` looks like a riddle. Work from the inner brackets outwards and write the numbers down.

::: def f(n): return n * 5 - 4
? What is f(f(2)) + f(1)?
inner call: f(2) = 10 − 4 = 6
outer call: f(6) = 30 − 4 = 26
the other one: f(1) = 5 − 4 = 1
26 + 1 = 27
= 27
:::

## Why bother?

Imagine that the price for children goes up. With the function you change **one** line. Without it you hunt through the whole program and forget one place.

There are three more reasons, and they matter when two or three of you build a project together, as you do in the Coding short course:

- You can **share out the work**. One person writes `draw_board()`, another `check_winner()`.
- You can **test** one piece alone: `print(fare(0, 0))` must give 0.
- Your main program reads nearly like English.

Good names help. A function that does something is best called by a verb: `find_total`, `ask_name`, `is_valid`.

## What happens in the function stays there

Variables made inside a function are **local**. They disappear when it ends. If you try to print `cost` outside `fare`, you get a `NameError`. That is not Python being unfriendly. It means that your partner can use the name *cost* somewhere else without breaking your code.

## Build one

Write `minutes(hours, mins)` that gives the total number of minutes. Test it with three calls whose answers you know: 0 hours 0, 1 hour 30, and 2 hours 5. Then write `film_end(start, length)` using it.

```py
def minutes(hours, mins):
  return hours * 60 + mins

print(minutes(0, 0), minutes(1, 30), minutes(2, 5))
---
0 90 125
```

## Check yourself

1. def g(a, b): return a - b. What is g(4, 9)?
2. def h(n): return n + 3. What is h(h(h(1)))?
3. A function has the lines `return 5` and then `print("Bye")`. When do you see *Bye*?

*Answers: 1. −5. 2. 10: 1, 4, 7, 10. 3. Never. return ends the function.*

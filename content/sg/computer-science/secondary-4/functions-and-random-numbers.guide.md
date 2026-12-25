## Give a job a name

When you order *kopi C siew dai*, nobody explains the ten steps behind the counter. The name stands for the whole recipe. A **function** does the same in a program: you write the recipe once and call it by name as often as you like.

```py
def fare(stops):
  cost = 1.19 + 0.05 * stops
  return round(cost, 2)

print(fare(4))
print(fare(10) + fare(4))
---
1.39
3.08
```

1. `def` only *stores* the recipe. Nothing is cooked yet.
2. The call `fare(4)` puts 4 into the **parameter** `stops`.
3. `return` hands the result back to the place of the call.
4. The program goes on with this value, as if you had written 1.39 there.

*Parameter* is the empty box in the definition, *argument* the value you put in. (The fares here are invented.)

## return is not print

This confuses more students than anything else in the unit.

| | print(x) | return x |
| goes to | the screen | the program |
| can be used in a sum | no | yes |
| ends the function | no | yes, at once |

A function without return gives back `None`. If your program shows the word None somewhere, look for a missing return.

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

## Work from the inside out

::: Nested calls
? def change(n): return n * 2 + 1. What is change(change(2))?
inside: 2 × 2 + 1 = 5
outside: 5 × 2 + 1 = 11
= 11
:::

::: Two calls in one line
? def change(n): return n * 3 + 2. What is change(4) + change(1)?
4 × 3 + 2 = 14
1 × 3 + 2 = 5
14 + 5 = 19
= 19
:::

Write the inner result above the brackets. Then the outer call is as easy as the first one.

## Local and global

A variable that is born inside a function is **local**. It exists only while the function runs, and nobody outside can see it. A variable at the left margin is **global**.

```py
total = 100

def add(n):
  total = 5
  total = total + n
  return total

print(add(3), total)
---
8 100
```

Two different variables share the name `total` here. The one outside stays 100. This is good news, as functions cannot spoil each other’s work by accident. If you really want to change the outer one, you must say `global total`. Usually it is better to use parameters and return.

## Why bother?

- **Test one part at a time.** You can check `fare(0)` alone.
- **Change in one place.** New fares? One line.
- **Read faster.** `if is_valid(code):` tells a story.

This is the *modular approach* in the words of the syllabus.

## Chance: importing random

Python does not load everything at the start. `import random` fetches a **module** with extra functions.

- `random.randint(1, 6)`: a whole number, and both ends can appear
- `random.random()`: a decimal from 0 up to, but not including, 1

::: How many values are possible?
? random.randint(4, 17)
17 − 4 = 13 steps
the 4 itself counts as well
13 + 1 = 14
= 14 different values
:::

To get a random *even* number from 2 to 20, choose from 1 to 10 and double it: `random.randint(1, 10) * 2`. Shrinking and stretching like this solves most questions of this kind.

Compare: `randint(1, 6)` includes the 6, `range(1, 6)` does not include it. The two rules are different, and there is no trick except to know them.

## Test a random program

You cannot predict one throw, but you can look at many.

```py
import random
random.seed(7)
ok = True
for i in range(1000):
  n = random.randint(1, 6)
  if n < 1 or n > 6:
    ok = False
print(ok)
---
True
```

`random.seed(7)` makes the "chance" repeat itself, which is handy while you look for a mistake.

## Build something

Write `draw(names)`, which returns one name from a list by chance, so that nobody can complain about who presents first. You need `randint(0, len(names) - 1)`. Why the minus 1?

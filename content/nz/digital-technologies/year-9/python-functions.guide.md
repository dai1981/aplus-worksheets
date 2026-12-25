## A machine on the bench

Put in a sheet of dough, turn the handle, and out comes a round pie lid. You do not think any more about how it works. You use it a hundred times. A **function** is a machine like that.

```py
def ferry_cost(adults, children):
    total = adults * 28 + children * 14
    return total

print(ferry_cost(2, 3))
print(ferry_cost(1, 0))
---
98
28
```

| Word | Here |
| name | ferry_cost |
| parameters | adults, children |
| arguments | 2 and 3 |
| return value | 98 |

With *def* you only **build** the machine. Nothing happens until you **call** it, with the brackets.

## return is not print

::: The most common muddle
? A function ends with *print(total)* instead of *return total*. What is the result of *x = ferry_cost(2, 3) + 10*?
= It shows 98 on the screen and then crashes with a *TypeError*: the function gave back *None*, and None + 10 does not work
:::

*print* shows something to a person. *return* gives something to the program. After *return*, the function is over; lines below it are never reached.

## From the inside out

```py
def step(n):
    return n * 2 + 1

print(step(step(3)))
print(step(3) + step(4))
---
15
16
```

::: By hand
? Work out *step(step(step(1)))*.
= step(1) = 3. step(3) = 7. step(7) = **15**
:::

## What happens inside stays inside

```py
def add_gst(price):
    price = price * 1.15
    return round(price, 2)

price = 40
print(add_gst(price))
print(price)
---
46.0
40
```

The *price* in the function is a copy with the same name. Outside, nothing has changed. If you want the new value, you have to catch it: *price = add_gst(price)*.

::: Go backwards
? A thing costs $46 **with** GST. A student takes off 15% and gets $39.10. What is wrong?
= The 15% was added to the 40, not to the 46. You have to divide: 46 ÷ 1.15 = 40
:::

## Why bother?

Without functions, the ferry price would be worked out in seven places. When it goes up, you change six of them.

- **once** written, used often,
- **tested by itself**,
- with a good name, the main program reads like a story.

```py
def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

for y in [2024, 2026, 2100, 2000]:
    print(y, is_leap(y))
---
2024 True
2026 False
2100 False
2000 True
```

::: Choose the tests
? Why just these four years?
= Each one tests another part of the rule: normal leap year, no leap year, the exception with 100, the exception to the exception with 400
:::

## One machine, one job

::: Too much at once
? A function is called *read_and_check_and_print_and_save*. What do you say to its owner?
= Make four of it. A name with *and* in it nearly always tells you that there are two functions in one
:::

## At home

Write a function *kilometres_left(litres, use_per_100)* for the family car. Try it on the next long drive. How close was it? What changes the use (hills, a trailer, speed)? Do you want a third parameter?

## Try it yourself

1. *biggest(a, b, c)* without *max*.
2. *initials("Aroha Smith")* gives A.S.
3. *to_maori_number(n)* for 1 to 10, with a list. What should it return for 11? Decide, and write it down for whoever uses it.

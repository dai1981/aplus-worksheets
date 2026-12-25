## The river level program

After heavy rain a sensor sends the height of the river every ten minutes. Someone needs a program that says when it is getting dangerous. It needs everything that belongs to the basics, and nothing more.

```py
WARNING = 3.0
readings = [1.8, 2.4, 2.9, 3.0, 3.6, 3.1]
count = 0
highest = readings[0]
for level in readings:
    if level > highest:
        highest = level
    if level >= WARNING:
        count = count + 1
print("Highest:", highest)
print("Above the warning level:", count * 10, "minutes")
---
Highest: 3.6
Above the warning level: 30 minutes
```

::: Find the three blocks
? Where are sequence, selection and iteration? What is constant, what is variable?
= Sequence: the lines one after the other. Iteration: *for*. Selection: both *if*. *WARNING* is a constant (capitals say: hands off), *count*, *highest* and *level* are variables
:::

Why a constant? If the council changes the limit to 2.8, you change **one** line, at the top, where everybody can see it.

## The operators

| Write | 23 and 5 | Say |
| 23 / 5 | 4.6 | divided |
| 23 // 5 | 4 | how many whole times |
| 23 % 5 | 3 | what is left over |
| pow(2, 5) | 32 | to the power of (or two stars) |

::: What is % good for?
? *Is n even? The last digit of n? Which weekday is it in 100 days, if today is Friday?*
= n % 2 == 0. n % 10. 100 % 7 = 2, so two days after Friday: Sunday
:::

## Input: people type anything

```py
text = "abc"
if text.isdigit():
    age = int(text)
    print("Next year:", age + 1)
else:
    print("Please type a whole number.")
---
Please type a whole number.
```

Without the check, *int("abc")* stops the program. The first thing that other people do with your program is something that you did not expect.

## for or while?

```py
level = 2.0
hours = 0
while level < 3.0:
    level = level + 0.3
    hours = hours + 1
print(hours)
---
4
```

::: By hand
? Write down level after each hour.
= 2.3, 2.6, 2.9, 3.2. After four hours
? Why not *for*?
= Because the number of rounds is exactly what we want to find out
:::

**Three things belong to every *while***: a start value, a condition, and something inside that changes it. If the third is missing, it runs for ever.

## Off by one

::: How often?
? *for i in range(1, 10)*, *for i in range(10)*, *i = 1, while i <= 10: i = i + 1*
= 9 times. 10 times. 10 times
? A fence is 50 m long with a post every 5 m. How many posts?
= 50 // 5 = 10 gaps, so **11** posts. The same mistake, made of wood
:::

## Mistakes you can hear, and mistakes you cannot

::: What sort?
? *pritn("Hi")*. *if x = 5:*. *average = a + b / 2*.
= Runtime error: it starts, then *NameError*. Syntax error: it does not start at all. Logic error: it runs, but only b is halved. Brackets!
:::

The last kind is found only by those who worked out one example by hand beforehand.

## Programs for people

If you later choose digital technologies for **NCEA Level 1**, one of the standards is about making a program. What counts there is not length. It is clear names, comments that say *why*, sensible structure, and tests with normal values, limits and nonsense. You can start all of that today.

## At home

Look up the river nearest to you on your regional council's website: many put up the level every few minutes. Copy twelve values into the list above. What limit would you take, and who could tell you whether it makes sense?

## Try it yourself

1. Add the **lowest** value and the average (two places after the point).
2. Say at which reading the warning level was reached for the first time.
3. What does your program do with an empty list? Make it say something sensible.

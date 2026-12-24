## A road trip, line by line

Mount Isa to Townsville: 905 km. The ute needs 11 litres for 100 km, and out here a litre costs $2.15. The computer reads your program the way you read a road trip plan: from the top down, one line after the other, without looking ahead.

```py n
distance = 905
use = 11
price = 2.15
litres = distance / 100 * use
cost = litres * price
print(round(litres, 2))
print(round(cost, 2))
---
99.55
214.03
```

::: What if lines 1 and 4 swapped places?
= *NameError*: in line 1 *distance* doesn't exist yet. Python can't look into the future
:::

## The arrow that looks like an equals sign

Read **=** as "gets": *litres **gets** distance / 100 * use*. First the right-hand side is worked out, then the result goes into the box on the left.

```py
km = 100
km = km + 50
km += 25
print(km)
---
175
```

In maths *km = km + 50* would be nonsense. In Python it means: take the old value, add 50, put it back.

::: Copy or link?
```py
a = 5
b = a
a = 9
print(b)
---
5
```
= 5. *b* got the **value** that *a* had at that moment. What happens to *a* afterwards doesn't bother *b*
:::

## Three kinds of dividing

905 km, a break every 200 km:

```py
print(905 / 200)
print(905 // 200)
print(905 % 200)
---
4.525
4
105
```

*/* the exact answer. *//* how many **whole** ones: 4 breaks. *%* what's **left**: 105 km after the last break.

::: 200 minutes: how many hours and minutes?
? Use 60
= *200 // 60* → 3 and *200 % 60* → 20: 3 h 20 min
:::

## Asking the driver

```py
# input: Birdsville
town = input("Where to? ")
print("Off to", town + "!")
---
Off to Birdsville!
```

What comes out of **input()** is always **text**. Even if somebody types 95.

::: Why does this crash?
? *fuel = input("Litres? ")* and then *print(fuel * 2.15)*
= Text times a decimal doesn't work: *TypeError*. It has to be *fuel = float(input("Litres? "))*
:::

::: And why does *print("95" * 2)* not crash?
= Text times a **whole** number means: say it twice. You get 9595. That's worse than a crash, because nobody notices
:::

## Error messages are road signs

They tell you the **line** and the **kind**. Read the **last** line first.

| Message | Usually means |
| NameError | typed wrongly, or not made yet |
| SyntaxError | bracket or quotation mark missing, often in the line **above** |
| TypeError | text and number mixed |
| ValueError | *int("ten")*: that isn't a number |

## Your trip

Write the program for a journey you'd like to make. Inputs: kilometres, litres per 100 km, price. Outputs: cost, whole hours at 90 km/h, number of breaks. Then check **one** line with a calculator. And last of all: what does it do if somebody types *0* or *nine hundred*?

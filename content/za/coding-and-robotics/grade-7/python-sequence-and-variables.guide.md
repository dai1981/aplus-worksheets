## From blocks to lines

In Scratch you drag a block. In Python you type a line. The idea is the same, one after another from top to bottom, only now you must spell correctly. `Print` is not `print`. This is irritating for a week, and then your fingers know it.

```py
print("Molo!")
print("I am a robot.")
---
Molo!
I am a robot.
```

::: Which line does Python not like?
? `print("Hello)`
= The second quotation mark is missing.
:::

## A box with a name

A **variable** is a box with a label. `battery = 100` reads: *put 100 into the box battery.* The arrow in your head points to the **left**.

```py
battery = 100
battery = battery - 15
print(battery)
---
85
```

In mathematics the second line would be nonsense. In Python it means: take what is in it, subtract 15, put it back. The old value is gone.

::: Trace table
? `a = 4` / `b = a + 3` / `a = 10`. What is in b now?
b was worked out when a was still 4. Nobody works it out again.
= 7
:::

## Words and numbers

- **int**: whole number, `7`
- **float**: with a decimal point, `2.5`. In South Africa we write 2,5 on paper, but Python wants the *point*.
- **str**: text, always in quotation marks, `"7"`

```py
print(7 + 7)
print("7" + "7")
---
14
77
```

::: Which type?
? the robot’s name; its weight 1,2 kg; the number of its wheels
= str, float, int
:::

## input() always gives text

What someone types arrives as text, even if it looks like a number. So wrap it: `int(input(...))`.

```py
# input: 6
trips = int(input("How many trips? "))
print("That costs R", trips * 18)
---
That costs R 108
```

## Sharing without quarrelling: // and %

`//` tells you how many times it fits *completely*, `%` what is **left over**. 50 learners, 15 seats in a taxi:

```py
print(50 // 15)
print(50 % 15)
---
3
5
```

Three taxis are full and five learners are still standing there. So you need *four* taxis. The computer has calculated correctly, but you have to do the thinking.

::: By hand
? What are 23 // 4 and 23 % 4?
4 × 5 = 20, 3 left
= 5 and 3
:::

## The error message is your friend

Python tells you the **line** and the **kind**. *SyntaxError*: it cannot read it. *NameError*: it does not know this word, usually a typing mistake. *TypeError*: text and number mixed up. Read the *last* line first. And look also at the line **above** the one named; that is where the bracket is often missing.

::: Which error?
? `batery = 90` / `print(battery)`
= NameError: *battery* does not exist, the box is called *batery*.
:::

## Names that help

`t` might be time, temperature or taxi. `temperature` can only be one thing. No spaces, no number in front: `left_motor` is good, `left motor` and `2motor` are not possible.

## The robot’s logbook

Your robot drives 20 cm per second and uses 2% of its battery per metre. Write a program with the variables *seconds*, *speed*, *battery*. It should print how far it has come and how much battery is left. First work out one example **on paper**, then run the program and compare. If the two do not agree, find out who was wrong. (It may be the paper.)

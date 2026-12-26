## At the crossroads

Until now your program ran down one straight road. With **if** there comes a fork. The program asks a question that has only two answers: **True** or **False**.

```py
distance = 15
if distance < 20:
    print("stop")
else:
    print("drive on")
print("ready")
---
stop
ready
```

Look at the last line. It is not indented, so it belongs to neither road. It is *always* carried out.

## Colon and four spaces

Every `if` line ends with a **colon**. What belongs to it is **indented**. In Scratch the block shows you what lies inside it; in Python the empty space at the beginning does so. Without a colon: *SyntaxError*. With the wrong indentation: a robot which does strange things without complaining. The second one is worse.

::: What is missing?
? `if light < 100` and below it, indented, `lamp = "on"`
= the colon after 100
:::

## One = puts in, two == ask

`x = 5` puts 5 into the box x. `x == 5` asks whether 5 is in it. The other questions: `<`, `>`, `<=`, `>=`, `!=` (not equal).

::: True or False?
? speed = 40. What is `speed >= 40`? And `speed != 40`?
= True; False
:::

## More than two roads: elif

```py
mark = 63
if mark >= 80:
    print("outstanding")
elif mark >= 60:
    print("substantial")
elif mark >= 40:
    print("adequate")
else:
    print("not yet")
---
substantial
```

Python goes from top to bottom and takes **the first** true road. After that it does not look at the rest. 63 is also more than 40, but nobody asks about that any more.

::: Turned upside down
? What would the program print for 63 if `mark >= 40` stood at the very top?
40 is asked first, and 63 is more.
= “adequate”: wrong. The strictest question must come first.
:::

## Both, or at least one

`and`: both must be true. `or`: one is enough. `not`: turns it round.

```py
wall = True
battery = 12
if wall or battery < 10:
    print("stop")
if wall and battery < 10:
    print("call for help")
---
stop
```

::: Think
? The gate should open if the button is pressed **and** nothing is in the way. pressed = True, blocked = True. Does it open?
`pressed and not blocked`: True and False
= no
:::

## Test the edges

If the border is 20, try 19, 20 and 21. If the border values are right, the rest is nearly always right too. Make a small table: *input, what I expect, what comes out.* That is how professionals work as well.

## A line follower in five lines

A sensor looks at the floor: small numbers are dark, large ones light. A robot is to keep to the *edge* of a black line: when it is dark, a little to the right, when light, a little to the left.

```py
floor = 35
if floor < 50:
    print("turn right a little")
else:
    print("turn left a little")
---
turn right a little
```

In a loop, many times a second, it wobbles along the line. It is no more than that!

## Your own quizmaster

Write a program that puts one question about your town: *How many bridges does it have?* It must react in **three** different ways: right; nearly right (one off); far away. Test it with all three. Then exchange with a neighbour and try to break the other’s program: with a word instead of a number, with −5, with nothing at all. Every crash is a present: now you know what is still missing.

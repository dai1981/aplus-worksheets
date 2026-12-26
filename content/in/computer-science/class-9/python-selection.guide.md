## The turnstile knows only two answers

At a metro gate you hold your card against the reader. The gate asks one thing: is the balance at least the lowest fare? It opens or it stays shut. There is no “perhaps”. Every decision in a program is of this kind, however long the program may be. A **condition** is an expression whose value is `True` or `False`.

```py
# input: 8
balance = int(input("Balance: "))
if balance >= 10:
    print("Gate opens")
else:
    print("Please recharge")
print("Have a good day")
---
Please recharge
Have a good day
```

Three things carry the meaning: the colon at the end of the question, the indented lines that belong to it, and the return to the left margin. The last line is not indented, so everybody gets the good wish.

## Six ways to compare

| Sign | Read it as | With x = 7 |
| == | is equal to | x == 7 is True |
| != | is not equal to | x != 7 is False |
| < | is less than | x < 7 is False |
| > | is more than | x > 6 is True |
| <= | is at most | x <= 7 is True |
| >= | is at least | x >= 8 is False |

One `=` stores, two `==` ask. `if x = 7:` stops with a syntax error, for Python refuses to guess which of the two you meant. The signs `≤` and `≥` from your maths book do not exist on the keyboard, so they are written with two characters, the `=` always second.

## A ladder of questions

With `elif` you climb down a ladder and stop at the first rung that holds.

```py
temp = 34
if temp > 40:
    print("Heat wave: stay inside")
elif temp > 30:
    print("Hot: carry water")
elif temp > 20:
    print("Pleasant")
else:
    print("Take a shawl")
---
Hot: carry water
```

34 is also more than 20. Yet “Pleasant” is not printed, since the ladder is left after the first `True`. The rest is not even looked at.

::: What if the order is turned round?
? Somebody writes the ladder with `temp > 20` first, then `temp > 30`, then `temp > 40`. What is printed for 45?
The first question is 45 > 20, and that is True.
The ladder is left at once.
= Pleasant, in a heat wave: with “more than”, begin with the largest number
:::

Four separate `if` lines are something else again. Each of them is asked, so 45 would print three messages.

## Joining two questions

`and` wants both. `or` is content with one. `not` turns the answer round.

| A | B | A and B |
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

For `or` only the last row gives False. Think of a school trip: “signed form **and** fee paid” is strict; “mother **or** father signs” is generous.

::: Take it apart, then put it together
? x = 20 and y = 2. What is the value of `not (x > 3 and y < 19)`?
Inside first: 20 > 3 is True and 2 < 19 is True.
True and True gives True.
`not` turns it round.
= False
:::

A useful rule saves work: `not (A and B)` is the same as `(not A) or (not B)`. You will meet it in Class XI under the name of De Morgan.

## A trap with every language of the world

In speech we say “if the day is Saturday or Sunday”. Python reads this differently.

```py
day = "Monday"
if day == "Saturday" or "Sunday":
    print("Holiday")
if day == "Saturday" or day == "Sunday":
    print("Really a holiday")
---
Holiday
```

The first condition asks `day == "Saturday"` and then, quite separately, `"Sunday"`. A text that is not empty counts as true. So the program declares a holiday on Monday. Write the comparison out in full on both sides.

## Marks at the edge

Suppose a school prints “pass” from 33 marks onwards. Then `marks > 33` is wrong for exactly one child: the one with 33. Test every program with the number just below the edge, the edge and the number just above it. Three tests, half a minute, and nobody is treated unfairly.

::: Which error is it?
? A program shows “fail” for 33 marks although it should show “pass”. It does not stop and no red text appears. Is this a syntax error or a logic error?
Python could read every line, so the grammar is right.
The result is wrong because `>` was written for `>=`.
= a logic error, the kind that only testing finds
:::

## Where this stands in CBSE

Python is not part of the Class IX paper in Computer Applications. It is the main part of Computer Science in Class XI, where `if`, `if-else` and `if-elif-else` are examined together with flowcharts. If you try it now, you will read that chapter as an old friend.

## Your own decision machine

Write a program that asks for the hour (0 to 23) and answers with the right greeting: Good morning, Good afternoon, Good evening or Good night. Before typing, write the edges on paper: does the afternoon begin at 12 or at 13? Ask two people at home. You will notice that the programming was the easy part.

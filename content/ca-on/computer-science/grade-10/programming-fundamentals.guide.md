## Two divisions, one hockey tournament

Forty-seven players sign up for a three-on-three tournament. How many teams of three can you make, and who is left over? Python has an operator for each half of the question.

```py
players = 47
print(players // 3, "teams")
print(players % 3, "players left over")
print(players / 3)
---
15 teams
2 players left over
15.666666666666666
```

| Operator | Name | 47 and 3 | You use it for |
| / | division | 15.666… | an average, a price each |
| // | whole-number division | 15 | full teams, full boxes, full hours |
| % | remainder | 2 | what is left, odd or even, every fourth one |

A trick for remembering: the answer to % is always **smaller than the number you divide by**. If you get 47 % 3 = 15, you have done //.

## Sequence: a receipt with HST

A variable changes while the program runs. A constant shouldn’t. Python doesn’t stop you from changing it, so programmers write constants in capitals as a signal.

```py
HST = 0.13
mitts = 24.00
toque = 18.50
subtotal = mitts + toque
total = subtotal * (1 + HST)
print("Total: $" + format(total, ".2f"))
---
Total: $48.02
```

If the rate ever changes, you edit **one** line. If you had typed 0.13 in nine places, you would miss one.

## Selection: order matters

In league standings a win is worth 2 points and an overtime loss is worth 1.

```py
result = "OTL"
if result == "W":
    points = 2
elif result == "OTL":
    points = 1
else:
    points = 0
print(points)
---
1
```

Python reads from the top and takes the **first** branch that is true. After that it skips the rest. So put the strictest test first:

```py
mark = 86
if mark >= 50:
    print("Level 1 or higher")
elif mark >= 80:
    print("Level 4")
---
Level 1 or higher
```

An 86 deserves Level 4, but the program never gets that far. Swap the two tests to repair it. <!--wrong-->

## Iteration: count or wait?

!chart Start ; ?Count_known? => Use_for => Use_while ; End | Ask one question: do I know how many times before the loop starts?

```py
for shot in range(1, 4):
    print("Shootout, round", shot)

snow = 3
hours = 0
while snow < 15:
    snow = snow + 5
    hours = hours + 1
print(hours, "hours until the plough comes")
---
Shootout, round 1
Shootout, round 2
Shootout, round 3
3 hours until the plough comes
```

Check the edges. range(1, 4) stops **before** 4. The while loop runs with snow at 3, 8 and 13; at 18 it stops.

::: How often does it run?
? for i in range(5, 20, 5)
i = 5, 10, 15
20 is the stop value, so it isn’t used
= 3 times
:::

## A bug hunt

| What you typed | What happens | Repair |
| if goals = 3: | SyntaxError | == compares, = stores |
| while n > 0: with nothing that changes n | it never ends | change n inside the loop |
| total + 5 on its own line | nothing changes | total = total + 5 |
| print inside the loop by accident | ten lines, not one | move it back to the left edge |

If a program never stops, press Ctrl + C. You haven’t broken anything.

## For your ICD2O portfolio

Write a program that turns minutes into hours and minutes. Try it with **59, 60 and 61**. Those three tell you more than ten random numbers. Then explain in two sentences which lines are sequence, selection and iteration. Being able to *say* it is part of the course, too.

## The avalanche gate

On the road to a ski field stands a barrier. It should close when there is a lot of new snow **and** a strong wind, **or** when the patrol presses the red button. A single wrong word in this rule, and cars drive under a slope that is about to come down.

Write it so that nobody can misread it: Q = (S AND W) OR R.

!flow S and W ; AND ; OR with R ; Q closes the road | S: new snow, W: wind, R: red button

## The whole table, without forgetting a row

Three inputs have 2 × 2 × 2 = 8 combinations. Count in binary from 000 to 111.

| S | W | R | S AND W | Q |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

The column in the middle is not extra work. It is where you catch your own mistakes.

::: Read the table backwards
? In how many rows does the road close although nobody has pressed the button?
= Look for R = 0 and Q = 1: only one, 1 1 0
:::

## NOT over a bracket

!gate AND OR NOT | The three you need

::: Are they the same?
? P = NOT (A AND B) and Q = NOT A AND NOT B. Test A = 1, B = 0.
= P is NOT 0, which gives 1. Q is 0 AND 1, which gives 0. Not the same!
? What is the right way to open the bracket?
= NOT (A AND B) = NOT A **OR** NOT B. When NOT goes in, AND and OR change places
:::

These two rules are called after **De Morgan**. In words: "I have not done both" means "at least one is missing".

## Simplify

::: Less is better
? A AND A. A OR NOT A. A AND NOT A. A OR (A AND B).
= A. Always 1. Always 0. A, because if A is 1, it is 1 anyway, and if A is 0, the bracket is 0 as well
:::

Fewer gates mean less power, less heat and less that can break.

## In a program

```py
snow = 35
wind = 70
button = False
close = (snow >= 30 and wind > 60) or button
print(close)
print(not (snow >= 30 and wind > 60))
print(snow < 30 or wind <= 60)
---
True
False
False
```

Lines 6 and 7 say the same. Look at how the comparisons turn round: the opposite of **>=** is **<**, and that of **>** is **<=**.

::: The limit counts
? The opposite of *speed > 100*?
= *speed <= 100*. Whoever writes *speed < 100* has forgotten exactly 100
:::

## Python looks no further than it has to

In *a and b*, Python does not look at *b* if *a* is already False. You can use this:

```py
rides = 0
total = 45
if rides > 0 and total / rides > 10:
    print("busy")
else:
    print("quiet")
---
quiet
```

Without the first half it would divide by zero. With the halves swapped it would crash as well.

## From a sentence to a rule

::: Say it in logic
? *You may dive if you have a buddy and a certificate, but not if you have a cold.*
= Buddy AND Certificate AND NOT Cold
? *Unless it is a holiday, the shop is open from Monday to Friday.*
= Weekday AND NOT Holiday. "Unless" is a NOT in disguise
:::

## At home

Take a rule that you argue about at your place: when can the car be borrowed, when is screen time over. Write it with AND, OR and NOT, make the table, and look for the row that nobody had thought of. There is always one.

## Try it yourself

A quad bike will start only if the rider wears a helmet and is over 16, or is at least 12 and somebody is watching. (a) Write the expression. (b) Which inputs do you need? (c) Build the table. (d) Which row would you ask a safety inspector about?

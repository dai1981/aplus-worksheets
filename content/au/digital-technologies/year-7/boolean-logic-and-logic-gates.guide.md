## A gate for the chooks

The electric door of the chook house is to close when it's **dark** and all the chooks are **in**. Or when a **fox** is seen, no matter what. In words that's a sentence. In logic: **close = (dark AND in) OR fox**.

Every part is only ever **1** (true) or **0** (false).

!gate AND OR NOT | AND: both. OR: at least one. NOT: the other way round.

::: What does the door do?
? a) dark 1, in 1, fox 0 b) dark 1, in 0, fox 0 c) dark 0, in 0, fox 1
= a) closes b) stays open: somebody's still outside c) closes at once
:::

## All cases

A **truth table** forgets nothing. For 3 inputs that's 2 × 2 × 2 = 8 lines. Count in binary from 000 to 111, and you won't miss any:

| dark | in | fox | dark AND in | close |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

::: Which line should worry the farmer?
= For example 1 0 1: a fox is there, it's dark, and one chook is still outside. The door closes in front of its beak. The logic does what it's been told. Whether that's **right** is for you to decide
:::

## OR isn't "either ... or"

*Would you like tea or coffee?* In everyday life: one of them. In logic **OR** is also true if **both** are.

::: 1 OR 1?
= 1. (The other kind has its own name: **XOR**, true only if they're different.)
:::

## NOT turns round exactly what it's in front of

::: A = 1, B = 0
? a) *NOT A AND B* b) *NOT (A AND B)*
a) NOT A = 0, 0 AND 0 b) 1 AND 0 = 0, turned round
= a) 0 b) 1. The bracket makes all the difference
:::

**Order:** brackets, then NOT, then AND, then OR.

::: 1 OR 0 AND 0
= First the AND: that's 0. Then 1 OR 0 gives 1. (From left to right it would've been 0!)
:::

## From sentences to gates

| Sentence | Logic |
| only if both keys are turned | A AND B |
| if there's a window or a door open | W OR D |
| when it's not raining and it's warm | NOT R AND W |
| neither hungry nor tired | NOT (H OR T) |

::: Write it
? *The fan runs if it's hot and someone's in the room, but never when the window's open.*
= hot AND someone AND NOT window
:::

## In Python the same words

```py
dark = True
all_in = False
fox = False
print((dark and all_in) or fox)
print(not dark or not all_in)
---
False
True
```

## What it's all for

Billions of such gates sit on a chip. With two of them you can already add two bits: the **carry** is A AND B, the **sum** is A XOR B. Try it with 1 + 1.

## Build your own guard

Think up a machine with three sensors: an aquarium, a greenhouse, a front door. Write the rule as a sentence, then as logic, and then fill in all 8 lines. Give **only the table** to somebody else. Can they find the sentence that belongs to it? And is there a line in which your machine does something stupid?

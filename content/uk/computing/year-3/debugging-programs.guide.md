## Three kinds of trouble

When something doesn’t work in Scratch, it is nearly always one of these:

| Kind | Example | You notice |
| **It does not start** | no hat block (*when flag clicked*) on top | nothing happens at all |
| **It does the wrong thing** | *turn 9* instead of *turn 90* | it runs, but looks odd |
| **It does it in the wrong order** | *say Hello* comes after *hide* | parts are missing |

::: Which kind?
? a) The cat should jump and then meow. It meows first. b) You click the flag, and nothing moves. c) The cat walks out of the picture.
= a) wrong order b) does not start c) wrong thing: too many steps
:::

## Trace it with a table

Do not stare at the program. Put your finger on the first block, and write down what has changed.

```blocks
when flag clicked
go to x 0
move 10 steps
move 10 steps
move -10 steps
```

| Block | The cat is at |
| go to x 0 | 0 |
| move 10 | 10 |
| move 10 | 20 |
| move −10 | 10 |

::: Where is the bug?
? The cat should end at 30.
= In the last line. The minus sends it back. It should be *move 10*.
:::

This is called **dry running**: you run the program in your head, and the computer stays switched off.

## Halve the haystack

Your program has 20 blocks. Something is wrong. Must you check all 20?

Put a *say "I am here"* after the 10th block. Is everything all right up to there? Then the bug is in the second half. Now check in the middle of that.

::: How far have you got after two looks?
20 → 10 → 5
= Only 5 blocks are left
:::

## The square that isn’t one

```blocks
when flag clicked
pen down
repeat 4
  move 50 steps
  turn 60 degrees
```

::: Predict, then mend
? What should it draw? What does it draw?
= It should draw a square, but the turn is too small, so the lines do not meet. The corners of a square need a turn of **90** degrees.
:::

::: One number, another shape
? You leave the 60. What must *repeat* be, so that a closed shape appears?
360 ÷ 60 = 6
= 6: then you get a hexagon. A bug has given you an idea!
:::

## A good report

*"It doesn’t work"* does not help anybody. Say three things:

> **I did** … clicked the flag. /
> **I expected** … that the cat stops at the wall. /
> **What happened** … it ran through it.

::: Write one
? You wanted to hear a drum, and it was silent.
= I clicked the drum. I expected a sound. Nothing was to be heard, though the drum moved. (Perhaps the *sound* block is missing, or the speakers are off!)
:::

## Pair up

Programmers often work in twos. One is the **driver**, with the mouse. The other is the **navigator**, who looks ahead and asks: "Are you sure about that 60?" Swap every five minutes. Two people see more bugs than one.

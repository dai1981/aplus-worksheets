## Where is it, and which way does it look?

A robot that turns has to remember **two** things. Many mistakes happen because we only watch the first.

!robot 5 4 1,4,U F2 TR F3 TL F1 goal=4,1 | Start: bottom left, looking up.

::: Keep a log
? Go through *forward 2, turn right, forward 3, turn left, forward 1*
forward 2: two up, looks up
turn right: same square, looks right
forward 3: three to the right, looks right
turn left: same square, looks up
forward 1: one up, looks up
= It ends 3 to the right and 3 up from the start, and is looking up again
:::

## Turn like a clock

!draw 440 160 ; o 110 80 56 W+K ; > 110,80 110,34 R ; > 110,80 156,80 B ; t 110 18 "up" 14 ; t 184 85 "right" 14 ; t 110 152 "down" 14 ; t 34 85 "left" 14 ; t 322 50 "turn right = clockwise" 14 ; t 322 80 "up → right → down → left" 14 ; t 322 110 "4 quarter turns: all the way round" 12 | Turning right always goes the way that the hands of a clock go.

::: Which way does it look?
? a) It looks *down* and turns right. b) It looks *left* and turns right, twice. c) It looks *right* and turns left, three times.
= a) left b) right c) down
:::

::: The same with fewer
? *turn right, turn right, turn right*
= turn left. One is enough!
:::

## The order counts

::: Swap two steps
? The robot looks up. A: *forward 2, turn right, forward 1.* B: *turn right, forward 2, forward 1.* Where do they end?
= A: 2 up, 1 right. B: 3 right. Same words, other order, other place
:::

## Write instructions for a stranger

A visitor stands at the school gate and wants to go to the office.

> **Bad:** Go in and it’s sort of round the corner. /
> **Good:** Go through the blue gate. Walk straight on until you come to a tree. Turn left. The office is the second door on your right.

::: What makes it good?
= Order; things you can see (*blue gate, tree*); numbers (*second*); a clear end
:::

## From words to arrows to blocks

One algorithm can be written down in many ways:

| Words | Arrows | Blocks |
| Go two squares up. | ↑ ↑ | move 2 |
| Turn to the right. | ↱ | turn right |

The **algorithm** is the idea. How you write it down is only the clothing.

## Break it into chunks

A knight must *(1) fetch the key, (2) open the gate, (3) free the horse*. Don’t plan 25 steps in one go. Plan to the key. Test it. Then the next.

::: Break it up
? *Make a birthday card on the computer.*
= For example: find a picture; write the greeting; choose colours; print; fold
:::

## Predict, run, compare

!flow say_what_will_happen ; run_it ; was_I_right? ; if_not:_why? | You learn most in the last box.

::: Predict
? A robot looks right. *forward 1, turn left, forward 1, turn right, forward 1.* What shape is its path?
= A step of a staircase: right, up, right
:::

::: Design one
? The robot looks up. It should walk once round a square of 2 by 2 steps, and stand at the start again, looking up.
= Four times: forward 2, turn right
:::

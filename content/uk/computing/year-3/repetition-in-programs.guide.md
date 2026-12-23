## Lazy is clever

Your teacher says: write "I must not run in the corridor" 100 times. A programmer writes:

```blocks
repeat 100
  say I must not run in the corridor
```

::: How many blocks?
? Without a loop you need 100. And with a loop?
= Two! And if it should be 1,000 times, it is still two.
:::

A loop also protects you from mistakes. If there is a spelling mistake in it, you correct it **once**.

## Find the bit that repeats

> *stamp, stamp, clap, stamp, stamp, clap, stamp, stamp, clap*

Songs, wallpaper, brick walls, your heartbeat: they are all full of loops.

::: Hunt the pattern
? *red, blue, blue, red, blue, blue, red, blue, blue*
The part that comes back: red, blue, blue. It comes 3 times.
= repeat 3: red, blue, blue
:::

::: Careful, a trap
? *stamp, clap, clap, clap, bow*
= stamp; repeat 3: clap; bow. Stamp and bow are **outside** the loop
:::

## Inside or outside?

```blocks
repeat 3
  hop
clap
```

```blocks
repeat 3
  hop
  clap
```

::: Do it!
? What is different?
= The first: hop, hop, hop, clap (one clap). The second: hop, clap, hop, clap, hop, clap (three claps)
:::

It is just one step to the right on the screen, but it makes a big difference. Look at what the **mouth** of the block holds.

## A square with one idea

What do you do when you walk in a square? *Side, corner, side, corner, side, corner, side, corner.*

```blocks
pen down
repeat 4
  move 100 steps
  turn 90 degrees
```

::: Change it
? A triangle with three equal sides needs three corners. The turn at each is 120 degrees. Write it.
= repeat 3: move 100 steps, turn 120 degrees
:::

::: How far?
? How many steps does the cat walk in the square?
4 × 100 = 400
= 400
:::

## Three kinds of loop

| Loop | When does it stop? | Good for |
| **repeat 10** | after 10 times | squares, dances |
| **forever** | never | a fish that swims to and fro |
| **repeat until** touching edge | when something happens | a race |

::: Which loop?
? a) Clouds drift by as long as the game is running. b) A lift goes up until it is at the third floor. c) The clock strikes seven.
= a) forever b) repeat until c) repeat 7
:::

## Multiply

::: Count them
? *repeat 5: beep, beep, flash.* How many beeps, how many flashes?
beeps: 5 × 2 = 10
flashes: 5 × 1 = 5
= 10 beeps and 5 flashes
:::

## Dance it

> **Intro** clap 4 times /
> **Main part** repeat 3: step left, step right, spin /
> **End** freeze!

::: How many moves?
4 + 3 × 3 + 1 = 14
= 14 moves, written in three lines
:::

Invent your own with at least one loop. Give the *program* to another group, not the dance. Do they dance what you had in mind?

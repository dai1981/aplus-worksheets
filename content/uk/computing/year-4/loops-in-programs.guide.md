## Church bells and clock hands

The minute hand of a clock goes all the way round. Then the hour hand moves by *one*. Round again. *One* more. A small wheel spins inside a slow, big one.

That is a **nested loop**. The inside one always has to finish before the outside one may take its next turn.

## Act it out

```blocks
repeat 3
  jump
  repeat 2
    clap
```

::: Write out everything
? Which moves do you make, in order?
turn 1: jump, clap, clap
turn 2: jump, clap, clap
turn 3: jump, clap, clap
= 3 jumps and 6 claps: 9 moves
:::

## A table shows it

Each **row** is one turn of the outside loop. Each square in the row is one turn of the inside loop.

!array 4 5 | repeat 4 (rows), and in each of them repeat 5 (dots)

::: How many dots?
4 × 5 = 20
= 20. Rows times columns, just like in maths
:::

::: Now the other way
? A printer prints 24 stars with *repeat ?: repeat 6: star*. What is the question mark?
24 ÷ 6 = 4
= repeat 4
:::

## Draw a flower out of squares

You know how a square goes: *repeat 4: move, turn 90*. What happens if you turn a little after each square, and draw the next one?

```blocks
pen down
repeat 8
  repeat 4
    move 60 steps
    turn 90 degrees
  turn 45 degrees
```

::: Questions about the flower
? a) How many squares are there? b) How many lines does the pen draw in all? c) Why 45?
a) the outside loop: 8
b) 8 × 4 = 32
c) 360 ÷ 8 = 45
= 8 squares, 32 lines, and after 8 turns of 45 degrees it has gone all the way round
:::

::: Change it
? You want 12 squares. By how much must it turn?
360 ÷ 12 = 30
= 30 degrees
:::

## Where does the block belong?

Beginners often put a block into the wrong mouth.

```blocks
repeat 3
  repeat 2
    clap
    stamp
```

::: Count and compare
? How many stamps? And how many would there be if *stamp* were in the outside loop only?
inside: 3 × 2 = 6
outside: 3
= 6 and 3
:::

**Trick:** put your finger on the block, and go left. Through how many mouths do you come? Multiply all their numbers.

::: Three deep
? *repeat 2: repeat 3: repeat 5: beep.* How many beeps?
2 × 3 × 5 = 30
= 30
:::

## Forever is not for everything

In a game the cat should always follow the mouse pointer: *forever*. But a block *after* a forever loop will never run. Nobody gets there!

::: What is the bug?
? *forever: walk. Say "Finished!"*
= "Finished!" is never said. Take *repeat until touching the edge*
:::

## Knitting patterns are programs

An Aran jumper from a knitting shop comes with a pattern: *Row 1: knit 2, purl 2, and so on to the end. Repeat rows 1 to 4 ten times.* A loop in a loop! People have been writing such things down for longer than there have been computers.

::: How many rows does she knit?
4 × 10 = 40
= 40 rows
:::

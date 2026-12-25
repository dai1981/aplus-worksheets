## Eight paddlers, ten strokes

In a waka ama race the caller shouts and all the paddlers pull ten times. Then everyone changes sides, and it is ten again. A race is a loop with a loop inside it.

```blocks
repeat 6
  call "Hip!"
  repeat 10
    pull
```

::: Count them
? How many calls? How many pulls?
= 6 calls. 6 × 10 = 60 pulls
:::

The **inside** loop has to finish completely before the outside loop goes on to its next round.

## Why you multiply

Draw it. One row is one round of the outside loop.

!array 4 5 | repeat 4, and inside it repeat 5: four rows of five

::: Not 9!
? Zoe says: "4 and 5 is 9." What did she really count?
= She added the two numbers in the program. But every one of the 4 rows has 5 in it: 5 + 5 + 5 + 5 = 20
:::

## Who lives where?

Look at the space at the front of each line. It shows which loop a line lives in.

```blocks
repeat 3
  jump
  repeat 2
    clap
  spin
bow
```

| Action | How often |
| jump | 3 |
| clap | 3 × 2 = 6 |
| spin | 3 |
| bow | 1 |

::: Move one line
? What if *bow* moves two spaces to the right, under *spin*?
= Then it is inside the big loop, and you bow 3 times
:::

## Loops that count

A loop can change a number as it goes round.

::: Follow the number
? *set litres to 10, repeat 4: change litres by 5.* What is it at the end?
= 10 → 15 → 20 → 25 → 30. It changes **four** times, so there are four arrows
:::

Do not forget where you started. 4 × 5 is only what was **added**. If you say 20, you have lost the first 10.

## Drawing with loops

*repeat 4: move 50, turn 90 degrees* draws a square. Put this whole square into another loop, with a small turn after each one, and you get a flower of squares.

::: What if?
? You leave out the turn between the squares. What do you see after ten squares?
= One square. All ten lie on top of each other
:::

## When a loop is no help

If there is no piece that comes back, do not force it. *Forward 2, left, forward 5, right, forward 1* has no pattern. A plain list is the best program for it.

## For families

Stairs are nested loops: so many steps in each flight, so many flights. Count one flight, work out the whole, then walk it and check. Egg cartons, tiles and rows of kūmara do the same job.

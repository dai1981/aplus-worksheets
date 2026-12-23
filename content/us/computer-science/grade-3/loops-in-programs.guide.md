## A loop inside a loop

You already know that a loop repeats. Now put a second loop *into* the first one. This is called a **nested loop**. Think of brushing your teeth: *every day* (outside) you move the brush *many times* (inside).

```blocks
repeat 3
  jump
  repeat 2
    clap
```

**What happens, written out:**

| Outside round | jump | clap | clap |
| 1 | jump | clap | clap |
| 2 | jump | clap | clap |
| 3 | jump | clap | clap |

Count the columns: 3 jumps and 6 claps.

::: Count without writing it all out
? How many claps are there in the program above?
One outside round gives 2 claps. There are 3 outside rounds.
3 × 2 = 6
= 6 claps
:::

## The clock is a nested loop

The minute hand goes all the way around, and only then the hour hand moves on by one. *The inside loop finishes completely before the outside loop goes on.* In one day: 24 hours × 60 minutes = 1,440 minutes.

!cycle Outside:_hour_1 ; Inside:_60_minutes ; Outside:_hour_2 ; Inside:_60_minutes_again | The inside loop starts fresh each time.

## Careful: where does the block stand?

These two programs look almost the same.

```blocks
repeat 2
  repeat 4
    hop
  spin
```

```blocks
repeat 2
  repeat 4
    hop
    spin
```

::: Hops and spins
? How many spins do you get in the first program and in the second one?
First: *spin* is in the outside loop only: 2. Second: it is in both loops: 2 × 4 = 8.
= 2 spins and 8 spins. The hops are 8 in both.
:::

To find the right number, ask for each action: **In how many mouths does it sit?** Multiply all those numbers.

## Loops beside each other are different

```blocks
repeat 2
  wave
repeat 5
  wave
```

One after the other, not inside. Here you **add**: 2 + 5 = 7 waves.

| Loops are … | You … |
| one inside the other | multiply |
| one after the other | add |

## Draw with loops

A sprite has a pen. A square is four times "line, turn."

```blocks
repeat 4
  move 50 steps
  turn right 90 degrees
```

::: From a square to a triangle
? You want a triangle with three equal sides. The turn is 120 degrees. Which numbers do you change?
All the turns together make one full turn: 360 degrees. 360 ÷ 3 = 120.
= repeat 3, and turn 120 degrees
:::

And what does this one draw? It repeats the *whole square* and turns a little each time.

```blocks
repeat 6
  repeat 4
    move 50 steps
    turn right 90 degrees
  turn right 60 degrees
```

A flower made of six squares! 6 × 4 = 24 lines, written in only five blocks.

## A counter in a loop

::: What does it say?
? set score to 3, repeat 5: change score by 4, say score. What does the sprite say at the end?
It starts at 3. Then 7, 11, 15, 19, 23.
3 + 5 × 4 = 23
= 23
:::

Many forget the 3 at the start. Others forget that *change by* happens **each** time.

## When should you use a loop?

- You have copied the same blocks two or more times. That is a sign!
- You might change the number later. With a loop you change *one* number and not twenty blocks.
- Fewer blocks means fewer places where a bug can hide.

::: Shorten it
? clap, clap, stamp, clap, clap, stamp, clap, clap, stamp. Use nested loops.
Big pattern: "clap, clap, stamp," 3 times. In it: clap 2 times.
= repeat 3: (repeat 2: clap), stamp
:::

## Try it yourself

1. How many stars does *repeat 4: repeat 5: draw a star* make? Can you draw them as rows and columns? It looks like a multiplication table!
2. Write a program for a wall of 3 rows with 6 bricks each.
3. What happens with *repeat 0*?

*(1: 20. 2: repeat 3: repeat 6: lay a brick, then go to the next row. 3: nothing at all.)*

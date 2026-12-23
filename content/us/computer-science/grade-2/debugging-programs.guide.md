## Be a detective

A program does something strange. A good detective does not shout, "It was the cat!" She looks for **clues**, one after the other. So do programmers.

The detective's three questions:

1. What *should* happen?
2. What *does* happen?
3. Where do the two begin to be different?

## A case with a robot

The robot looks up. It should stop on the star.

!robot 5 4 1,4,U F2 TL goal=4,2 | Here it has gone forward 2. Next comes "turn left," then "forward 3."

::: Solve the case
? Follow the program: forward 2, turn left, forward 3. What goes wrong?
forward 2: up two squares. Good, the star is in this row.
turn left: now it looks *away* from the star. Here it is!
forward 3: it bumps into the edge.
= The bug is in step 2. "Turn left" must be "turn right."
:::

You see the bump in step 3. But the mistake was in step **2**. The place where you *see* the trouble is often not the place where it *began*.

## A case with a loop

The sprite should clap 6 times. It claps only 3 times.

```blocks
repeat 3
  clap
```

::: Two ways to fix it
? How can you get 6 claps?
Change the number, or change what is inside.
= "repeat 6: clap," or "repeat 3: clap, clap." Both work!
:::

Here is another one. Sam wants three times "jump" and then *one* "bow." He gets three bows.

```blocks
repeat 3
  jump
  bow
```

The bow is inside the mouth. Pull it **out**. Nothing in the words was wrong. It only stood in the wrong place.

## Predict before you press

Always say aloud what will happen *before* you start the program. If you only press and look, you see that something is wrong, but not where.

| Step | I think | I see | Same? |
| forward 1 | one up | one up | yes |
| turn right | looks right | looks right | yes |
| forward 2 | two to the right | one to the right | **no!** |

The first "no" is your clue.

## Change one thing at a time

Lena changes three steps at once. Now it works. Which change helped? She does not know. Maybe she even broke something else.

Omar changes *one* step, tests, and changes it back if it did not help. It looks slower. In the end he is faster.

::: What is wrong with this recipe?
? 1. Pour the batter into the pan. 2. Mix flour, eggs, and milk. 3. Flip the pancake. 4. Eat.
Step 1 needs batter. Is there any?
= Steps 1 and 2 are swapped. (Maybe a step "wait until it is brown" is missing, too!)
:::

## Kinds of bugs: a wanted poster

- **The wrong way:** left where right should be
- **The wrong number:** 3 instead of 4
- **The wrong place:** inside the loop instead of outside
- **The missing one:** nobody told the robot to turn
- **The extra one:** one step too many

When you are stuck, go through the poster from top to bottom.

## A hard one for you

The robot looks right and should walk in a square with sides of 1 and come back. The program is: *repeat 4: forward 1, turn right, forward 1.* What happens? Draw it on squared paper.

*(There is one "forward 1" too many in the loop. The sides become 2 long. It is still a square, but twice as big!)*

## What good testers say

"It works" is not enough. Ask: Does it work **always**? Try the program from another square. Try a small number and a big number. A bug likes to hide in the case that nobody has tried.

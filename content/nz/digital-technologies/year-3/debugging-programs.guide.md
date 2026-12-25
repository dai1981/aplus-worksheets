## Kapa haka goes wrong

Room 9 wrote its new action song as a program:

> step right, step right, clap, slap knees, clap

On the video, half the class stepped **left**. Then somebody saw it: the poster on the wall showed the steps as the *audience* sees them. The dancers did it right. The program had a bug.

Debugging is finding out **why**, not who.

## Say it before you see it

Before you run a program, write down what you think will happen. That is a **prediction**. Without one you only see that something is odd. With one you see **where**.

| Step | I think | It was |
| → | square 2 | square 2 |
| ↑ | square 2, one up | square 2, one up |
| ← | square 3 | square 1 |

::: Where is the bug?
? Look for the first line that does not match.
= Line 3. It should be →. The two lines above are fine, so leave them alone
:::

## Swapped steps

::: Put it right
? *Fill the hot-water bottle. Boil the jug. Screw on the top.* What is wrong?
= The first two are swapped. Nothing is hot yet
? How could you prove that they are swapped and not that one is missing?
= Count them. All three steps are there. They only stand in the wrong order
:::

## Look inside the loop

Loops hide their bugs well, because the same mistake is made again and again.

**repeat 3: ↑** then **repeat 2: →** should be the same as ↑ ↑ ↑ → →.

::: Count the arrows
? Ruby wrote: repeat 2: ↑, then repeat 3: →. She has five arrows, just like the others. Is it right?
= No. The total is five, but it is two up and three across. Check each part, not only the total
:::

## Three ways to look closer

- **Walk it.** Be the robot on the tiles.
- **One at a time.** Run one step, stop, look.
- **Tell a toy.** Explain each line to a teddy. You often hear the mistake as you say it. Grown-up programmers do it as well, and many keep a rubber duck by the screen.

::: Which one now?
? Your sprite moves so fast that you cannot see what happens. What helps?
= One step at a time, or a little wait after every step
:::

## The bug that is not in the arrows

Sometimes each step does what you wanted and the result is still wrong. Then the **plan** is wrong: you wanted to go to the wharf, but you drew the way to the shop. That is a logical error. No computer can tell you about it, because it does not know what you wanted.

## For families

Recipes are good places to hunt for bugs. Copy out four steps for making pikelets, swap two or leave one out, and see how fast your child finds it. Ask "How do you know?" more often than "What is wrong?".

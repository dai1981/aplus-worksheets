## Five letters

| | | |
| s | displacement | m |
| u | velocity at the start | m/s |
| v | velocity at the end | m/s |
| a | acceleration | m/s² |
| t | time | s |

You know three, you want the fourth, and nobody’s asking about the fifth. So choose the formula in which that fifth one is **missing**.

| Missing | Formula |
| s | v = u + at |
| a | s = {1/2}(u + v)t |
| v | s = ut + {1/2}at² |
| t | v² = u² + 2as |
| u | s = vt − {1/2}at² |

**Only if a is constant!** Otherwise you need calculus (see below).

## Where they come from

You have to be able to derive them. It’s all in one velocity–time graph: a trapezium.

::: The derivation
? Start with the graph, a line from u to v in the time t.
The gradient is a: a = {v − u//t}, so **v = u + at**.
The area is s: **s = {1/2}(u + v)t**.
Put the first into the second: s = {1/2}(u + u + at)t = **ut + {1/2}at²**
From the first t = {v − u//a}. Into the second: s = {(v + u)(v − u)//2a}
= v² = u² + 2as ∎
:::

Two facts about a line, and a little algebra. If you ever forget one in the exam, you can build it again in a minute.

## Choose a direction, and write it down

::: A ball straight up
? A ball is thrown up at 14.7 m/s from a balcony, 19.6 m above the ground. When does it land, and how fast is it?
Up is positive: u = 14.7, a = −9.8, s = −19.6
−19.6 = 14.7t − 4.9t²
t² − 3t − 4 = 0, so t = 4 (or −1)
v = 14.7 − 9.8 × 4 = −24.5
= After 4 s, at 24.5 m/s
:::

You don’t need to split it into "up" and "down". The signs do it for you. s is **−19.6**, because the ground lies *below* the start.

The highest point: v = 0. That’s the hidden information in nearly every "thrown upwards" question.

::: How high?
? 0 = 14.7² − 19.6s
s = 216.09 ÷ 19.6 = 11.025
= About 11 m above the balcony
:::

## Two at the same time

::: The chase
? A car passes a police motorbike at a steady 25 m/s. 2 seconds later the motorbike sets off with 4 m/s². When does it catch up?
Let t be the time since the *motorbike* started.
Car: 25(t + 2). Motorbike: 2t².
2t² − 25t − 50 = 0
t = {25 + √(625 + 400)//4} = 14.25
= About 14.3 s after it started
:::

At the moment when it catches up, the **distances** are equal, and not the speeds. That’s where most people go wrong.

## When a isn’t constant

Then the formulas are forbidden. Instead:

!flow s ; v ; a | To the right you differentiate. To the left you integrate, and each time a + c appears.

::: With calculus
? s = t³ − 6t² + 9t. When is the particle at rest, and how far does it travel in the first 4 seconds?
v = 3t² − 12t + 9 = 3(t − 1)(t − 3). At rest at t = 1 and t = 3.
s(0) = 0, s(1) = 4, s(3) = 0, s(4) = 4
4 there, 4 back, 4 there
= 12 m (though its displacement is only 4 m)
:::

**Distance** isn’t **displacement**. If the particle turns round, you have to add up the pieces one by one. "At rest" always means v = 0.

::: Backwards
? a = 6t − 4, and at t = 0 the velocity is 5. Find v.
v = 3t² − 4t + c, and c = 5
= v = 3t² − 4t + 5
:::

## Is the model any good?

- "Treat the ball as a particle": no spin, no size.
- "Ignore air resistance": fine for a stone, terrible for a feather.
- g = 9.8 is itself rounded. So give your answer to 2 or 3 significant figures, not 6.

::: How deep is the well?
? You drop a stone, and hear the splash after 2.5 s. How deep is it?
4.9 × 2.5²
= About 31 m
:::

The sound needs time as well: 31 ÷ 340, about 0.1 s. So the stone really fell for only 2.4 s, and that gives about 28 m. A small thing, but more than two metres!

## On the Moon

In 1971 the astronaut David Scott stood on the Moon, a hammer in one hand and a falcon’s feather in the other. He let go of both. They landed at the same time, after a little more than a second. "How about that! Mr Galileo was correct," he said. On the Moon a = 1.6. From 1.2 m: t = √(2.4 ÷ 1.6), about 1.2 s. You can find the film online. Count along.

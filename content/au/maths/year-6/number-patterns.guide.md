## The sequence is a machine

2.5, 4, 5.5, 7 … Somewhere behind this there's a machine. It takes the last number, does something to it, and pushes out the next one. Your job is to find out what it does.

!empty 2.5 +1.5 +1.5 +1.5 | Add 1.5. The jumps are all equally long.

Two pieces of information are enough to describe the whole thing: **where it starts** and **what the machine does**. "Start at 2.5, add 1.5." With "add 1.5" alone you might also get 1, 2.5, 4 or 0, 1.5, 3.

## Three questions for every pattern

1. Does it go up or down?
2. Are the jumps always the same? Then something is *added* or *subtracted*.
3. Do the jumps keep getting bigger or smaller? Then try *multiplying* or *dividing*.

::: Same jumps
? 6, 5.4, 4.8, 4.2, …
Down. 6 − 5.4 = 0.6 and 5.4 − 4.8 = 0.6
= Subtract 0.6. Next comes 3.6.
:::

::: Growing jumps
? 0.3, 0.6, 1.2, 2.4, …
The jumps are 0.3, 0.6, 1.2. Not equal.
0.6 ÷ 0.3 = 2 and 1.2 ÷ 0.6 = 2
= Multiply by 2. Next comes 4.8.
:::

Always test at least **two** jumps. After 0.3, 0.6 you can't know whether it's "add 0.3" or "times 2". Both fit!

## Decimals and fractions: mind the step

After 0.8, 0.9 doesn't come 0.10. Ten tenths are a whole, so it's 1.0. If you count in tenths on your fingers, this is where you have to be awake.

With fractions, write everything with the same denominator, and the pattern jumps out at you.

::: In disguise
? {1/4}, {1/2}, {3/4}, 1, …
In quarters: {1/4}, {2/4}, {3/4}, {4/4}
= Add {1/4}. Next comes 1{1/4}.
:::

::: A gap in the middle
? 1{1/6}, ?, 1{5/6}, 2{1/6}
From 1{5/6} to 2{1/6} is {2/6}.
1{1/6} + {2/6} = 1{3/6}. Check: 1{3/6} + {2/6} = 1{5/6}
= 1{1/2}
:::

## Patterns you can build

Lay hexagons out of matchsticks, one next to the other. Each one shares a side with its neighbour.

| Hexagons | 1 | 2 | 3 | 4 |
| Matchsticks | 6 | 11 | 16 | 21 |

Every new hexagon needs only 5, because one side is already there. So how many do you need for 30 hexagons? You don't want to draw that.

Look at how it's *built*: one match at the very beginning, and then 5 for each hexagon.

- 1 hexagon: 1 + 5
- 2 hexagons: 1 + 2 × 5
- 30 hexagons: 1 + 30 × 5 = 151

That's the second kind of rule. The first kind tells you how to get from one figure to the *next*: add 5. This one takes you **directly** there: 5 × number of the figure + 1.

And back again? "Which figure needs 96 matches?" Take away the 1: 95. Divide by 5: 19. It's figure 19.

## The 20th term without writing down 20 numbers

::: Count the jumps
? Start at 1.2. Add 0.4. What's the 20th term?
From the 1st to the 20th term there are 19 jumps, not 20.
19 × 0.4 = 7.6
1.2 + 7.6 = 8.8
= 8.8
:::

Why 19? Think of fence posts. With 20 posts there are only 19 gaps between them. If you take 20 jumps, you're standing at the 21st post.

Doubling patterns are different. There you really do have to double each time, but it goes amazingly fast.

::: Rumours
? One person tells a secret to 2 people. The next day, each of those tells 2 new people, and so on. How many hear it for the first time on the 8th day?
2, 4, 8, 16, 32, 64, 128, 256
= 256 people
:::

## Patterns that come to an end

A phone battery is at 100%. It loses 12.5% every hour. After how many hours is it empty?

100, 87.5, 75, 62.5, 50, … After 4 hours it's half empty, so after 8 hours it's flat. In real life there's often a natural end: the money runs out, the candle has burnt down. If your pattern then says "−12.5%", the maths is right, but the phone doesn't care.

And halving never ends. 1, {1/2}, {1/4}, {1/8} … gets smaller and smaller and is never quite zero. Add them all up: {1/2} + {1/4} + {1/8} + … You come closer and closer to 1, without ever getting there.

## Two sequences that have a secret

- 1, 1, 2, 3, 5, 8, 13 … What does this machine do? It looks at the last *two* numbers. You'll find these numbers in pine cones and sunflowers.
- 1, 3, 6, 10, 15 … Lay them out as triangles with counters. How do the jumps grow?

## Mystery machine

Write down a rule in secret, such as "start at 4, subtract 0.25" or "start at 0.1, times 3". Tell the others only the first three terms. They may ask for one more term, but it costs a point. Who can say the rule *and* the 10th term?

## For parents and carers

Ask "How do you know?" and "What would the 100th one be?" The first makes your child put the rule into words, and the second makes them look for a shortcut. That step, from "add 5 each time" to "5 times the number, plus 1", is the beginning of algebra.

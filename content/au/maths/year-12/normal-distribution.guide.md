## From steps to a curve

Throw one die: every number's equally likely, and the graph's flat. Add two dice: a triangle with 7 on top. Add three, and corners become rounder. With ten dice you can hardly tell the graph from a smooth **bell**.

!draw 440 170 ; r 20 110 14 30 #dbeee2+G ; r 34 110 14 30 #dbeee2+G ; r 48 110 14 30 #dbeee2+G ; r 62 110 14 30 #dbeee2+G ; r 76 110 14 30 #dbeee2+G ; r 90 110 14 30 #dbeee2+G ; r 150 130 9 10 #dbeee2+G ; r 159 120 9 20 #dbeee2+G ; r 168 110 9 30 #dbeee2+G ; r 177 100 9 40 #dbeee2+G ; r 186 90 9 50 #dbeee2+G ; r 195 80 9 60 #dbeee2+G ; r 204 90 9 50 #dbeee2+G ; r 213 100 9 40 #dbeee2+G ; r 222 110 9 30 #dbeee2+G ; r 231 120 9 20 #dbeee2+G ; r 240 130 9 10 #dbeee2+G ; r 290 139 8 1 #dbeee2+G ; r 298 136 8 4 #dbeee2+G ; r 306 131 8 9 #dbeee2+G ; r 314 124 8 16 #dbeee2+G ; r 322 114 8 26 #dbeee2+G ; r 330 103 8 37 #dbeee2+G ; r 338 94 8 46 #dbeee2+G ; r 346 87 8 53 #dbeee2+G ; r 354 87 8 53 #dbeee2+G ; r 362 94 8 46 #dbeee2+G ; r 370 103 8 37 #dbeee2+G ; r 378 114 8 26 #dbeee2+G ; r 386 124 8 16 #dbeee2+G ; r 394 131 8 9 #dbeee2+G ; r 402 136 8 4 #dbeee2+G ; r 410 139 8 1 #dbeee2+G ; t 62 160 "1 die" 13 #333333 ; t 200 160 "2 dice" 13 #333333 ; t 354 160 "3 dice" 13 #333333 | The more dice you add, the closer to a bell

That's the secret of the normal distribution: it turns up wherever *many small, independent effects* add up. Your height depends on hundreds of genes, food, sleep, … A bag of flour depends on many little jerks of the machine.

## Area instead of height

How likely is it that somebody's *exactly* 178 cm tall? Exactly, with endless zeros after the point? The answer's 0. With a quantity that you **measure**, only a range has a probability, and that's the **area** under the curve. The total area's 1.

This has a nice consequence: P(X < 180) and P(X ≤ 180) are the same. With dice they aren't!

## Two numbers fix everything

X ~ N(μ, σ^2): **μ** says where the middle is, **σ** says how wide the bell is. The points where the curve changes from bending one way to bending the other are exactly at μ − σ and μ + σ. So you can *see* σ in a sketch.

Watch out: the second number in the brackets is the **variance**. In N(50, 16), σ is 4 and not 16.

| Within | Share of the values | Outside |
| 1σ | about 68% | about 1 in 3 |
| 2σ | about 95% | about 1 in 20 |
| 3σ | about 99.7% | about 3 in 1000 |

## How high should a door be?

Suppose the heights of men are N(178, 7^2), in cm.

::: Who has to duck?
? What percentage of men are taller than 190 cm?
z = {190 − 178//7} = 1.71…
P(Z > 1.71…) with the calculator: 0.043
= about 4%
:::

!bell 178 7 190:- | The shaded tail is the part that's taller than 190 cm.

**z tells you how many standard deviations something's away from the middle.** You don't always need it, since the CAS works with μ and σ directly. But you do need it to compare things, and to find an unknown μ or σ.

::: Between two values
? Avocados weigh 210 g on average, with σ = 20 g. How many out of 1000 weigh between 180 g and 240 g?
z = −1.5 and z = 1.5
P = 0.866
0.866 × 1000
= about 866
:::

Before you type, sketch the bell and shade. Is the shaded part more than half? Then 0.13 can't be the answer. This catches nearly every typing mistake.

## Backwards

Sometimes you know the percentage and need the value. Then use the **inverse normal**. Your calculator always wants the area on the **left**.

::: The smallest go into guacamole
? The lightest 10% of the avocados aren't sold singly. Below what weight?
Left area 0.1 gives z = −1.28
210 − 1.28 × 20
= about 184 g
:::

"The heaviest 5%" means that 0.95 is on the left.

::: How reliable is the bus?
? A trip takes 20 minutes on average. In 10% of cases it takes over 30. Find σ.
Left of 30 there's 0.9, so z = 1.28
{30 − 20//σ} = 1.28
σ = 10 ÷ 1.28
= about 7.8 minutes
:::

## Whose result was better?

Jack scored 85 in a test with μ = 80 and σ = 5. Noah scored 605 in another one with μ = 500 and σ = 100. Jack: z = 1. Noah: z = 1.05. So Noah's a tiny bit ahead. Marks from different tests can only be compared like this.

The most famous z-score in Australia belongs to Don Bradman. His Test batting average of 99.94 is more than 4 standard deviations above that of other top batsmen. Statisticians have looked through many sports and hardly found anyone so far ahead of the rest.

## When it doesn't fit

- **Skewed**: incomes, house prices, waiting times. A few huge values, none below 0.
- **Two groups mixed**: the heights of a school with Year 7 and Year 12 have two humps.
- **Test**: μ = 10 and σ = 8 for a length? Then more than 10% would be negative. Impossible.

And even where it fits, it's worst far out in the tails. Banks have learned that the hard way.

## Before you finish

- Did you use σ and not σ^2?
- Left or right? P(Z > a) = 1 − P(Z < a), and because of the symmetry P(Z > a) = P(Z < −a).
- Probabilities between 0 and 1, and a sentence at the end.

## For parents and carers

Buy a big bag of macadamias or potatoes and weigh 40 of them one at a time. Draw a histogram together: will it be a bell? Then work out the mean and σ, and count how many are within one σ. Is it about 27 out of 40?

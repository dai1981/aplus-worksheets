## A tank in a dry year

There are **500** litres in the tank. Every day the family uses **60**. How much is left after 5 days? You could work it out in your head. But a program should be able to do it for 5, for 50 and for 500 days.

```blocks
set tank to 500
repeat 5
  change tank by -60
say tank
| One start, one change, five rounds.
```

| Round | tank |
| start | 500 |
| 1 | 440 |
| 2 | 380 |
| 3 | 320 |
| 4 | 260 |
| 5 | 200 |

::: Without a table?
? 5 rounds of 60 litres
5 × 60 = 300, and 500 − 300
= 200. The table and the sum check each other
:::

## The one-off

The most frequent mistake in the world of programming: one round too many or too few. *repeat 5* means 5 changes, but the table has **6** lines, because the start counts as one.

::: How many rounds until the tank's below 100?
? 500, 440, 380, 320, 260, 200, 140, 80
= 7 rounds. (Count the arrows, not the numbers!)
:::

## When you don't know how many rounds

*repeat until tank < 100*: the loop stops by itself. Handy, but there's a trap:

::: What happens here?
```blocks
set tank to 500
repeat until tank = 100
  change tank by -60
```
... 140, 80, 20, −40, ...
= It jumps over 100 and goes on for ever! Better: *until tank < 100*
:::

## It rains

Two variables, one loop. Every day 60 litres go out, and *rain* comes in. On the first day 10 litres of rain, and each day 10 more:

| Round | rain | tank |
| start | 0 | 200 |
| 1 | 10 | 150 |
| 2 | 20 | 110 |
| 3 | 30 | 80 |

::: Order!
? In each round: *change rain by 10*, then *change tank by rain − 60*. What's in the tank after round 4?
rain = 40. 80 + 40 − 60
= 60
:::

::: What if the two lines were swapped?
? Round 1 would then use the old rain (0).
= 200 + 0 − 60 = 140 instead of 150. The same blocks, a different answer
:::

## What's a good loop made of?

1. **Before:** set the start. 2. **Inside:** change something. 3. **Afterwards:** use the result. If the *set* slips inside, you start again from the beginning in every round.

## Your own tank

Find out how much water a shower uses in a minute at your place (a bucket and a watch are enough). Then write a program: a full tank, so many people, so many minutes. After how many days would you be sitting on dry land? Then change **one** number: showers a minute shorter. How many more days does that give?

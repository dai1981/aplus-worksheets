## The drinks machine

You put in 80p. A juice costs 65p. In the machine there runs something like this:

```blocks
set money to 80
if money > 64
  change money by -65
  say Here is your juice!
else
  say Not enough money
say Change: money
```

::: Play the machine
? What does it say, and how much money is left?
80 > 64 is true
80 − 65 = 15
= *Here is your juice!* and *Change: 15*
:::

::: Now with 50p
50 > 64 is false: nothing is taken away <!--wrong-->
= *Not enough money*, *Change: 50*. The last line runs **always**: it is outside the if
:::

::: Why 64 and not 65?
? What would happen with *money > 65*, if somebody has exactly 65p?
65 > 65 is false <!--wrong-->
= He would get nothing, although he has enough! In Scratch there is no ≥. So either *> 64*, or *money > 65 or money = 65*
:::

## A table for tracing

```blocks
set energy to 5
change energy by 4
if energy > 8
  change energy by -3
if energy > 5
  say Run
else
  say Rest
```

| Line | energy | Condition | |
| set to 5 | 5 | | |
| change by 4 | 9 | | |
| energy > 8? | 9 | true | go in |
| change by −3 | 6 | | |
| energy > 5? | 6 | true | say Run |

::: Pitfall
? Somebody says: "It was 9, so I test the second *if* with 9." Is that right?
= No. By then it is 6. Always take the **newest** value
:::

::: And with a start of 2?
2 + 4 = 6; 6 > 8 false; 6 > 5 true <!--wrong-->
= Run, too
:::

## Two ifs, or if–else?

::: Same or different? (t is 12)
A: *if t > 10: change t by −5. if t < 10: say Cold.*
B: *if t > 10: change t by −5, else say Cold.*
A: 12 → 7, and 7 < 10: says Cold. B: 12 → 7, else is skipped: says nothing
= Different! With two separate ifs the second one looks at the **changed** value
:::

## Break the problem up: a pet

You want to program a virtual pet. Don’t begin with the blocks. Begin with questions.

1. **What can change?** hunger, happiness → two variables
2. **What happens by itself?** Every 5 seconds hunger goes up by 1.
3. **What can the player do?** feed (hunger −3), stroke (happiness +1)
4. **Which decisions are there?** hunger > 10: the pet looks sad.

::: Follow it
? Hunger starts at 6. 25 seconds pass, and nobody feeds it. Then you feed it once. Does it look sad?
25 ÷ 5 = 5; 6 + 5 = 11: sad. After feeding: 11 − 3 = 8
= It was sad at 11, and after feeding, at 8, it no longer is
:::

::: A gap
? Hunger is 2, and you feed it. What is hunger now? Does that make sense?
2 − 3 = −1
= Hunger −1 is nonsense. Add: *if hunger < 0, set hunger to 0*
:::

## Test plan

Real testers write down *beforehand* what should come out.

| Test | Input | Should be |
| ordinary | money 100 | juice, change 35 |
| on the edge | money 65 | juice, change 0 |
| just under | money 64 | not enough |
| silly | money 0 | not enough |

::: Which test finds the most bugs?
= The one on the edge. By far
:::

## Physical computing

With a micro:bit your program can touch the real world. *If the light level < 50, show a lamp.* Put it on your bike or your school bag. In December in Inverness it is dark by four o’clock!

::: Think as an engineer
? The lamp flickers at dusk: on, off, on, off. Why? What could you do?
= The light keeps jumping about around 50. Use two edges: *on* below 45, *off* above 55
:::

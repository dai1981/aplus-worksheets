## Two squirrels at the Grand Canyon

On the south rim of the Grand Canyon lives a squirrel with a white belly. On the north rim, only a few kilometers away, lives one with a black belly and a white tail. Squirrels do not cross the canyon. Long ago they were one population. Since then each side has gone its own way. Are they already two species? Biologists still discuss it. You are looking at a process that is under way.

## What is a species?

The most common definition: a group whose members can **mate and have fertile offspring** in nature.

::: Horse and donkey
? A horse and a donkey can have a mule. Mules are almost always sterile. Same species?
= No. The offspring must be fertile as well.
:::

The definition has limits: for fossils and for bacteria it cannot be tested. There, shape and DNA are compared.

## How one becomes two

!draw 360 300 ; r 20 10 320 58 #dff0c8+G 10 ; o 60 38 9 #8fb9e0+K ; o 100 46 9 #9cc48a+K ; o 140 30 9 #8fb9e0+K ; o 180 46 9 #9cc48a+K ; o 220 32 9 #8fb9e0+K ; o 260 44 9 #9cc48a+K ; o 300 34 9 #8fb9e0+K ; r 20 82 320 58 #dff0c8+G 10 ; r 166 82 28 58 #6fb0e6- ; o 60 110 9 #8fb9e0+K ; o 100 118 9 #8fb9e0+K ; o 136 102 9 #9cc48a+K ; o 222 104 9 #9cc48a+K ; o 260 118 9 #9cc48a+K ; o 300 106 9 #8fb9e0+K ; r 20 154 320 58 #dff0c8+G 10 ; r 166 154 28 58 #6fb0e6- ; o 60 182 11 #2f6fb0+K ; o 100 190 11 #2f6fb0+K ; o 136 174 11 #2f6fb0+K ; o 222 176 8 #d9a02f+K ; o 260 190 8 #d9a02f+K ; o 300 178 8 #d9a02f+K ; r 20 226 320 58 #dff0c8+G 10 ; o 60 254 11 #2f6fb0+K ; o 96 262 8 #d9a02f+K ; o 140 246 11 #2f6fb0+K ; o 184 262 8 #d9a02f+K ; o 226 248 11 #2f6fb0+K ; o 262 260 8 #d9a02f+K ; o 304 250 8 #d9a02f+K ; t 36 28 "1" 14 ; t 36 100 "2" 14 ; t 36 172 "3" 14 ; t 36 244 "4" 14 | 1 one population, 2 a river separates it, 3 the two sides change, 4 the river is gone, but they no longer mate.

Two things are needed: **isolation** (no exchange of genes) and **time**, in which mutation, selection, and chance work differently on each side.

| Isolation | What keeps them apart | Example |
| geographic | mountain, river, sea | canyon squirrels |
| temporal | different times | frogs that mate in March or in May |
| behavioral | different songs or dances | meadowlarks in East and West |
| mechanical | body parts do not fit | flowers for different insects |

::: Which isolation?
? (a) Two kinds of fireflies flash in different rhythms. (b) A new highway cuts a forest in two. (c) One orchid blooms in the morning, the other at night.
= (a) behavioral, (b) geographic, (c) temporal
:::

Usually it takes hundreds of thousands of years. But in plants it can happen in **one** generation: if the number of chromosomes doubles, the new plant cannot be crossed with the old kind any more. Wheat arose in this way.

## A change does three things at once

This is the core of the first standard: the same change in the environment has **different** effects on different species.

| After a warmer century | Example |
| (1) numbers increase | ticks and bark beetles survive mild winters |
| (2) new species may form | populations are separated on mountain tops |
| (3) species disappear | the golden toad of Costa Rica, last seen in 1989 |

::: Predict
? A shallow sea dries up in the middle and leaves two lakes, one salty, one fresh. What may happen to a fish species that lives there?
= It may die out in one lake if it cannot stand the water, increase in the other because competitors are missing, and over a long time each lake may get its own species
:::

## When is a species in danger?

Fast change, few individuals, little genetic variation, slow reproduction, only one kind of food or one place: each of these raises the risk.

::: Compare
? Who is more at risk: a rat or a giant panda? Give two reasons.
= The panda: it eats almost only bamboo and has one cub every two years. The rat eats anything and has dozens of young.
:::

The normal ("background") rate is about 1 species in a million per year. For well-studied groups it is now estimated to be 100 times higher or more.

::: Calculate
? There are about 6,500 species of mammals. How many extinctions in 100 years would be normal, at 1 in a million per year?
6,500 × 100 ÷ 1,000,000 = 0.65
= Less than one. At least 30 mammal species have been lost in the last 100 years.
:::

## Percent of decline

| Year | Grassland butterflies counted |
| 2005 | 3,200 |
| 2015 | 2,400 |
| 2025 | 1,560 |

::: Constant or faster?
? Calculate the loss in percent for each decade.
800 ÷ 3,200 = 25%. 840 ÷ 2,400 = 35%
= 25%, then 35%: the decline is speeding up
:::

Always divide by the value at the **start** of the period.

## Simulate before you spend

The second standard asks you to **create or revise a simulation** that tests a solution. Here is a simple one for 40 wild cats in a valley.

**Rules per year:** each cat has a chance of 25% to have a kitten that survives. Each cat has a chance of 28% to die. Roads cause 8 of these 28.

| Year | Without action | With wildlife tunnels (deaths 21%) |
| 0 | 40 | 40 |
| 5 | 34 | 49 |
| 10 | 29 | 59 |
| 20 | 22 | 88 |

::: Check the model
? What is the yearly change in each case?
25 − 28 = −3%. 25 − 21 = +4%
40 × 0.97^20 ≈ 22. 40 × 1.04^20 ≈ 88
= The table fits. Seven points less mortality turn a decline into growth.
:::

::: Criticize the model
? Name two things that it leaves out.
= Chance (with 22 animals, one bad winter can end everything), a carrying capacity (the valley cannot feed any number), inbreeding, or costs
:::

**Revise it:** Replace the percentages by dice. For each cat, draw a random number between 0 and 1 (`=RAND()` in a spreadsheet). Below 0.28 it dies. Run the 20 years 50 times. Then you can say: "In 18 of 50 runs the population died out." This is much more honest than one smooth line.

Then compare solutions with the same model:

| Solution | Effect in the model | Cost |
| tunnels at 3 places | deaths 28 → 21% | $900,000 |
| speed limit at night | deaths 28 → 24% | $40,000 |
| bring in 5 cats every 5 years | no change of rates, new genes | $60,000 |

::: Decide
? Which one is enough for growth on its own? What would you combine if there is only $100,000?
Tunnels: 25 − 21 = +4%. Speed limit: 25 − 24 = +1%.
= Tunnels and, barely, the speed limit. For $100,000: speed limit plus new cats. The simulation should be run with both together.
:::

## Remember

- Isolation starts the process, but only **time and differences** finish it.
- Extinction is part of history. What is new is the speed, and the cause: us.
- New species do form today, but far too slowly to replace those that are lost.


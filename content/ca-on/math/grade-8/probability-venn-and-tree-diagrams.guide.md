## Circles that overlap

30 students. 18 play a sport, 12 play an instrument, 5 do *both*. 18 + 12 = 30, so everybody does something? No! The five were counted twice.

!draw 480 230 ; r 20 10 440 205 none+#2b2b2b 0 ; o 190 115 85 none+#006633 3 ; o 290 115 85 none+#d98a1f 3 ; t 150 122 "13" 26 #006633 ; t 240 122 "5" 26 #2b2b2b ; t 330 122 "7" 26 #d98a1f ; t 425 200 "5" 24 #2b2b2b ; t 80 34 "sport" 18 #006633 ; t 400 34 "music" 18 #d98a1f | Start in the middle: 5. Then 18 − 5 = 13 and 12 − 5 = 7. Outside: 30 − 25 = 5.

Always fill in the *middle* first.

| Question | Count | Probability |
| sport and music | 5 | {5/30} = {1/6} |
| sport *or* music (or both) | 13 + 5 + 7 = 25 | {25/30} = {5/6} |
| only music | 7 | {7/30} |
| neither | 5 | {5/30} |

In math, "or" includes "both," unless somebody says "but not both." And don't forget the people outside the circles. They belong to the 30.

## Three steps: a tree

Three coins: 2 × 2 × 2 = 8 paths.

HHH, HHT, HTH, HTT, THH, THT, TTH, TTT

| Heads | 0 | 1 | 2 | 3 |
| Paths | 1 | 3 | 3 | 1 |
| Probability | {1/8} | {3/8} | {3/8} | {1/8} |

Four *results*, but not {1/4} each. With one head, there are three ways to get there.

::: Breakfast by chance
? You pick at random from 3 cereals, 2 kinds of milk and 4 fruits. How many breakfasts are there? How likely is "granola, oat milk, banana"?
3 × 2 × 4 = 24
= 24 breakfasts, {1/24}
:::

You don't have to draw all 24 ends. Multiplying is enough.

## Independent events: multiply

P(A and B) = P(A) × P(B), if one doesn't influence the other.

::: Two traffic lights
? The first is green 60% of the time, the second 45%. How likely is it that you can go straight through both?
0.6 × 0.45
= 0.27 = 27%
:::

But is that independent? If the city has timed the lights so that you get a "green wave," it isn't. Then you must watch and count. Never multiply without thinking about it first.

## Not, or, at least

::: At least one six in three rolls
? No six: {5/6} × {5/6} × {5/6} = {125/216}
1 − {125/216} = {91/216}
= about 42%
:::

{1/6} + {1/6} + {1/6} = 50% is a popular answer. Test it with six rolls: it would be 100%. But you know that six rolls without a six happen all the time.

## The more, the closer

Mei tosses three coins 80 times and gets HHH 14 times. Expected: 80 ÷ 8 = 10. The **experimental** probability is 17.5%, the **theoretical** 12.5%. After 800 throws it will very probably be closer. Not because the coins "make up" for the first 80, but because 4 extra are a lot in 80 and next to nothing in 800.

## The birthday surprise

How many people must be in a room so that two of them *probably* have the same birthday? 183? No. 23 are enough! Check it with classes in your school or with hockey teams (23 players on an NHL roster!). About every second team should have a pair.

## For grown-ups in Ontario

D2.1 brings "Venn and tree diagrams" for *more than one event*, D2.2 compares theory with experiment for multiple independent events. In a Venn diagram nearly all mistakes come from the overlap. "Who's been counted twice?" is the question that finds them.

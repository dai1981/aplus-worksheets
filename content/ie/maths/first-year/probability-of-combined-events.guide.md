## How many lunches?

A café has 3 kinds of bread, 4 fillings and 2 drinks. If you want to try a different lunch every day, how many days can you go there?

For each of the 3 breads there are 4 fillings: 12 sandwiches. For each of the 12 there are 2 drinks.

**3 × 4 × 2 = 24**

This is the **fundamental principle of counting**. If one thing can be done in m ways and *after that* another in n ways, then both together can be done in m × n ways. You multiply. You do not add.

::: A lock with four wheels
? 0 to 9 on every wheel
10 × 10 × 10 × 10
= 10,000 codes
? And if no digit may come twice?
10 × 9 × 8 × 7
= 5,040
:::

## A list of everything: the sample space

Toss a coin twice. "Two heads, one of each, two tails: three possibilities, so {1/3} each." A famous French mathematician wrote almost exactly that in the 1700s. And it is wrong!

!ptree H:1/2 T:1/2 ; H:1/2 T:1/2 ; H:1/2 T:1/2 | Four paths, not three.

Head-then-tail and tail-then-head are two different paths. So "one of each" has a probability of {2/4}, and two heads {1/4}. Try it: toss two coins 40 times. How often do you get one of each?

**You may only count if everything on your list is equally likely.**

::: At least one
? Three coins. The probability of at least one head?
There are 2 × 2 × 2 = 8 paths. Only one has no head at all: TTT
1 − {1/8}
= {7/8}
:::

"At least one" is almost always quicker by going around it: 1 minus none.

## Two dice in a grid

::: The difference
? Throw two dice and take the smaller from the bigger. How likely is a difference of 1?
(1, 2), (2, 3), (3, 4), (4, 5), (5, 6): 5 pairs. And each the other way round: 10 altogether
{10/36}
= {5/18}
:::

Draw the 6 × 6 grid and write the difference in every box. Which difference is the most common? *1. And 5 is the rarest.*

## Guessing in a test

A test has 2 questions with four answers each, and you guess both. How likely is it that both are right? There are 4 × 4 = 16 ways to tick, and one is right. {1/16}. *At least one* right? You would have to get both wrong in 3 × 3 = 9 of the 16 ways. So 1 − {9/16} = {7/16}.

## Overlapping groups: Venn diagrams

::: Do not count anyone twice
? In a class of 30, 18 play an instrument, 15 are in a sports club, and 8 do both.
Only an instrument: 18 − 8 = 10. Only sport: 15 − 8 = 7
Neither: 30 − 10 − 8 − 7 = 5
? P(instrument *or* sport)
10 + 8 + 7 = 25
= {25/30} = {5/6}
:::

Always start in the middle, with the 8. In maths, "or" includes those who do both. With set signs: I ∪ S is the union (either or both), and I ∩ S is the intersection (both).

If you simply add 18 + 15, you get 33 in a class of 30. The 8 were counted twice.

::: When they cannot overlap
? A spinner: P(red) = 0.3 and P(blue) = 0.45. It cannot be both.
0.3 + 0.45
= 0.75 for red or blue, and 0.25 for anything else
:::

## Two-way tables

| | Bus | Walk | Total |
| First Year | 36 | 24 | 60 |
| Second Year | 22 | 18 | 40 |
| Total | 58 | 42 | 100 |

1. One student out of all is picked. P(First Year who walks)? *{24/100} = {6/25}*
2. One *First Year* is picked. P(walks)? *{24/60} = {2/5}*

Look at the difference between the two. In the second, only the first row counts. Read who is being picked!

## Trying it out

If you do not know the probability, for example that a dropped piece of toast lands on the buttered side, you have to experiment. The **relative frequency** is {how often it happened//how often you tried}. The more you try, the closer you usually get. 10 slices are too few to say anything.

## Check yourself

1. 5 shirts and 3 pairs of trousers. How many outfits? *15*
2. A coin and a dice. P(head and a 6)? *{1/12}*
3. P(two dice show the same)? *{6/36} = {1/6}*
4. In how many ways can 4 friends stand in a row? *4 × 3 × 2 × 1 = 24*
5. P(at least one 6 with two dice)? *1 − {25/36} = {11/36}*

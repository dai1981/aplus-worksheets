## Two things happen. What now?

You roll two dice. Is a sum of 7 as likely as a sum of 12? For 12 there is one way, for 7 there are six. As soon as two events come together, you must organise the possibilities. The syllabus gives you two tools.

## Tool 1: the possibility diagram

For **two** steps with equally likely outcomes: one step along the top, the other down the side.

| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |

::: Count cells
? P(sum is 7), P(sum is a prime number), P(sum is at least 10)
7: six cells, {6/36} = {1/6}
2, 3, 5, 7, 11: 1 + 2 + 4 + 6 + 2 = 15
10, 11, 12: 3 + 2 + 1 = 6
= {1/6}, {5/12}, {1/6}
:::

(2, 5) and (5, 2) are two different cells. Imagine one red die and one blue die.

If two cards are drawn from the **same** pack, cross out the diagonal: you cannot draw the same card twice.

## Tool 2: the tree diagram

For steps with **unequal** chances or more than two steps.

!draw 340 200 ; - 30,100 130,50 K 2.5 ; - 30,100 130,150 K 2.5 ; - 160,50 250,24 K 2.5 ; - 160,50 250,76 K 2.5 ; - 160,150 250,124 K 2.5 ; - 160,150 250,176 K 2.5 ; t 145 55 "R" 17 R ; t 145 155 "B" 17 B ; t 264 29 "R" 17 R ; t 264 81 "B" 17 B ; t 264 129 "R" 17 R ; t 264 181 "B" 17 B ; t 70 62 "5/8" 14 ; t 70 144 "3/8" 14 ; t 200 26 "4/7" 14 ; t 200 78 "3/7" 14 ; t 200 126 "5/7" 14 ; t 200 178 "2/7" 14 | 5 red and 3 blue marbles, two are taken without replacement

- **Along** the branches: multiply. "First red **and then** red."
- **Between** different paths: add. "Red–blue **or** blue–red."
- The branches from each point add up to 1. All ends together also add up to 1.

Why multiply? Of 56 trials, {5/8} begin with red, that is 35. Of these 35, {4/7} go on with red, that is 20. So {20/56} = {5/8} × {4/7}.

::: One of each
? Find the probability of two different colours.
{5/8} × {3/7} + {3/8} × {5/7}
{15/56} + {15/56}
= {15/28}
:::

## With or without replacement

If the first marble goes back, nothing changes for the second draw: denominators 8 and 8. The two events are **independent**. If it stays out, there are only 7 left, and the numerator depends on what was taken.

"Two marbles are taken **at the same time**" is without replacement. "One after the other and put back" is with.

## "At least one"

::: Take the opposite
? A traffic light on Ravi’s way is red with probability 0.4. He passes three such lights, independent of each other. P(at least one is red)?
P(none) = 0.6 × 0.6 × 0.6 = 0.216
1 − 0.216
= 0.784
:::

"At least one" has many paths, "none" only one.

## The game that goes on

::: Who wins?
? Mei and Lina take turns rolling a die. Whoever rolls a 6 first wins. Mei begins. Find P(Mei wins on her second roll).
Mei no, Lina no, Mei yes
{5/6} × {5/6} × {1/6}
= {25/216}
:::

::: Letters
? A bag has n tiles, 4 of them vowels. Two are taken without replacement. P(both vowels) = {2/15}. Find n.
{4//n} × {3//n − 1} = {2/15}
180 = 2n(n − 1), so n^2 − n − 90 = 0
(n − 10)(n + 9) = 0
= 10 tiles
:::

This last type, a tree diagram that turns into a quadratic equation, is a favourite of the examiners.

## Mutually exclusive or independent?

| | Meaning | Rule |
| mutually exclusive | cannot both happen | P(A or B) = P(A) + P(B) |
| independent | one does not influence the other | P(A and B) = P(A) × P(B) |

These are different ideas. "King" and "heart" are independent but not mutually exclusive: there is a king of hearts. So P(king or heart) = {4/52} + {13/52} − {1/52} = {4/13}.

## Common mistakes

1. Adding along a branch: {5/8} + {4/7} is even greater than 1
2. Only one order counted
3. The second denominator not reduced

## Check yourself

1. Two dice: P(both show the same number)?
2. Two marbles from the bag above: P(both blue)?
3. A spinner shows red with probability 0.3. P(red exactly once in two spins)?
4. The probability of rain is 0.6 today. If it rains today, it is 0.7 tomorrow, otherwise 0.4. P(rain tomorrow)?

*(1: {1/6}. 2: {3/28}. 3: 0.42. 4: 0.42 + 0.16 = 0.58)*

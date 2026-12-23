## Two coins, three answers?

You toss two coins. You can get two heads, one head, or no heads. So is every one of them {1/3}? Try it 40 times, and you will see that "one head" comes much more often. Here is the reason.

| First coin | Second coin | Result |
| H | H | two heads |
| H | T | one head |
| T | H | one head |
| T | T | no heads |

There are four equal ways, and two of them give one head. So P(one head) = {2/4} = {1/2}. To see it better, use a penny and a dime. "Penny heads, dime tails" is not the same as "penny tails, dime heads".

This is the most important idea on the page: count the **equal** ways, and not the results that look different.

## Two number cubes

For two cubes, a table shows everything at once. Each box is one of 36 equal ways.

| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |

::: Read the table
? What are P(sum of 7), P(sum of 4), and P(sum of 10 or more)?
7 is on the long diagonal: 6 boxes. {6/36} = {1/6}.
4 is in 3 boxes. {3/36} = {1/12}.
10, 11, and 12: 3 + 2 + 1 = 6 boxes. {6/36} = {1/6}.
= {1/6}, {1/12}, and {1/6}
:::

A sum of 7 has the most ways, and that is why it plays a special role in many board games.

## Why do we multiply?

Take a coin and a number cube. What is P(heads and 4)? Imagine 120 people who play this game. About {1/2} of them get heads: 60 people. Of these 60, about {1/6} also roll a 4: 10 people. And 10 out of 120 is {1/12}.

You took a part **of a part**. That is always a multiplication: {1/2} × {1/6} = {1/12}.

!over 1/2 1/6 | One half of the square, and then one sixth of this half.

It also explains why the result gets smaller with each step. It is harder to have luck twice than once. If your answer for "A **and** B" is larger than P(A), you have added where you should multiply.

## Does the first step change the second?

::: With and without putting it back
? A bag has 4 green and 6 yellow marbles. You take two marbles. What is P(both green)?
**You put the first one back:** {4/10} × {4/10} = {16/100} = {4/25}.
**You keep the first one:** now there are only 3 green ones among 9 marbles.
{4/10} × {3/9} = {12/90} = {2/15}.
= {4/25} with putting back, {2/15} without
:::

Both numbers get smaller in the second fraction, the top and the bottom. Many students change only the bottom. Imagine that you hold the first green marble in your hand, and count again what is still in the bag.

## A tree for different steps

Use a tree when the steps are not the same. Write the probability on each branch.

- Along a path: **multiply**.
- For several paths that are all good: **add** them at the end.

::: Two paths
? It rains with a probability of 0.3. If it rains, Kim is late with a probability of 0.5. If it does not rain, she is late with a probability of 0.1. How likely is it that she is late?
Rain and late: 0.3 × 0.5 = 0.15.
No rain and late: 0.7 × 0.1 = 0.07.
0.15 + 0.07 = 0.22.
= 0.22
:::

## "At least one": go the other way

::: At least one six
? You roll a number cube twice. What is the probability of at least one 6?
The opposite is "no 6 at all": {5/6} × {5/6} = {25/36}.
1 − {25/36} = {11/36}.
= {11/36}
:::

The quick answer {1/6} + {1/6} = {12/36} is a little too large, because it counts the roll with two sixes twice. Look at the table with the 36 boxes: one row and one column have 11 boxes together, not 12.

## A simulation when it gets too hard

Some questions are too long to calculate. How many boxes of cereal do you need until you have all 6 toys? Let a number cube play the game. Each roll is one box, and each number is one toy. Roll until you have seen all six numbers, and write down how many rolls you needed. Do this 20 times and find the mean. Most people guess about 8 or 9 boxes. The true mean is close to 15.

The tool has to fit the probability. For 50% take a coin, for {1/6} a number cube, and for 30% ten cards with the numbers 0 to 9, where 0, 1, and 2 mean "yes".

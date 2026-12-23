## A map of everything that can happen

You draw a tree from left to right. At each fork you ask, "What can happen *now*?" Each branch gets its probability.

!draw 440 230 ; - 20,115 130,55 K 2 ; - 20,115 130,175 K 2 ; - 160,55 280,25 K 2 ; - 160,55 280,85 K 2 ; - 160,175 280,145 K 2 ; - 160,175 280,205 K 2 ; t 145 61 "R" 18 R ; t 145 181 "B" 18 B ; t 294 31 "R" 18 R ; t 294 91 "B" 18 B ; t 294 151 "R" 18 R ; t 294 211 "B" 18 B ; t 66 72 "5/8" 15 ; t 66 168 "3/8" 15 ; t 212 28 "4/7" 15 ; t 212 88 "3/7" 15 ; t 212 148 "5/7" 15 ; t 212 210 "2/7" 15 ; t 378 31 "20/56" 16 G ; t 378 91 "15/56" 16 G ; t 378 151 "15/56" 16 G ; t 378 211 "6/56" 16 G | 5 red and 3 blue sweets. You eat the first one, and take a second.

Two rules, and you’ve got it all.

- **Along** a path: multiply. ("Red **and then** red")
- **Between** paths: add. ("This way **or** that way")

::: One of each
? What is the probability that the two sweets have different colours?
Two paths: red–blue and blue–red.
{15/56} + {15/56}
= {30/56} = {15/28}
:::

If you find only one path, you get half of the answer. Ask yourself each time: can it also happen in the other *order*?

## Two checks that cost nothing

1. The branches at each fork add up to **1**.
2. All the ends together make **1**: 20 + 15 + 15 + 6 = 56 ✓.

Don’t simplify too early. {20/56} is easier to add than {5/14}.

## With or without putting back?

*Without:* the second time there’s one fewer. Below it says 7 and not 8. And if you took a red one, there’s one red fewer as well: {4/7}.

*With:* everything is as before. {5/8} again.

Look for words like "eats", "keeps", "two at the same time". Taking two at once is the same as taking them one after the other without putting back.

::: Two at once
? From 4 girls and 6 boys two are chosen. What is the probability of two girls?
{4/10} × {3/9}
= {12/90} = {2/15}
:::

## "At least one"

::: The fast way
? The light bulbs of a certain make are faulty with a probability of 0.05. You buy three. What’s the probability that at least one is faulty?
The opposite: all are good. 0.95³ = 0.857
1 − 0.857
= 0.143
:::

With a tree you’d have to add seven paths. With the opposite there’s just one.

## Depends on what?

If the second thing depends on the first, the branches have different numbers. That’s called **conditional**.

::: Rain and buses
? It rains on 30% of the mornings. In the rain, the bus is late with a probability of 0.6, and in dry weather with 0.1. How often is it late?
Rain and late: 0.3 × 0.6 = 0.18
Dry and late: 0.7 × 0.1 = 0.07
= 0.25: one day in four
:::

::: Now backwards
? The bus is late. What’s the probability that it’s raining?
Of the 0.25 late mornings, 0.18 are rainy.
0.18 ÷ 0.25
= 0.72
:::

"**Given that** it’s late" means: forget all the days when it was on time. Your new total is 0.25.

## Counts instead of fractions

A test for a rare illness is right in 95% of all cases. 1 in 1,000 people has the illness. Your test is positive. Are you ill?

Think of 20,000 people. 20 are ill, and 19 of them get a positive test. 19,980 are healthy, but 5% of them get a positive test *by mistake*: 999. So 19 + 999 = 1,018 positives, and only 19 of them are really ill. That’s less than **2%**!

When doctors were asked this, many of them said 95%. A tree with *people* on it instead of fractions (a "frequency tree") would have helped. That’s why it is in the GCSE.

## With x

::: An unknown number
? A bag has 6 white and x black counters. Two are taken without replacement. The probability of two white ones is {1/3}. Find x.
{6//x + 6} × {5//x + 5} = {1/3}
90 = (x + 6)(x + 5)
x² + 11x − 60 = 0, so (x + 15)(x − 4) = 0
= 4
:::

Check: {6/10} × {5/9} = {30/90} = {1/3} ✓.

## Is it fair?

A coin comes down heads with p = 0.6. How can you still make a fair decision with it? Toss it **twice**. Heads–tails: you win. Tails–heads: I win. Two the same: start again. 0.6 × 0.4 and 0.4 × 0.6 are equal, whatever p is! The mathematician John von Neumann thought of that, and computers still use the idea.

## Before you draw

1. How many stages are there? (Usually two, sometimes three.)
2. Do I need all the branches? "Six" and "not six" are enough. You needn’t draw six branches for a dice.
3. Does the second stage change?

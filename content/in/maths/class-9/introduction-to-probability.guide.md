## Will it rain on Saturday?

The weather app says 70%. It does not promise rain. It says: on ten days like this one, about seven were wet. Probability puts a number on "maybe", from 0 for *impossible* to 1 for *certain*.

!line 0 1 0.1 0 0.5 0.7 1 | 0 impossible, 0.5 as likely as not, 0.7 the app, 1 certain

A probability of 1.4 or of −0.2 does not exist. If your answer leaves the line, there is a mistake in it.

## Two ways to find the number

**Try it out.** Drop a paper cup 50 times. It lands on its side 38 times. The empirical (experimental) probability is {38/50} = 0.76. No theory could have told you this.

**Count.** A die has 6 faces, and none is preferred. Three of them are even. The theoretical probability of an even number is {3/6} = {1/2}. You have not rolled anything.

| | Empirical | Theoretical |
| You need | many trials | equally likely outcomes |
| You divide | times it happened by trials | favourable by all outcomes |
| Good for | cups, seeds, cricket | dice, coins, cards |

Counting works only if all outcomes are equally likely. "Either I win the race or I do not, so it is {1/2}" is wrong for that reason.

## What many trials do

Toss a coin 10 times: 7 heads is nothing strange. Toss it 1,000 times: 700 heads would be very strange. The fraction settles near {1/2} as the number of trials grows. But the coin has no memory. After five heads in a row the next toss is still {1/2}. Tails is not "due".

## Write down the sample space

The sample space is the list of all outcomes. For two coins: HH, HT, TH, TT. HT and TH are different, because the first coin and the second coin are different coins. Think of a ₹1 and a ₹2 coin.

!ptree H:1/2 T:1/2 ; H:1/2 T:1/2 ; H:1/2 T:1/2 | Two tosses: four equally likely ends.

::: Two dice
? What is the probability of the sum 7?
There are 6 × 6 = 36 outcomes
1 + 6, 2 + 5, 3 + 4, 4 + 3, 5 + 2, 6 + 1: that is 6 of them
= {6/36} = {1/6}
:::

The sum 12 has only one way, 6 + 6. So the sums 2 to 12 are **not** equally likely, and {1/11} for each would be wrong.

## The easy way round

Sometimes the opposite is easier to count. The probability of A and of "not A" add up to 1.

::: At least one head
? A coin is tossed 3 times
All outcomes: 2 × 2 × 2 = 8
No head at all: only TTT, so {1/8}
= 1 − {1/8} = {7/8}
:::

The words "at least one" should make you think of 1 minus "none".

## Read the bag correctly

A bag holds 9 green, 9 yellow and 3 white counters. The probability of *not green* is {12/21} = {4/7}. Three traps wait here:

- dividing by the 9 green ones: {12/9} is larger than 1
- dividing by the number of colours: there are 3 colours, but they are not equally likely
- forgetting to simplify

## With and without putting back

Take two cards from a bag with the letters K, I, T, E. If the first card goes back, there are 4 × 4 = 16 pairs. If it stays outside, only 4 × 3 = 12 pairs are left, and no letter comes twice. Look for the words "is replaced" before you draw the tree.

## A cricket question

A batter scored 50 or more in 12 of 40 matches. The empirical probability is {12/40} = 0.3. Does it mean 3 fifties in the next 10 matches? No. It means that about 3 would not surprise us. Her form, the pitch and the bowlers are not in the number.

## Experiment for the kitchen table

Shake ten ₹1 coins in a glass and throw them on a cloth. Write down the number of heads. Do it 30 times, all together, and draw a bar for each result from 0 to 10. A small hill grows round 5. Then discuss: why is 5 more common than 10? There is only one way to have ten heads, but 252 ways to have five.

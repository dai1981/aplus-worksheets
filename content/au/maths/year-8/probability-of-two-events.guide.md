## First, count everything

With one coin it's easy. With two things at once, people start guessing, and guesses are usually wrong. Two coins: are there three outcomes, "two heads, two tails, one of each"? Then each would have a chance of a third.

Take a 10c coin and a $1 coin and write down what can really happen: HH, HT, TH, TT. **Four.** One of each comes up in *two* ways, so its chance is {2/4} = {1/2}.

So before you calculate anything, make a complete list. There are four good tools for that.

## Tool 1: a grid

It works well for two dice, or two spinners. One goes along the top and one down the side.

::: The difference between two dice
? Roll two dice and subtract the smaller from the larger number. Which difference is the most likely?
There are 6 × 6 = 36 squares in the grid.
0: 6 squares (the diagonal). 1: 10. 2: 8. 3: 6. 4: 4. 5: 2.
Check: 6 + 10 + 8 + 6 + 4 + 2 = 36
= A difference of 1, with {10/36} = {5/18}
:::

(2, 3) and (3, 2) are two different squares. Imagine a red die and a blue die and you'll never doubt it again.

## Tool 2: a tree

!draw 420 230 ; - 40,115 150,60 G 3 ; - 40,115 150,170 G 3 ; - 180,60 300,30 G 3 ; - 180,60 300,90 G 3 ; - 180,170 300,140 G 3 ; - 180,170 300,200 G 3 ; t 165 66 "B" 18 G ; t 165 176 "W" 18 G ; t 312 36 "B" 18 G ; t 312 96 "W" 18 G ; t 312 146 "B" 18 G ; t 312 206 "W" 18 G ; t 375 36 "BB" 16 G ; t 375 96 "BW" 16 G ; t 375 146 "WB" 16 G ; t 375 206 "WW" 16 G ; t 165 20 "1st" 15 G ; t 312 12 "2nd" 15 G | Two throws with a counter: black on one side, white on the other.

Follow every path from left to right. Every tip is one outcome. A tree's useful when there are three steps, because then a grid doesn't work any more.

::: Three children
? A family has three children. How likely is it that there are exactly two girls? (Take boy and girl as equally likely.)
GGG, GGB, GBG, BGG, GBB, BGB, BBG, BBB: 8 outcomes
Exactly two girls: GGB, GBG, BGG
= {3/8}
:::

## Tool 3: a two-way table

This is for people or things that you sort in two ways.

| | Plays sport | No sport | Total |
| Year 8 | 54 | 26 | 80 |
| Year 9 | 48 | 32 | 80 |
| Total | 102 | 58 | 160 |

Fill in the gaps first; every row and every column has to add up. Then watch the wording very carefully.

::: Three questions, three answers
? Choose somebody at random.
Year 8 *and* plays sport: 54 of 160
Plays sport: 102 of 160
Year 8 *or* plays sport: 54 + 26 + 48 = 128 of 160
= {27/80}, {51/80} and {4/5}
:::

"Or" in maths means "at least one of the two". Those who do both are included.

## Tool 4: a Venn diagram

!draw 420 220 ; r 10 10 400 200 W+G ; o 160 110 80 H+G ; o 260 110 80 L+G ; f T+G "M210 47.5A80 80 0 0 1 210 172.5A80 80 0 0 1 210 47.5Z" ; t 115 116 "9" 20 G ; t 210 116 "6" 20 G ; t 305 116 "8" 20 G ; t 385 195 "7" 20 G ; t 115 30 "dog" 16 G ; t 305 30 "cat" 16 G | 30 students: who has a dog, who has a cat?

**Always start in the middle.**

::: From words to diagram
? In a class of 30, 15 have a dog, 14 have a cat and 6 have both. How many have neither?
Middle: 6
Only a dog: 15 − 6 = 9. Only a cat: 14 − 6 = 8.
9 + 6 + 8 = 23
= 30 − 23 = 7
:::

If you add 15 + 14 = 29, you count the six twice. That gives a formula: P(A or B) = P(A) + P(B) − P(both). Here: 15 + 14 − 6 = 23.

**Mutually exclusive** means that the middle is empty. "A 2" and "an odd number" on one die can't happen together. Then you're allowed simply to add.

## The clever way: the opposite

"At least one" usually has lots of cases. The opposite, "none at all", has just one.

::: At least one six
? Roll two dice. How likely is at least one six?
No six: 5 × 5 = 25 of the 36 squares
36 − 25 = 11
= {11/36}
:::

Not {12/36}. The double six would have been counted twice.

## How many possibilities?

You don't always need the full list. If you've got 4 T-shirts and 3 pairs of shorts, there are 4 × 3 = 12 outfits, because each T-shirt goes with 3 shorts. With 2 pairs of shoes as well, it's 24. You multiply the branches of the tree.

::: Lunch deal
? 5 rolls, 4 drinks and 3 snacks. How many different lunches?
5 × 4 × 3
= 60
:::

## Is this game fair?

Two players roll two dice. Ana gets a point if the *product* is even, and Ben gets one if it's odd. Fair? The product is only odd if both numbers are odd: 3 × 3 = 9 squares out of 36. So Ana wins three times as often. How would you change the points so that it becomes fair? And what if you use the *sum* instead of the product?

## For parents and carers

Ask, "If I toss two coins, what are the chances of one head and one tail?" Many adults say a third. Let your child convince you with a list. Then toss two coins 40 times together and count. If one of each comes up about 20 times rather than 13, the list has won.

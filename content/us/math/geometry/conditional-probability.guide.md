## New information makes the world smaller

Somebody rolls a number cube under a cup. What is the chance of a 6? {1/6}. Now she looks and says, "It is an even number." Suddenly only 2, 4, and 6 are left, and the chance is {1/3}.

The cube has not changed. What changed is the list of possible cases. That is all that "given" means: **throw away everything that no longer fits, and count again.**

P(6 | even) reads "the probability of a 6, given that it is even". What stands **after** the bar is what you already know.

## With a table, just cover the rest

| | Walks | Takes the bus | Total |
| 9th grade | 18 | 42 | 60 |
| 10th grade | 30 | 30 | 60 |
| Total | 48 | 72 | 120 |

::: Same numbers, different questions
? A student is chosen from the table.
P(walks) looks at everybody: {48/120} = 0.4.
P(walks | 9th grade) looks only at the first row: {18/60} = 0.3.
P(9th grade | walks) looks only at the first column: {18/48} = 0.375.
P(walks and 9th grade) looks at one cell out of everybody: {18/120} = 0.15.
= 0.4, 0.3, 0.375, and 0.15
:::

Lay your hand over all rows or columns that do not belong to the condition. The total that you can still see is the bottom of the fraction.

P(A | B) and P(B | A) are different questions. Of all professional basketball players, most are tall. Of all tall people, hardly anybody is a professional basketball player.

## Without a table: divide by what you know

P(B | A) = P(A and B) ÷ P(A)

It is the same as the hand on the table. P(A) is the part of the world that is left.

::: From percentages
? 40 percent of the customers buy coffee. 14 percent buy coffee **and** a muffin. A customer buys coffee. How likely is it that he also takes a muffin?
Given: coffee. 0.14 ÷ 0.40.
= 0.35, so 35 percent
:::

If you get more than 1, you divided the wrong way around. "Both" can never be more likely than one of them alone.

## Or: do not count anybody twice

In a class, 14 students play a sport, 11 play an instrument, and 5 do both. How many do at least one? Not 25, because the five were counted in both groups. 14 + 11 − 5 = 20.

::: The same with probabilities
? A card is drawn from a deck of 52. What is the chance of a heart or a king?
Hearts: 13. Kings: 4. The king of hearts is in both.
13 + 4 − 1 = 16.
= {16/52} = {4/13}
:::

If two events cannot happen together, like "a king" and "a five" on one card, there is nothing to subtract. They are called **mutually exclusive**.

## Independent: the news does not help

Two events are independent if knowing one tells you nothing about the other. A coin and a number cube do not know each other.

There are two tests, and one is enough.

- Is P(A) × P(B) = P(A and B)?
- Is P(B | A) = P(B)?

::: Test the table above
? Are "9th grade" and "walks" independent?
P(walks) = 0.4, but P(walks | 9th grade) = 0.3.
The two numbers are different.
= No. Ninth graders walk less often.
:::

"Independent" and "mutually exclusive" sound alike, and yet they are nearly opposites. If two events exclude each other, then knowing one tells you a lot: the other one cannot happen.

## Put it back, or keep it?

A bag has 4 red and 6 blue marbles. You draw two.

| | First red | Second red | Both red |
| with replacement | {4/10} | {4/10} | {16/100} = 0.16 |
| without replacement | {4/10} | {3/9} | {12/90}, about 0.13 |

Without replacement, **two** numbers change for the second draw: one red marble is missing, and one marble in all. People often remember only one of them.

::: One of each
? You draw two marbles without replacement. What is the chance to get one red and one blue?
Red, then blue: {4/10} × {6/9} = {24/90}.
Blue, then red: {6/10} × {4/9} = {24/90}.
= {48/90} = {8/15}
:::

Both orders count, so add them. Along a path you multiply, and between paths you add.

## At least one: turn it around

::: Three tries
? You hit a free throw with a probability of 0.7. What is the chance to hit at least one out of three?
The opposite is: no hit at all. 0.3 × 0.3 × 0.3 = 0.027.
= 1 − 0.027 = 0.973
:::

"At least one" has many cases, and its opposite has only one. So always count the opposite.

## Why it matters

A test finds a rare disease in 99 percent of the sick people, and it is wrong for only 5 percent of the healthy ones. Your test is positive. Are you sick? Take 10,000 people, and suppose that 10 of them are sick. The test finds about 10 of them. But 5 percent of the 9,990 healthy people are about 500 more positive tests. So out of roughly 510 positive tests, only 10 belong to sick people: 2 percent.

P(positive | sick) is large, and P(sick | positive) is small. Doctors know this, and that is why they do a second test before they worry you.

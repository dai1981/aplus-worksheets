## How sure are you?

"It will probably rain this afternoon." In Singapore in December that is a fair guess, but how probable is it? Probability gives you a number between 0 and 1. 0 means impossible, 1 means certain, and 0.5 means that you could just as well toss a coin.

P(E) = {number of outcomes favourable to E//total number of outcomes}

This formula has a small print: all outcomes must be **equally likely**.

::: The small print matters
? "A lift either works or it does not, so the probability is {1/2}." What is wrong?
There are two outcomes, but they are not equally likely.
= You need data, not the formula.
:::

## List the sample space

The set of all outcomes is called the **sample space** S. Write it down before you count.

::: Numbers on cards
? One of the cards 1 to 20 is drawn. Find P(prime), P(multiple of 3) and P(greater than 20).
Primes: 2, 3, 5, 7, 11, 13, 17, 19: 8 cards
Multiples of 3: 3, 6, 9, 12, 15, 18: 6 cards
= {2/5}, {3/10} and 0
:::

::: Letters
? A letter of SINGAPORE is chosen at random. Find P(vowel).
I, A, O, E: 4 of 9
= {4/9}
:::

In MISSISSIPPI, the four S are four different outcomes, although they look alike: P(S) = {4/11}.

::: Two-digit numbers
? A two-digit number is chosen at random. What is the probability that it is a perfect square?
From 10 to 99 there are 90 numbers (99 − 9).
16, 25, 36, 49, 64, 81
= {6/90} = {1/15}
:::

## The opposite event

Either E happens or it does not. So P(E) + P(not E) = 1, and P(not E) = 1 − P(E).

::: Often shorter
? P(a number from 1 to 100 is not a multiple of 10)?
10 multiples. 1 − {10/100}
= {9/10}
:::

Look for the words "at least one" and "not". They often call for the opposite event.

## With algebra

::: Balls in a bag
? A bag has 8 red balls and x blue balls. The probability of blue is {3/5}. Find x.
{x//x + 8} = {3/5}
5x = 3x + 24
= x = 12
:::

::: Then something changes
? How many red balls must now be added to make the probability of blue {1/2}?
12 blue, so 12 red are needed.
= 4 more
:::

The total changes as well! Adding 4 red balls changes top and bottom of P(red).

## Theory and experiment

Throw a die 60 times. In theory each number comes 10 times. In reality you might get 7, 13, 9, 12, 8, 11. That is normal. After 60 000 throws, the shares would lie very close to {1/6}. The **relative frequency** comes near the probability when the number of trials is large.

| Throws | Sixes | Relative frequency |
| 60 | 13 | 0.217 |
| 600 | 109 | 0.182 |
| 6000 | 1012 | 0.169 |

So if 60 throws bring 13 sixes, the die is probably fine. If 6000 throws bring 1300 sixes, something is wrong with it.

::: Expected number
? A seed grows with probability 0.85. About how many of 240 seeds will grow?
240 × 0.85
= about 204
:::

"Expected" does not mean "guaranteed".

## A die has no memory

Five heads in a row. Is tails "due" now? No. The coin does not know what it did before. The probability is still {1/2}. Gamblers lose much money with this error. It even has a name, the gambler’s fallacy.

::: Winning numbers
? In a draw of 6 numbers from 49, is 1, 2, 3, 4, 5, 6 less likely than 4, 11, 23, 30, 38, 45?
Every set of six numbers has the same chance: 1 in 13 983 816.
= Equally likely, and equally hopeless
:::

## Area as probability

::: Dart
? A dart lands at random on a square board of 20 cm. In it there is a circle with a radius of 5 cm. Find P(circle).
25π ÷ 400
= 0.196 (3 s.f.)
:::

## Common mistakes

1. "3 out of 8" written as 3 : 8. The ratio 3 : 8 is something else.
2. A probability greater than 1. Look for the mistake at once.
3. Counting from 10 to 99 as 89 numbers

## Check yourself

1. A day of the week is chosen at random. P(it begins with T)?
2. A box has red, blue and green pens. P(red) = 0.35 and P(blue) = 0.4. There are 10 green ones. How many pens are there?
3. An integer from 1 to 50 is chosen. P(it is divisible by 4 or by 6)?

*(1: {2/7}. 2: 0.25 is 10 pens, so 40. 3: 12 + 8 − 4 = 16, {8/25})*

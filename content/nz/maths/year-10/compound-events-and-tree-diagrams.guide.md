## Three doors

You're on a game show. Behind one of three doors there's a car, behind the other two there are goats. You choose door 1. The host, who knows where the car is, opens door 3: a goat. "Would you like to change to door 2?"

Nearly everyone says: "It doesn't matter, it's fifty-fifty." It isn't. **If you change, you win twice as often.** Even professors have argued about it. A tree settles the argument.

!draw 360 200 ; - 20,100 120,40 #2b2b2b 2 ; - 20,100 120,160 #2b2b2b 2 ; - 190,40 260,40 #2b2b2b 2 ; - 190,160 260,160 #2b2b2b 2 ; t 60 56 1/3 14 #b36b00 ; t 60 152 2/3 14 #b36b00 ; t 155 45 car 14 ; t 155 165 goat 14 ; t 225 32 change 12 ; t 225 152 change 12 ; t 308 45 goat 14 ; t 308 165 car 14 #1b7f4b | What happens if you always change: goat with 1/3, car with 2/3

First choice: car with {1/3}, goat with {2/3}. If you had a goat, the host has to show you the *other* goat, and the last door is the car. So by changing you win in {2/3} of all cases.

Play it 30 times with three cards at home. You'll believe it then.

## What a tree can do

- One branch for every possibility, step by step.
- At every fork the branches add up to **1**.
- **Along** a path: multiply. ("And")
- **Between** finished paths: add. ("Or")
- All the ends together: 1. That's your check.

## With and without

::: Two teachers from 5 women and 3 men are drawn by lot
? Without putting back: {5/8} × {4/7} = {20/56} for two women
{3/8} × {2/7} = {6/56} for two men
Mixed: 1 − {26/56} = {30/56}
= {15/28} for one of each
:::

If the first name went back into the hat, it would be {5/8} × {5/8}. And the same person could win twice.

## Three steps, only one path

*What's the probability of having no red light at three crossings, if each is red with 0.4?* 0.6 × 0.6 × 0.6 = 0.216. *And at least one red?* 1 − 0.216 = **0.784**. You'd need to add up seven paths. The opposite needs one.

"At least one" → think of "none" first.

## A test for a rare disease

0.5% of people have an illness. A test finds it in 98% of cases, but in 3% of the healthy ones it's also positive. Your test's positive. How worried should you be?

Take 10 000 people:

| | Positive | Negative | Total |
| ill | 49 | 1 | 50 |
| healthy | 299 | 9651 | 9950 |
| Total | 348 | 9652 | 10 000 |

*(3% of 9950 is 298.5, rounded.)* Out of 348 positives only 49 are ill: **14%**. Not 98%! Because there are so many healthy people, their few mistakes outnumber the real cases. That's why there's always a second test.

With numbers of people it's much easier than with fractions. A two-way table and a tree show the same thing.

## Independent? Check it!

A and B are independent if P(A and B) = P(A) × P(B).

100 students: 40 wear glasses, 30 play an instrument, 12 do both. 0.4 × 0.3 = 0.12 ✓. Independent, at least in this group. With 20 for both they wouldn't be.

*Mutually exclusive* is something else: they can't both happen, so P(A and B) = 0. And if A happens, you know for sure that B doesn't. That's the opposite of independent!

## Is it fair?

A game: you pay $1 and roll two dice. For a double you get $5. {1/6} × 5 = 83c on average. You lose about 17c per game. At a school gala that's exactly right: 300 games bring about $50. But don't play it yourself all evening.

## Try these

1. P(rain) = 0.3 on each of two days, independent. P(at least one dry day)?
2. 4 red, 5 blue, two without replacement. P(both blue)?
3. A netballer scores 80% of her shots. P(three in a row)?
4. P(A) = 0.5, P(B) = 0.4, P(A and B) = 0.1. Independent?

*Answers: 1 − 0.09 = 0.91. {5/18}. 0.512. No, it would have to be 0.2.*

## For families

Play the three doors with three cups and a lolly. One of you is the host. Play 20 times without changing, then 20 times with changing, and keep a tally. Around 7 against around 13! After that the tree is suddenly interesting to everyone.

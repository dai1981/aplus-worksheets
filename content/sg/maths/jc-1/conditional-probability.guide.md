## The world gets smaller

P(rain on a day in Singapore) is about {1/2}. P(rain, **if** the sky is already black)? Much more. A condition throws away all cases that do not fit. You calculate with those that remain.

**P(A | B) = {P(A ∩ B)//P(B)}**, read "A given B"

The denominator is the new world, the numerator is the part of A that still lives in it.

::: From a table
? 200 students were asked whether they take the MRT. JC 1: 72 yes, 28 no. JC 2: 54 yes, 46 no. Find P(MRT | JC 2) and P(JC 2 | MRT).
{54/100} and {54/126}
= 0.54 and 0.429 (3 s.f.)
:::

The same 54 above, another number below. P(A | B) and P(B | A) are two different questions. "Most lions are animals" does not mean "most animals are lions".

## Independence, seen again

A and B are independent if P(A | B) = P(A). The news "B has happened" is worthless for A. Insert it into the formula: P(A ∩ B) = P(A)P(B). So both tests say the same.

::: Prove or disprove
? P(A) = 0.4, P(B) = 0.5, P(A | B′) = 0.4. Are A and B independent?
P(A ∩ B′) = 0.4 × 0.5 = 0.2
P(A ∩ B) = 0.4 − 0.2 = 0.2
P(A)P(B) = 0.2
= Yes
:::

## The tree, read backwards

In a tree, the second branches already **are** conditional probabilities. Along a branch: P(B) × P(A | B) = P(A ∩ B). That is just the formula multiplied out. Exam questions like to ask against the direction of the tree: the second result is known, what was the first?

!ptree D:0.01 H:0.99 ; T+:0.95 T−:0.05 ; T+:0.04 T−:0.96 | D: has the disease, H: healthy, T+: positive test

::: The positive test
? A disease affects 1% of people. The test finds 95% of the sick, but is also positive for 4% of the healthy. You test positive. How likely are you ill?
Sick and positive: 0.01 × 0.95 = 0.0095
Healthy and positive: 0.99 × 0.04 = 0.0396
{0.0095//0.0095 + 0.0396}
= 0.193
:::

Not 95%, but 19%! Imagine 10 000 people: 95 sick ones with a positive test, 396 healthy ones with a positive test. The healthy are simply so many. During the pandemic a second test was therefore important.

Recipe: **the path you want, divided by all paths that lead to the known result.**

## Infinite trees

::: Badminton
? Two players take turns serving until someone makes a mistake. Ana, who starts, makes one with probability 0.2, Bei with 0.25. P(Ana makes the first mistake)?
0.2 + (0.8 × 0.75) × 0.2 + (0.8 × 0.75)^2 × 0.2 + …
GP: a = 0.2, r = 0.6
{0.2//1 − 0.6}
= 0.5
:::

Here the sequences chapter comes back. And another question: "Given that Ana made the first mistake, what is the probability that it was on her first serve?" 0.2 ÷ 0.5 = 0.4.

## With counting

::: Given that…
? 4 cards are drawn from the digits 1 to 9 without replacement. Given that all are odd, find P(5 is among them).
New world: 4 out of the 5 odd digits, ⁵C₄ = 5 ways
With the 5: choose 3 more from 4, ⁴C₃ = 4
= {4/5}
:::

With equally likely outcomes, simply count in the small world. The formula with two fractions would give the same after more work.

## The words

| Text | Meaning |
| given that B | P(… ∣ B) |
| if it is known that B | P(… ∣ B) |
| of those who B, how many A | P(A ∣ B) |
| A and B | P(A ∩ B) |

"What is the probability that a randomly chosen student is a girl **who** plays tennis" is **and**, not **given**. Listen carefully to that little word.

## Common mistakes

1. Condition and event swapped
2. P(B) in the denominator taken from only one path
3. P(A′ | B) = 1 − P(A | B) is right, but P(A | B′) = 1 − P(A | B) is wrong!

## Check yourself

1. P(A) = 0.5, P(B) = 0.3, P(A | B) = 0.6. Find P(A ∪ B) and P(B | A).
2. Two dice. Given that the sum is at least 10, P(at least one 6)?
3. Machine X makes 70% of all bulbs with 2% defective ones, machine Y the rest with 5%. A bulb is defective. P(from Y)?
4. A family has two children, at least one of them a girl. P(both girls)?

*(1: 0.62 and 0.36. 2: {5/6}. 3: 0.015 ÷ 0.029, about 0.517. 4: {1/3})*

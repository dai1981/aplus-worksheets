## Tell a robot how to make chai

"Put some tea in." How much? "Boil it for a while." How long? A friend understands you. A machine does not. An **algorithm** is a list of steps so clear that nobody has to guess, and it always comes to an end.

You have used algorithms since Class 2: adding in columns, long division. The word comes from the name of al-Khwārizmī, who explained the Indian way of calculating with ten digits to readers in Baghdad around 825 CE.

Three tests for any algorithm:

1. Is every step clear?
2. Does it always stop?
3. Is the answer right for **every** input, not only for the one you tried?

## Euclid’s method for the HCF

::: HCF of 252 and 105
? Divide, keep the remainder, go on
252 = 105 × 2 + 42
105 = 42 × 2 + 21
42 = 21 × 2 + 0
= 21, the last divisor
:::

Why does it work? Take a common divisor of 252 and 105. It also divides 252 − 2 × 105 = 42. And a common divisor of 105 and 42 divides 252. So the two pairs have the same common divisors, and the same largest one. The numbers get smaller, the HCF stays. At the end only the HCF is left.

Why does it stop? Each remainder is smaller than the one before and never negative. That cannot go on for ever.

Think of it as a floor of 252 × 105 cm that you cover with the largest possible squares. The side of the smallest square is the HCF.

Āryabhaṭa used the same chain of divisions in his *kuṭṭaka*, the "pulveriser", to solve harder problems about remainders.

## Same answer, different work

You could find the HCF of 252 and 105 by testing 105, 104, 103 … That needs 85 tests until you reach 21. Euclid needed 3 divisions. For numbers with 30 digits the first way takes longer than the age of the universe, the second takes less than a second. So we do not ask only "is it right?" but also "how many steps?"

## A square root by averaging

Want √10? Guess 3. If 3 is too small, then 10 ÷ 3 is too large. The truth lies between them, so take the middle.

::: Two rounds for √10
? Guess 3
10 ÷ 3 ≈ 3.3333, middle: 3.1667
10 ÷ 3.1667 ≈ 3.1579, middle: 3.1623
= √10 is about 3.1623
:::

After two rounds four decimal places are correct. The number of correct digits roughly doubles in each round.

## The sieve

Write the numbers from 2 to 50. Keep 2, cross out its other multiples. Keep the next number that is still there, 3, cross out its multiples. Then 5, then 7. Now stop! What is left is prime.

Why may you stop at 7? A number up to 50 that is not prime has a factor whose square is at most 50. The next prime is 11, and 11 × 11 = 121 is already too large.

## Doubling and halving

62 × 39 without tables: halve the first, double the second, add the lines where the first number is odd.

| Halve | Double | Odd? |
| 62 | 39 | no |
| 31 | 78 | yes |
| 15 | 156 | yes |
| 7 | 312 | yes |
| 3 | 624 | yes |
| 1 | 1248 | yes |

78 + 156 + 312 + 624 + 1248 = 2418, and 62 × 39 = 2418. The odd lines spell 62 in base 2. Your computer multiplies very much like this.

## Follow the steps with a table

When a question says "what is the output?", do not do it in your head. Make a small table with one column for each number that changes, and one row for each round. Most mistakes come from doing a loop once too often.

A famous puzzle: halve an even number; for an odd one take 3 times it plus 1. From 21 you get 64, 32, 16, 8, 4, 2, 1. Seven steps. Does this reach 1 from **every** number? Nobody has proved it. So we do not even know whether it passes test 2.

## Family task

Write an algorithm for tying a shoelace or folding a paper boat. Read it aloud, one step at a time. The other person does exactly what you say and nothing else. You will rewrite step 2 at least three times. That is programming.

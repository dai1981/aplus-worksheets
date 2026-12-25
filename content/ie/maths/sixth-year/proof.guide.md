## 1, 2, 4, 8, 16, …

Mark some points on a circle and join every pair with a straight line. Count the regions.

| Points | 1 | 2 | 3 | 4 | 5 |
| Regions | 1 | 2 | 4 | 8 | 16 |

What comes for 6 points? Everybody says 32. Draw it carefully, with no three lines through one spot, and count: **31**.

Five examples that fit, and the pattern is still false. That is why mathematicians are not satisfied with examples, and why a proof is worth the trouble.

## Four tools

!flow To show it is false: one example against it ; To show it is true: a chain of reasons ; Too many kinds: split into cases ; No way in: suppose the opposite

## A counterexample

*“If n is prime, then 2^n − 1 is prime.”* It works for 2, 3, 5 and 7, which give 3, 7, 31 and 127. For 11 we get 2,047, and that is 23 × 89. Finished. One case is enough, but you must **show** that it fails, not only name it.

## A chain of reasons

::: Direct proof
? Prove that the difference between the squares of two consecutive odd numbers is a multiple of 8.
Call the numbers 2n − 1 and 2n + 1, with n a whole number.
(2n + 1)^2 − (2n − 1)^2 = (4n^2 + 4n + 1) − (4n^2 − 4n + 1)
= 8n, and that is 8 times a whole number
:::

If you try 5 and 3 (16) and 9 and 7 (32) first, you see where you are going. But trying is not proving. The letters do the work, because n can be **any** whole number.

If you call the odd numbers 2n + 1 and 2m + 1, you have proved something else: then they need not be neighbours.

## Case by case

::: Nothing left over
? Prove that n^2 never leaves remainder 2 when divided by 3.
Every whole number is 3k, 3k + 1 or 3k + 2.
(3k)^2 = 9k^2: remainder 0
(3k + 1)^2 = 9k^2 + 6k + 1: remainder 1
(3k + 2)^2 = 9k^2 + 12k + 4, and 4 is 3 + 1: remainder 1
= Only 0 and 1 are possible
:::

So 3,000,002 is not a square, and you know it without a calculator. The cases must cover **everything**; that is the sentence people forget to write.

## Suppose the opposite

About 2,300 years ago Euclid proved that the prime numbers never end. It is still one of the finest arguments there is.

::: By contradiction
? Prove that there is no largest prime.
Suppose there are only finitely many primes, and we have them all in a list.
Multiply them all together and add 1. Call the result N.
Dividing N by any prime in the list leaves remainder 1. So none of them divides N.
But every whole number above 1 is divisible by some prime. That prime is not in our list.
= The list was not complete, whatever list we took
:::

N itself need not be prime. 2 × 3 × 5 × 7 × 11 × 13 + 1 is 30,031, which is 59 × 509. Both of these are new primes, and that is all we need.

The first line should always be “Suppose…”, and the last should say what broke and what follows.

## Dominoes

The Higher Level course adds one more tool: **proof by induction**. Push the first domino over, and make sure that each one knocks down the next. Then they all fall.

::: Induction
? Prove that 1 + 3 + 5 + … + (2n − 1) = n^2 for every natural number n.
First domino: for n = 1 the left side is 1 and the right side is 1.
Assume it is true for n = k: 1 + 3 + … + (2k − 1) = k^2
Add the next odd number, 2k + 1, to both sides. On the right: k^2 + 2k + 1, which is (k + 1)^2
That is exactly the statement for n = k + 1.
= True for 1, and if true for k then for k + 1. So true for all n in ℕ
:::

In the exam, induction is used for sums, for divisibility, for inequalities and for De Moivre’s theorem. Always the same four steps, and the last sentence is worth marks.

Proofs of Theorems 11, 12 and 13 in geometry can also be asked for at Higher Level. There the reasons are written beside each statement.

## Check yourself

1. Find a counterexample: “x^2 > x for every real number x.”
2. Prove that the sum of three consecutive whole numbers is a multiple of 3.
3. What is wrong here: “It is true for n = 1, 2, 3 and 100, so it is always true”?

*Answers: 1. x = 0.5, since 0.25 is smaller. 2. (n − 1) + n + (n + 1) is 3n. 3. Four examples are only four examples; remember the circle.*

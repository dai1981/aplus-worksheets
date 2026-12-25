## How many ways home?

You live 3 blocks east and 2 blocks north of the school. The streets form a grid, and you never walk away from home. How many different routes are there?

Every route is a list of five moves: three E and two N. EENEN is one of them. You only have to decide **which two** of the five moves are N. That is 5 over 2, or 10 routes.

Write the number of ways to each corner on a map of the grid, and each number is the sum of its two neighbours nearer the school. You have drawn Pascal’s triangle.

## What have routes to do with brackets?

(x + y)^5 means (x + y)(x + y)(x + y)(x + y)(x + y). To multiply out, take one letter from each bracket, in every possible way, and add everything up. To get x^3y^2 you must take y from two of the five brackets. There are 10 ways, so the term is 10x^3y^2.

It is the same count. **A coefficient tells you how many ways there are.**

| n | Coefficients |
| 0 | 1 |
| 1 | 1, 1 |
| 2 | 1, 2, 1 |
| 3 | 1, 3, 3, 1 |
| 4 | 1, 4, 6, 4, 1 |
| 5 | 1, 5, 10, 10, 5, 1 |

Up to about n = 6 the triangle is the quickest way. For one term from a large power use the **general term**:

T_(r+1) = [n over r] × x^(n−r) × y^r

It is number r + 1 because we start counting at r = 0. The third term has r = 2.

## Brackets round everything

::: A minus and a number in front
? Expand (2x − 3)^4.
Coefficients 1, 4, 6, 4, 1. First part 2x, second part −3.
(2x)^4 + 4(2x)^3(−3) + 6(2x)^2(−3)^2 + 4(2x)(−3)^3 + (−3)^4
= 16x^4 − 96x^3 + 216x^2 − 216x + 81
:::

Two checks take ten seconds. The signs should alternate when there is a minus in the bracket. And with x = 1 the bracket is −1, so everything must add up to (−1)^4: 16 − 96 + 216 − 216 + 81 is 1. It does.

Forgetting to raise the 2 as well as the x gives 2x^4 at the start. That one mistake spoils every term.

## One term only

::: The term without x
? Find the term independent of x in (x^2 + {1/x})^6.
General term: [6 over r] (x^2)^(6−r) × (x^(−1))^r
Powers of x: 12 − 2r − r = 12 − 3r
No x means 12 − 3r = 0, so r = 4
6 over 4 is 15
= 15, and it is the fifth term
:::

Collect the powers of x **first**, find r, and only then work out the number. If r is not a whole number, there is no such term.

## Quick estimates

Interest, inflation and errors are usually small numbers. Then only the first few terms matter.

::: Without a calculator
? Estimate 1.02^5.
(1 + 0.02)^5 = 1 + 5(0.02) + 10(0.02)^2 + …
1 + 0.1 + 0.004
= about 1.104 (exact: 1.10408…)
:::

So 2% a year for five years is a bit more than 10%. The extra 0.4% is interest on interest, and it is the third term of the expansion.

## Things to notice

- There are n + 1 terms, not n.
- The powers in every term add up to n.
- The coefficients in one row add up to 2^n. Put x = 1 and y = 1 to see why.
- [n over r] is the same as [n over n − r]: choosing 2 to take is choosing 3 to leave.

The binomial theorem is on the Leaving Certificate Higher Level course. It returns in probability, with p and q in place of x and y, and in proofs by induction. The formula is in the *Formulae and Tables* booklet.

## Check yourself

1. How many routes are there to a house 4 blocks east and 3 blocks north?
2. Find the coefficient of x^2 in (1 + 3x)^5.
3. Which term of (x + 2)^8 contains x^5?

*Answers: 1. 7 over 3, which is 35. 2. 10 × 9, so 90. 3. r = 3, so the fourth term.*

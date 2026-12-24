## Like in Grade 5, only with x

17 ÷ 5 is 3, remainder 2. So 17 = 5 × 3 + 2. Polynomials do the same:

**P(x) = (divisor)(quotient) + remainder**

::: Long division
? (x³ − 2x² − 5x + 8) ÷ (x − 3)
x³ ÷ x = x². Subtract x³ − 3x²: left x² − 5x
x² ÷ x = x. Subtract x² − 3x: left −2x + 8
−2x ÷ x = −2. Subtract −2x + 6: left 2
= x² + x − 2, remainder 2
:::

Divide, multiply, *subtract*, bring down. Most mistakes happen when subtracting. Put the row in brackets.

A power is missing? x³ − 7 is x³ + 0x² + 0x − 7. Keep a place for it!

## The remainder without dividing

Put x = 3 into P(x) = (x − 3)(...) + R. The bracket turns to 0, whatever stands behind it. So P(3) = R. That's the whole proof of the **remainder theorem**:

*If you divide P(x) by x − a, the remainder is P(a).*

Check: 27 − 18 − 15 + 8 = 2. Right!

For 2x − 1 you put in {1/2}. For x + 4 you put in −4. Always the number that makes the divisor zero.

## Remainder 0: a factor!

**Factor theorem:** x − a is a factor of P(x) *exactly* when P(a) = 0.

::: Factor completely
? P(x) = x³ − 4x² + x + 6
Try P(1) = 4. No. P(−1) = −1 − 4 − 1 + 6 = 0. Yes!
So x + 1 is a factor. Divide: x² − 5x + 6
= (x + 1)(x − 2)(x − 3)
:::

## Which numbers should you try?

Not all of them! If the leading coefficient is 1, only the *factors of the constant*. For 6: ±1, ±2, ±3, ±6. If there's a number in front, then also fractions: {factor of the last//factor of the first}. For 2x³ + ... + 3: ±1, ±3, ±{1/2}, ±{3/2}.

Start with 1: just add all the coefficients. If the sum is 0, x − 1 is a factor. For −1 change the signs of the odd powers first.

## Synthetic division, the shorthand

Only the coefficients, only for x − a.

| 3 | 1 | −2 | −5 | 8 |
| | | 3 | 3 | −6 |
| | 1 | 1 | −2 | **2** |

Bring down 1. Times 3 is 3, add: 1. Times 3 is 3, add: −2. Times 3 is −6, add: 2. The last one is the remainder. Same result as above in three lines.

## Sum and difference of cubes

- a³ − b³ = (a − b)(a² + ab + b²)
- a³ + b³ = (a + b)(a² − ab + b²)

8x³ − 27 = (2x − 3)(4x² + 6x + 9). The bracket with three terms can't be factored any further. You can prove both by multiplying out: the middle terms cancel in pairs.

## Two unknowns

::: Find a and b
? P(x) = x³ + ax² + bx − 6 has the factor x − 1, and divided by x + 1 it leaves −8.
P(1) = 0: 1 + a + b − 6 = 0, so a + b = 5
P(−1) = −8: −1 + a − b − 6 = −8, so a − b = −1
= a = 2, b = 3
:::

Each piece of information is one equation.

## Now solve inequalities, too

(x + 1)(x − 2)(x − 3) > 0. The zeros −1, 2, 3 cut the number line into four parts. Test one number in each: −2 gives minus, 0 plus, 2.5 minus, 4 plus. So −1 < x < 2 or x > 3. MHF4U always asks for that sooner or later.

## Work it backward

Invent a cubic with nice zeros: (x + 2)(x − 1)(x − 4) = x³ − 3x² − 6x + 8. Give only the long form to a friend and stop the time. How many tries did they need until P(a) = 0? Then find one with a *double* zero. What's special about the second division?

## For the course

In MHF4U: "Factor polynomial expressions in one variable, of degree no higher than four, by selecting and applying strategies." So the answer to "What do I do first?" is: common factor → grouping (x³ + 2x² − 9x − 18!) → cubes → factor theorem. In this order it's the least work.

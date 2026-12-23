## You learned this in fourth grade

Divide 675 by 5. How often does 5 go into 6? Write 1, subtract, bring down. Polynomials are divided with exactly the same steps, only with x in place of the tens and hundreds.

::: The four steps, again and again
? Divide 2x^2 + 7x − 9 by x + 5.
**Divide**: 2x^2 ÷ x = 2x.
**Multiply**: 2x(x + 5) = 2x^2 + 10x.
**Subtract**: (2x^2 + 7x) − (2x^2 + 10x) = −3x.
**Bring down** −9, and start again with −3x − 9.
−3x ÷ x = −3. Multiply: −3x − 15. Subtract: −9 − (−15) = 6.
= 2x − 3, remainder 6
:::

You only ever divide by the **first** term, x. The 5 gets its turn when you multiply.

Most mistakes happen while subtracting. Put the lower line in parentheses, or change all its signs and add. −9 − (−15) is 6, not −24.

The check is the same as with numbers: (x + 5)(2x − 3) + 6 = 2x^2 + 7x − 15 + 6 = 2x^2 + 7x − 9.

## The same thing without x

In long division you write the x again and again, although only the numbers change. **Synthetic division** leaves it out.

::: The short way
? Divide 3x^3 − 5x + 14 by x + 2.
There is no x^2. So the numbers are 3, 0, −5, 14.
x + 2 = 0 for x = −2, so −2 goes in the box.
Bring down 3. Then: multiply by −2, add to the next number.

3 × (−2) = −6, and 0 − 6 = −6.
−6 × (−2) = 12, and −5 + 12 = 7.
7 × (−2) = −14, and 14 − 14 = 0.
= 3x^2 − 6x + 7, remainder 0
:::

Written down, it takes three lines.

| −2 | 3 | 0 | −5 | 14 |
| | | −6 | 12 | −14 |
| | 3 | −6 | 7 | **0** |

The last number is the remainder. The others are the answer, one power lower than at the beginning: x^3 divided by x begins with x^2.

Three things to remember:

- For every missing power, write a **0**. Otherwise all columns move.
- In the box stands the number that makes the divisor **zero**, so the opposite sign.
- Here you **add**. In long division you subtract. The changed sign in the box has already done the work.

It only works for divisors like x − 4 or x + 2. For x^2 + 1 you need the long way.

## A shortcut that looks like magic

What is the remainder when x^(50) − 3x + 5 is divided by x − 1? Nobody wants to divide that. But write it like this:

polynomial = (x − 1) × (something) + remainder

Now put in x = 1. The parentheses become 0, so the "something" does not matter at all. What is left is the remainder. So the remainder is 1 − 3 + 5 = 3. That is the **Remainder Theorem**: dividing by x − a leaves P(a).

::: Two ways to one number
? Find P(4) for P(x) = 2x^3 − 7x^2 − 3x + 5.
Directly: 128 − 112 − 12 + 5 = 9.
Synthetic with 4: 2, 1, 1, 9.
= 9 both times
:::

For ugly numbers, synthetic division is often the faster way to find P(a), because you never have to calculate a high power.

## Remainder 0 is the jackpot

If the remainder is 0, the divisor fits exactly. Then it is a **factor**, just as 5 is a factor of 675. And the number in the box is a zero of the polynomial. These three sentences say the same thing:

- P(3) = 0
- x − 3 is a factor of P(x)
- The graph meets the x-axis at 3.

::: Find a missing number
? x − 2 is a factor of x^3 + kx^2 − 4x − 12. Find k.
Then P(2) = 0: 8 + 4k − 8 − 12 = 0.
4k = 12.
= k = 3
:::

## Break it down completely

::: One zero opens the door
? Factor x^3 − 3x^2 − 10x + 24, if 2 is a zero.
Divide by x − 2: the numbers are 1, −1, −12, and the remainder is 0.
x^2 − x − 12 = (x − 4)(x + 3).
= (x − 2)(x − 4)(x + 3)
:::

You will do this constantly: a cubic is too hard, you divide out one factor, and an easy quadratic is left.

## A box again

A box has a volume of x^3 + 9x^2 + 26x + 24 and a height of x + 2. How large is its base? Volume divided by height: the synthetic division with −2 gives 1, 7, 12, and remainder 0. So the base is x^2 + 7x + 12 = (x + 3)(x + 4). The three edges are x + 2, x + 3, and x + 4. For x = 1, it is a box of 3 by 4 by 5, and its volume should be 60. In the first formula: 1 + 9 + 26 + 24 = 60. One small number, and the whole calculation is checked.

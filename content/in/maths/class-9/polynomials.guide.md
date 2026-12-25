## A factory of numbers

p(x) = x^2 − 5x + 6 is a machine. Put in 0 and 6 comes out. Put in 1 and 2 comes out. Put in 2 and you get 0. An input that gives 0 is called a **zero** of the polynomial. Zeroes are precious, because each of them hands you a factor.

!fn -1 6 -2 8 1 2 x^2-5*x+6 A,2,0 B,3,0 | The curve meets the x-axis at the zeroes 2 and 3.

Do not confuse two things: the *zero of p(x)* is an x-value, here 2 or 3. The *zero polynomial* is the constant 0.

## First, is it a polynomial?

Only whole-number powers of x are allowed.

| Expression | Polynomial? | Why |
| 4x^3 − √2x + 1 | yes | √2 is only a coefficient |
| √x + 3 | no | the power is one half |
| x + {1/x} | no | the power is −1 |
| 7 | yes | degree 0 |

## Why the Factor Theorem works

Divide p(x) by x − a. You get a quotient q(x) and a remainder r that is just a number:

p(x) = (x − a) × q(x) + r

This is true for every x, so also for x = a. Then the bracket is 0 and p(a) = r. The remainder is simply p(a)! If p(a) = 0, nothing is left over, and x − a is a factor. If x − a is a factor, then r = 0 and p(a) = 0. That is the proof in both directions.

::: Is x + 2 a factor?
? p(x) = x^3 − x^2 − 14x + 24
x + 2 = x − (−2), so test −2
p(−2) = −8 − 4 + 28 + 24 = 40
= No. The remainder is 40.
:::

::: Now test x − 2
? the same p(x)
p(2) = 8 − 4 − 28 + 24 = 0
= Yes, x − 2 is a factor
:::

To finish, divide: x^3 − x^2 − 14x + 24 = (x − 2)(x^2 + x − 12) = (x − 2)(x + 4)(x − 3).

Which numbers should you test? Only divisors of the constant term, here ±1, ±2, ±3, ±4 and so on up to ±24. Begin with the small ones.

## Splitting the middle term

For 6x^2 + 17x + 5 multiply the ends: 6 × 5 = 30. Find two numbers with product 30 and sum 17. List the pairs in order, so that you miss none: 1 and 30, 2 and 15. Stop: 2 + 15 = 17.

::: Group in pairs
? 6x^2 + 17x + 5
= 6x^2 + 15x + 2x + 5
= 3x(2x + 5) + 1(2x + 5)
= (3x + 1)(2x + 5)
:::

If the product is negative, the two numbers have different signs. For x^2 − 3x − 10 you need product −10 and sum −3: −5 and 2.

Always multiply back at the end. It takes twenty seconds and it finds every sign error.

## The identity with three letters

x^3 + y^3 + z^3 − 3xyz = (x + y + z)(x^2 + y^2 + z^2 − xy − yz − zx)

It looks frightening, but it has one very friendly case: if x + y + z = 0, the right side is 0, so x^3 + y^3 + z^3 = 3xyz.

::: Without any cubes
? (−12)^3 + 7^3 + 5^3
−12 + 7 + 5 = 0
3 × (−12) × 7 × 5 = −1260
= −1,260
:::

Whenever you see three cubes, add the three numbers first.

## Mistakes the examiner sees

- Degree 4 for a polynomial with four terms. The degree is the highest power.
- p(2) tested for the factor x + 2. The sign turns round.
- Writing x^3 + y^3 for (x + y)^3. The middle part 3xy(x + y) is missing.
- Losing the 1 in the grouping step: 3x(2x + 5) + (2x + 5) becomes 3x(2x + 5) and the rest vanishes.

## One question to explain aloud

Close the book and explain to someone why the remainder on division by x − 5 is p(5). If you can do it without writing the theorem down, you will not have to learn it by heart.

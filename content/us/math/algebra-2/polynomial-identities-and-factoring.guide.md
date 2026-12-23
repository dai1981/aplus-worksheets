## An identity is true for every number

x + 3 = 5 is true for one number. But (x + 3)^2 = x^2 + 6x + 9 is true for **all** of them. Such a sentence is called an identity. It is a tool: you may replace one side with the other whenever you like.

To prove an identity, multiply one side out until it looks like the other one. To disprove it, one number is enough. Is (a + b)^3 = a^3 + b^3? Take 1 and 1: 8 on the left, 2 on the right. No.

## Cubes: the sum works, too

You know a^2 − b^2 = (a − b)(a + b), and you know that a^2 + b^2 cannot be factored with real numbers. With cubes, **both** can be factored.

a^3 + b^3 = (a + b)(a^2 − ab + b^2)

a^3 − b^3 = (a − b)(a^2 + ab + b^2)

For the signs there is a word: **SOAP**. **S**ame sign as in the problem, **O**pposite sign, **A**lways **P**ositive.

!mul a^2 -ab b^2 / a b / a^3 -a^2b ab^2 a^2b -ab^2 b^3 | Why it works: −a^2b and a^2b cancel, and so do ab^2 and −ab^2. Only the two cubes are left.

::: First find a and b
? Factor 64x^3 − 125.
64x^3 = (4x)^3, so a = 4x. 125 = 5^3, so b = 5.
a^2 = 16x^2, ab = 20x, b^2 = 25.
= (4x − 5)(16x^2 + 20x + 25)
:::

Write a and b down before you use the formula. Then nobody forgets to square the 4. And the middle term is ab, **not** 2ab. The second factor looks like a perfect square, but it is not. Do not try to factor it any further.

Learn the small cubes: 1, 8, 27, 64, 125, 216, 343, 512, 729, 1,000.

## Four terms: make two pairs

::: Grouping
? Factor 3x^3 + 12x^2 − 5x − 20.
First pair: 3x^2(x + 4).
Second pair: −5(x + 4).
The same parentheses appear twice, so take them out.
= (x + 4)(3x^2 − 5)
:::

Did the parentheses come out different? Then try another order, or check the sign: from −5x − 20 you must take out **−5**, not 5.

Sometimes you are not finished. x^3 + 2x^2 − 9x − 18 becomes (x + 2)(x^2 − 9), and x^2 − 9 can still be split into (x − 3)(x + 3).

## A quadratic in disguise

x^4 − 13x^2 + 36 has a pattern: the first power is twice the middle one. Call x^2 for a moment u.

::: Put on glasses
? Factor x^4 − 13x^2 + 36 completely.
With u: u^2 − 13u + 36 = (u − 4)(u − 9).
Back to x: (x^2 − 4)(x^2 − 9).
Both are differences of squares.
= (x − 2)(x + 2)(x − 3)(x + 3)
:::

The most common mistake is to stop with u. The question was about x.

## In which order should I look?

1. Can I take something out of **all** terms? Always first.
2. Two terms: squares? cubes?
3. Three terms: a normal quadratic, or one in disguise?
4. Four terms: grouping.
5. Look at every factor again. Is there more?

::: All in one
? Factor 2x^5 − 32x completely.
Common factor: 2x(x^4 − 16).
Difference of squares: 2x(x^2 − 4)(x^2 + 4).
And again.
= 2x(x − 2)(x + 2)(x^2 + 4)
:::

x^2 + 4 stays as it is, because a sum of squares has no real factors.

## Pascal's triangle

What is (a + b)^4? You could multiply four times. Or you look at the triangle in which each number is the sum of the two above it.

| Power | Numbers |
| 2 | 1  2  1 |
| 3 | 1  3  3  1 |
| 4 | 1  4  6  4  1 |
| 5 | 1  5  10  10  5  1 |

The powers of a go down from 4 to 0, and the powers of b go up from 0 to 4. In each term, the exponents add up to 4.

::: With numbers in it
? Expand (2x − 3)^3.
Numbers: 1, 3, 3, 1. Here a = 2x and b = −3.
1 × 8x^3 + 3 × 4x^2 × (−3) + 3 × 2x × 9 + 1 × (−27).
= 8x^3 − 36x^2 + 54x − 27
:::

Keep 2x in parentheses, so that the 2 is raised to the power as well. If b is negative, the signs alternate.

## Solving means factoring

::: Everything to one side
? Solve x^3 = 7x^2 − 10x.
x^3 − 7x^2 + 10x = 0.
x(x − 2)(x − 5) = 0.
= 0, 2, and 5
:::

Never divide by x at the beginning. You would lose the solution 0 without noticing it. A polynomial of degree 3 may have three solutions, so if you find only two, ask where the third one is.

## A trick for mental math

Identities are useful even without x. 47 × 53 is (50 − 3)(50 + 3), so 2,500 − 9 = 2,491. And 102^2 = 10,000 + 400 + 4 = 10,404. And with (x^2 − y^2)^2 + (2xy)^2 = (x^2 + y^2)^2 you can invent as many right triangles as you want: x = 4 and y = 1 give 15, 8, and 17.

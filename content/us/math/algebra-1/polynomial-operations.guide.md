## A polynomial is a number with x instead of 10

Look at 342. It means 3 · 100 + 4 · 10 + 2. Now write x in the place of 10: 3x^2 + 4x + 2. The number has become a polynomial.

This is more than a nice picture. You add 342 and 516 place by place: hundreds with hundreds, tens with tens. With polynomials you do exactly the same: x^2-terms with x^2-terms, x-terms with x-terms.

| | x^2 | x | number |
| first | 3 | 4 | 2 |
| second | 5 | 1 | 6 |
| sum | 8 | 5 | 8 |

So (3x^2 + 4x + 2) + (5x^2 + x + 6) = 8x^2 + 5x + 8. It is even easier than with numbers, because you never carry.

If a power is missing, leave its place empty or write a 0. x^3 − 5 is 1, 0, 0, −5.

## Subtracting: change every sign, then add

::: Three signs change
? (2x^2 − 7x + 1) − (5x^2 − 3x + 4)
Rewrite with all the signs changed: 2x^2 − 7x + 1 − 5x^2 + 3x − 4.
x^2: 2 − 5 = −3. x: −7 + 3 = −4. Numbers: 1 − 4 = −3.
= −3x^2 − 4x − 3
:::

Do the rewriting as a separate line. People who change the signs in their head almost always forget the last one.

Test with x = 1: the first parenthesis is −4, the second is 6, and −4 − 6 = −10. The answer gives −3 − 4 − 3 = −10. Putting in x = 1 only means adding up the coefficients, so this check takes five seconds.

## Multiplying: a grid forgets nothing

FOIL works for two terms times two terms, and for nothing else. The grid works for everything.

!mul 2x^2 -3x 4 / x 5 / 2x^3 -3x^2 4x 10x^2 -15x 20 | (x + 5)(2x² − 3x + 4): two rows, three columns, six products.

Now collect the like terms: −3x^2 + 10x^2 = 7x^2, and 4x − 15x = −11x. The result is 2x^3 + 7x^2 − 11x + 20.

Before you collect, count. Two terms times three terms must give 2 × 3 = 6 products. If you have only five, one is missing.

::: A single term in front
? Multiply −3x^2(4x^3 − x + 2).
Numbers with numbers, powers with powers: −12x^5, then +3x^3, then −6x^2.
= −12x^5 + 3x^3 − 6x^2
:::

Watch the two different rules for exponents. When you **add** terms, the exponent stays: 3x^2 + 4x^2 = 7x^2. When you **multiply**, exponents are added: 3x^2 · 4x^2 = 12x^4.

## The square that everybody gets wrong

(x + 6)^2 is not x^2 + 36. Draw it, and you never write that again.

!mul x 6 / x 6 / x^2 6x 6x 36 | A square with the side x + 6. The two strips of 6x are what people forget.

So (x + 6)^2 = x^2 + 12x + 36. The middle term is **twice** the product of the two parts.

| Expression | First squared | Twice the product | Last squared |
| (x − 9)^2 | x^2 | −18x | +81 |
| (2x + 5)^2 | 4x^2 | +20x | +25 |
| (3x − 4)^2 | 9x^2 | −24x | +16 |

The last number is always positive, because a square is never negative.

## The pair that loses its middle

(x + 7)(x − 7): the outer and inner products are −7x and +7x. They cancel, and x^2 − 49 is left. This gives you a trick for mental math.

::: Faster than a calculator
? What is 52 × 48?
52 = 50 + 2 and 48 = 50 − 2.
50 × 50 − 2 × 2 = 2,500 − 4.
= 2,496
:::

## Names, so that you understand the question

| Polynomial | Degree | Leading coefficient | Name |
| 8 | 0 | 8 | constant |
| 5 − 2x | 1 | −2 | linear binomial |
| x^2 − 3x + 1 | 2 | 1 | quadratic trinomial |
| 4x − 6x^3 | 3 | −6 | cubic binomial |

In the second and fourth rows the largest power is not written first. Sort before you answer. The leading coefficient is the number in front of the **highest** power, wherever it stands.

When you multiply two polynomials, their degrees are added. So the degree of (x^3 + 1)(x^2 − 4) is 5, and you know it without multiplying. The constant term is just as quick: 1 × (−4) = −4.

## A frame around a picture

::: Area minus area
? A photo is x inches wide and x + 2 inches high. A frame adds 3 inches on every side. What is the area of the frame alone?
Outside: width x + 6, height x + 8. Area: x^2 + 14x + 48.
Photo: x(x + 2) = x^2 + 2x.
Subtract: x^2 + 14x + 48 − x^2 − 2x.
= 12x + 48
:::

The frame is on **both** sides, so 3 inches become 6. Try it with a real photo, x = 4. Outside is 10 by 12, which is 120. The photo is 4 by 6, which is 24. The frame has 96 square inches, and 12 × 4 + 48 = 96.

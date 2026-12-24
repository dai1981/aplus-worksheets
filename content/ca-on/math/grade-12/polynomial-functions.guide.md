## Look at the ends first

y = x³ − 4x² + x + 6. What does it look like? Go far out, to x = 1000. x³ is a billion there, 4x² only 4 million. Out there only the **leading term** counts. Everything else is noise.

| Degree | Leading coefficient | Left end | Right end |
| even | positive | up | up |
| even | negative | down | down |
| odd | positive | down | up |
| odd | negative | up | down |

Even degree: like a parabola, both arms the same way. Odd degree: like a line, one up and one down. In Ontario you'll often read "from quadrant 3 to quadrant 1."

## What happens in the middle

A polynomial of degree n has *at most* n zeros and *at most* n − 1 turning points. Degree 3: up to 3 zeros, up to 2 turns. An odd one must cross the axis at least once, because it has to get from below to above.

## Cross or bounce?

!fn -4 4 -20 20 1 5 (x+2)*(x-1)^2 .,-2,0 .,1,0 | y = (x + 2)(x − 1)². At −2 it goes straight through, at 1 it only touches the axis.

| Factor | Multiplicity | At the zero |
| (x − a) | 1 | crosses |
| (x − a)² | 2 | touches and turns back |
| (x − a)³ | 3 | crosses, but flattens out |

Why? (x − 1)² is never negative, so it can't change the sign there.

::: Sketch without a table
? f(x) = −x(x − 3)²(x + 2)
Leading term: −x⁴, both ends down
Zeros: 0 and −2 cross, 3 bounces
y-intercept: 0
= up from below at −2, down through 0, touches at 3 from below, down again
:::

Check one number in between: f(1) = −1 × 4 × 3 = −12. Below the axis, as expected.

## From the zeros to the equation

::: One more point
? Zeros at −1 and 2 (double), and it goes through (0, 8).
f(x) = k(x + 1)(x − 2)²
8 = k × 1 × 4, so k = 2
= f(x) = 2(x + 1)(x − 2)²
:::

Without the extra point there's a whole **family** of functions. They all share the zeros but have different k's. That's why "find *the* polynomial" always needs one more fact.

## Finite differences

A table with equal steps in x: subtract neighbours, then subtract again... If the *third* differences are constant, it's a cubic. And the constant is a × 3! for steps of 1. If the third differences are 12, a = 12 ÷ 6 = 2. For a quartic it's 4! = 24.

## Even and odd functions

Careful with the words! An even *degree* isn't an even *function*. x⁴ + x has degree 4, but no symmetry. A function is even if f(−x) = f(x): only even exponents. It's odd if f(−x) = −f(x): only odd ones, and no constant.

## The box

Cut squares of side x from the corners of a 20 cm by 30 cm sheet, fold up the sides. V = x(20 − 2x)(30 − 2x). Zeros at 0, 10 and 15. Which of them make sense? Between 0 and 10 there's a hill. Its top is somewhere near x = 3.9. Really build it, with x = 2, 4 and 6, and measure with rice. In MCV4U you'll calculate the top exactly.

## For the course

MHF4U wants "key features of the graphs of polynomial functions": degree, end behaviour, zeros, turning points, symmetry, families, transformations a·f(k(x − d)) + c. The Rational Root Theorem in the questions is a tool for the next unit. Before you calculate anything, make a sketch with just four things: ends, zeros, multiplicity, y-intercept.

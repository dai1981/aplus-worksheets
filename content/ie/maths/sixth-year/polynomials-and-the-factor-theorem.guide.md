## Read my mind

Ask a friend to write down a secret polynomial. The only rule: every coefficient is a whole number from 0 to 9. Now ask for **one** thing: its value when x = 10.

“3,204.”

“Then your polynomial is 3x^3 + 2x^2 + 4.”

It looks like magic, and it is only place value. 3,204 *is* 3 × 10^3 + 2 × 10^2 + 0 × 10 + 4. Our number system is one long polynomial with x = 10. That is why the long division you learned in 5th Class works for polynomials too, step for step.

## Divide as you always did

::: Long division
? Divide x^3 − 4x^2 + x + 6 by x − 2.
x into x^3 goes x^2 times. Multiply back: x^3 − 2x^2. Subtract: −2x^2 + x
x into −2x^2 goes −2x times. Multiply back: −2x^2 + 4x. Subtract: −3x + 6
x into −3x goes −3 times. Multiply back: −3x + 6. Subtract: nothing is left.
= x^2 − 2x − 3
:::

Two warnings. If a power is missing, write it with a 0, as you need the 0 in 3,204. And when you subtract, **both** signs change.

## A remainder without dividing

17 divided by 5 is 3, remainder 2. In other words, 17 is 5 × 3 plus 2. Do the same with a polynomial:

f(x) = (x − k) × (something) + R

Now put in x = k. The bracket is 0, whatever the something is. So **f(k) = R**. That is the whole proof of the remainder theorem. And if f(k) = 0, there is no remainder, so x − k is a factor. That is the factor theorem.

It works in both directions, and examiners ask for both.

- x = k is a root, so x − k is a factor.
- x − k is a factor, so x = k is a root.

Mind the sign. The factor x + 3 belongs to the root −3.

## A cubic from start to finish

If a cubic with leading coefficient 1 has a whole-number root, that root must divide the constant term. For x^3 − 4x^2 + x + 6 the only candidates are ±1, ±2, ±3 and ±6.

::: Solve the cubic
? Solve x^3 − 4x^2 + x + 6 = 0.
f(1) = 4, no. f(2) = 8 − 16 + 2 + 6 = 0, yes. So x − 2 is a factor.
Divide, as above: x^2 − 2x − 3
Factorise: (x − 3)(x + 1)
= x = −1, 2 or 3
:::

!fn -2 4 -6 8 1 2 x^3-4*x^2+x+6 A,-1,0 B,2,0 C,3,0 | Three roots, three crossings

At the end look at the constant: the three roots multiplied together give −6, the constant with its sign changed. That is always true for a cubic that starts with x^3.

## Letters to find

::: Two conditions, two equations
? x − 1 and x + 2 are factors of x^3 + ax^2 + bx − 6. Find a, b and the third factor.
f(1) = 0: a + b = 5
f(−2) = 0: 4a − 2b = 14, so 2a − b = 7
Add: 3a = 12
The constants must multiply to −6: −1 × 2 × 3
= a = 4, b = 1, and the third factor is x + 3
:::

## What the graph gives away

| In the formula | On the graph |
| a single factor (x − k) | crosses the axis at k |
| a square (x − k)^2 | only touches at k |
| the constant term | where it crosses the y-axis |
| a positive x^3 in front | from bottom left to top right |

A cubic can have one, two or three different real roots, but never none: it starts far below the axis and ends far above it, or the other way round, and it cannot get across without crossing.

Where are the missing roots if there is only one? They are complex numbers. If the coefficients are real, complex roots come in pairs, such as 2 + 3i and 2 − 3i. So a cubic can have two of them, or none, but not exactly one.

Cubics and the factor theorem are on the Higher Level course. The roots you have to find always include a whole number, so a table of values from the calculator finds it in seconds. Show f(k) = 0 in writing all the same.

## Check yourself

1. Find the remainder when x^3 − 5x + 1 is divided by x + 2.
2. A cubic x^3 + … has roots 1, 4 and −2. What is its constant term?
3. Your friend’s value at x = 10 is 50,071. What is the polynomial?

*Answers: 1. f(−2) = −8 + 10 + 1, which is 3. 2. 8. 3. 5x^4 + 7x + 1.*

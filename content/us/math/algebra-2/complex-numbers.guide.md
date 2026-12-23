## A number that people did not want

Which number squared gives −9? Not 3, because 3 × 3 = 9. Not −3 either, because minus times minus is plus. For a long time the answer was simply "there is none".

The same thing had happened before. What is 3 − 5? Small children say, "You can't." Then negative numbers are invented, and you can. In exactly the same way, mathematicians added one new number, i, with a single rule:

i^2 = −1

The name "imaginary" was meant as an insult, and it stuck. But engineers use these numbers every day to describe electric current, and nobody there thinks that they are less real than −5.

## Take out the i first

::: Before anything else
? Simplify √−72.
√−72 = √−1 × √72 = i√72.
72 = 36 × 2, so √72 = 6√2.
= 6i√2
:::

Why must the i come out **first**? Look at √−4 × √−9. If you multiply under the root, you get √36 = 6. But 2i × 3i = 6i^2 = −6. Only the second result is right. The rule √a × √b = √(ab) is not made for two negative numbers.

## A clock with four hours

i, −1, −i, 1, and then it starts again. So for a large power, only the remainder after dividing by 4 is interesting.

| Remainder | 0 | 1 | 2 | 3 |
| Value | 1 | i | −1 | −i |

::: A large power
? Simplify i^(59).
59 = 4 × 14 + 3. Fourteen full rounds change nothing, and 3 is left.
= −i
:::

A shortcut: look only at the last two digits of the exponent. For i^(1,234), take 34. The remainder of 34 is 2, so the result is −1. It works because 100 is divisible by 4.

## Calculate as with x, with one extra step

Treat i like a letter. Combine like terms, use FOIL. At the end, replace each i^2 with −1.

!mul 5 -2i / 3 4i / 15 -6i 20i -8i^2 | (3 + 4i)(5 − 2i). The last box, −8i^2, becomes +8.

::: From the boxes to the answer
? Multiply (3 + 4i)(5 − 2i).
15 − 6i + 20i − 8i^2.
−8 × (−1) = +8.
= 23 + 14i
:::

With subtraction, watch the parentheses: (6 − 5i) − (2 − 8i) = 6 − 5i − 2 + 8i = 4 + 3i.

The answer is always a real part and an imaginary part. They stay apart, like apples and oranges.

## The conjugate makes i disappear

Multiply 4 + 3i by its twin 4 − 3i. The middle parts cancel: 16 − 9i^2 = 16 + 9 = 25. The result is a plain real number. With a + bi, it is always a^2 + b^2.

That is exactly what we need for division. We cannot divide by 4 + 3i, but we can divide by 25.

::: Divide
? Simplify (11 + 2i) ÷ (4 + 3i).
Top and bottom times (4 − 3i).
Top: 44 − 33i + 8i − 6i^2 = 50 − 25i. Bottom: 25.
= 2 − i
:::

Check by multiplying: (2 − i)(4 + 3i) = 8 + 6i − 4i − 3i^2 = 11 + 2i. This check is always possible, and it is worth it, because division has so many steps.

Change only the sign of the **imaginary** part. The conjugate of −5 + 2i is −5 − 2i, not 5 − 2i.

## A map for complex numbers

You can draw 3 + 4i as a point: 3 to the right and 4 up. The horizontal axis is for the real part, the vertical axis for the imaginary part.

!geo O=0,0 -A=3,0 Z=3,4 -X=4.5,0 -Y=0,4.6 OX> OY> OA:3 AZ:4i OZ:5 <OAZ | 3 + 4i as a point. Its distance to zero is 5.

The **absolute value** is the distance from zero. By the Pythagorean theorem, \|3 + 4i\| = √(9 + 16) = 5. There is no i in it, because a distance is an ordinary number.

On this map, the conjugate is the mirror image below the axis. And what happens if you multiply by i? (3 + 4i) × i = −4 + 3i. The point has made a quarter turn to the left. Now the clock with four hours makes sense, too: four quarter turns, and you are back.

## Quadratics that never touch the axis

::: No real solution, but two complex ones
? Solve x^2 − 6x + 34 = 0.
Complete the square: (x − 3)^2 = −25.
x − 3 = ±5i.
= 3 + 5i and 3 − 5i
:::

Such solutions always come as a pair of conjugates, because of the ±. So if somebody tells you that a quadratic with real numbers has the solution 2 − 7i, you know the other one immediately: 2 + 7i.

In the graph, the parabola y = x^2 − 6x + 34 floats above the x-axis. Its vertex is at (3, 25). Do you find these numbers again in the solutions? The 3 is the real part, and 5 is the root of 25. The imaginary part tells you how high it floats.

## Two quick checks

- Is there still an i^2 in your answer? Then you are not finished.
- Is there an i in the denominator? Then multiply by the conjugate.

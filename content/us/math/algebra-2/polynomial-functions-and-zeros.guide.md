## Two questions tell you almost everything

A polynomial like y = 0.5(x + 2)(x − 1)(x − 3) looks complicated. But to sketch it, you only need to know two things:

1. What happens far outside, at the left and right end?
2. Where does it meet the x-axis, and does it cross there or only touch?

What happens in between follows almost by itself, because the curve has no gaps and no corners.

## Far outside, only one term counts

Take y = x^3 − 50x^2. For x = 10, the second term is much stronger: 1,000 − 5,000. For x = 1,000, it is hopeless: 1,000,000,000 against 50,000,000. Far enough outside, the term with the **highest power** always wins. So look at it alone.

| Highest term | Left end | Right end | Think of |
| +x^2, +x^4, … | up | up | a cup |
| −x^2, −x^4, … | down | down | a hill |
| +x^3, +x^5, … | down | up | climbing a stair |
| −x^3, −x^5, … | up | down | going down |

::: Sort first
? How does y = 4x − 7x^5 + 2x^4 − 9 behave at the ends?
The highest power is x^5, not the first term.
Odd power, negative number in front.
= up on the left, down on the right
:::

If you forget the table, put in x = 1 and x = −1 into the leading term only. −7 × 1 = −7: down on the right. −7 × (−1) = 7: up on the left.

## Zeros and factors are the same thing

If a factor is zero, the whole product is zero. So (x − 3) gives the zero 3, and (x + 2) gives −2. The signs are opposite, as always.

!fn -4 5 -6 8 1 2 0.5*(x+2)*(x-1)*(x-3) -2,0 1,0 3,0 | Three factors, three zeros. Down on the left, up on the right.

What if a factor appears twice?

!fn -3 5 -4 10 1 2 0.5*(x+1)*(x-3)^2 -1,0 3,0 | y = 0.5(x + 1)(x − 3)^2 crosses at −1 and touches at 3.

Near x = 3, the factor (x − 3)^2 is never negative. So the sign of y cannot change there, and the curve must turn around. The number of times is called **multiplicity**.

- odd (1, 3, 5): it **crosses**. With 3 it crosses, but it flattens first.
- even (2, 4): it **touches** and turns.

::: Read a formula
? What does f(x) = −2x(x − 4)^2(x + 5) look like?
Zeros: 0 (crosses), 4 (touches), −5 (crosses).
Degree: 1 + 2 + 1 = 4, with −2 in front: down on both sides.
= Coming from below, it crosses at −5, goes above the axis, crosses again at 0, touches the axis from below at 4, and goes down.
:::

Follow the text with your finger. Every sentence is forced by the one before it.

## Building a polynomial

::: From the zeros
? A polynomial of degree 3 has the zeros −1, 2, and 5, and goes through (0, 20). Find it.
f(x) = a(x + 1)(x − 2)(x − 5).
Put in (0, 20): 20 = a × 1 × (−2) × (−5) = 10a.
= f(x) = 2(x + 1)(x − 2)(x − 5)
:::

Do not forget the a. There are infinitely many polynomials with the same zeros. They are just stretched or flipped.

If the numbers in the polynomial are real, complex zeros come in pairs. With 3 + i there is also 3 − i. Multiply these two factors first, and i disappears: x^2 − 6x + 10. (Sum of the zeros with a minus, 6, and their product, 9 + 1 = 10.)

## How many can there be?

- A polynomial of degree n has exactly **n zeros**, if you count complex ones and count double ones twice.
- It has at most **n − 1 turns**.

So a curve with 4 turns belongs to degree 5 or more. And a polynomial of odd degree has at least one real zero: one end is above the axis and the other one is below, so it must cross somewhere.

## Guess with a system

To find zeros of x^3 − 4x^2 − 7x + 10, you could try numbers for hours. The **Rational Root Theorem** gives you a short list: only factors of the last number divided by factors of the first one. Here these are ±1, ±2, ±5, ±10.

::: Try the list
? Find all zeros of f(x) = x^3 − 4x^2 − 7x + 10.
f(1) = 1 − 4 − 7 + 10 = 0. Lucky!
Divide by (x − 1): x^2 − 3x − 10 = (x − 5)(x + 2).
= 1, 5, and −2
:::

Always try 1 first. It only means adding the numbers in front, and it works surprisingly often in school problems. The list does not promise that one of its numbers is a zero. It only promises that no other **fraction or whole number** can be one.

## The box problem

From a sheet of 12 by 8 inches you cut a square of side x out of each corner and fold up a box. Its volume is V(x) = x(12 − 2x)(8 − 2x). The zeros are 0, 4, and 6. But a box only exists for x between 0 and 4, because at x = 4 nothing of the short side is left. Somewhere between the zeros 0 and 4, the volume must be largest. You find it from the graph: at about 1.6 inches. So the zeros do not only tell you where a function is zero. They fence in the part of the graph that makes sense.

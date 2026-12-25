## When no factors fit

x^2 + 6x − 4 = 0. Which two integers have the product −4 and the sum 6? None. Yet the parabola clearly cuts the x-axis. We need a method that never fails.

## Complete the square, literally

x^2 + 6x is a square of side x with a strip of 6 × x. Cut the strip in half lengthwise and put 3 × x on two sides.

!draw 340 200 ; r 80 24 110 110 #a9d3f0 0 ; r 190 24 44 110 #cfe8c9 0 ; r 80 134 110 44 #cfe8c9 0 ; r 190 134 44 44 #ffffff 0 ; t 135 84 "x²" 20 ; t 212 84 "3x" 17 ; t 135 162 "3x" 17 ; t 212 162 "9" 18 R ; t 135 16 "x" 16 ; t 212 16 "3" 16 ; t 66 84 "x" 16 ; t 66 162 "3" 16 | A corner of 3 × 3 = 9 is missing to the full square (x + 3)².

So x^2 + 6x = (x + 3)^2 − 9. The rule: **half of the coefficient, squared**.

::: Solve
? x^2 + 6x − 4 = 0
(x + 3)^2 − 9 − 4 = 0
(x + 3)^2 = 13
x + 3 = ±√13
= x = −3 + √13 = 0.61 or x = −3 − √13 = −6.61 (2 d.p.)
:::

::: Odd coefficient
? x^2 − 5x + 2 = 0
(x − {5/2})^2 − {25/4} + 2 = 0
(x − {5/2})^2 = {17/4}
x = {5 ± √17//2}
= 4.56 or 0.44 (2 d.p.)
:::

::: Coefficient in front
? Write 2x^2 − 12x + 7 in the form a(x − h)^2 + k.
2(x^2 − 6x) + 7
2[(x − 3)^2 − 9] + 7
= 2(x − 3)^2 − 11
:::

For an equation, simply divide everything by 2 first.

## The formula, made once and for all

Do with letters what you did with numbers. Start with ax^2 + bx + c = 0, a not 0.

::: Derivation
? Complete the square for a general quadratic.
Divide by a: x^2 + {b//a}x = −{c//a}
Half of {b//a} is {b//2a}. Add its square on both sides:
(x + {b//2a})^2 = {b^2//4a^2} − {c//a} = {b^2 − 4ac//4a^2}
Take the root: x + {b//2a} = ±{√(b^2 − 4ac)//2a}
= x = {−b ± √(b^2 − 4ac)//2a}
:::

Every quadratic equation in the world is now solved. You only fill in three numbers.

::: Use it
? 3x^2 − 5x − 1 = 0
a = 3, b = −5, c = −1
b^2 − 4ac = 25 + 12 = 37
x = {5 ± √37//6}
= 1.85 or −0.18 (2 d.p.)
:::

Write the substitution with **brackets**: (−5)^2 − 4(3)(−1). In exams this line gets a mark even if the calculator plays a trick on you.

## The number under the root

| b^2 − 4ac | Solutions | Parabola |
| positive | two | cuts the x-axis twice |
| 0 | one | touches it |
| negative | no real ones | misses it |

If it is a perfect square such as 49, the quadratic could have been factorised. If the calculator says "Error", check your signs first, and then believe it.

::: One solution
? For which k has x^2 + kx + 9 = 0 exactly one solution?
k^2 − 36 = 0
= k = 6 or k = −6
:::

## Choose your tool

| Equation | Best tool |
| x^2 − 7x + 12 = 0 | factorise |
| (x − 4)^2 = 11 | root directly |
| x^2 + 8x − 3 = 0 | complete the square |
| 2.3x^2 − 1.7x − 5 = 0 | formula |

If a question says "correct to 2 decimal places", it whispers: use the formula, the factors do not exist.

## Two facts for checking

The two solutions add up to −{b//a}, and their product is {c//a}. For 3x^2 − 5x − 1 = 0: 1.85 − 0.18 = 1.67 ≈ {5/3}. Correct.

## Common mistakes

1. −b with b = −5 written as −5
2. Only the root divided by 2a. The bar goes under **everything**.
3. (x + 3)^2 = 13 solved with +√13 only

## Check yourself

1. Write x^2 + 10x + 4 as (x + p)^2 + q.
2. Solve 2x^2 + 3x − 4 = 0 to 2 d.p.
3. How many solutions has 4x^2 − 4x + 1 = 0?
4. Show that x^2 − 6x + 10 is always positive.

*(1: (x + 5)^2 − 21. 2: 0.85, −2.35. 3: one, x = {1/2}. 4: (x − 3)^2 + 1 is at least 1)*

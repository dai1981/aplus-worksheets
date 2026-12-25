## A number that should not exist

In 1545 Cardano wanted two numbers with the sum 10 and the product 40. He found 5 + √(−15) and 5 − √(−15), called them "useless", and calculated with them all the same. The sum is 10. The product is 25 + 15 = 40. It works! Today no electrical engineer and no quantum physicist could live without these numbers.

Define **i** by i^2 = −1. A complex number is z = x + iy with the real part x = Re(z) and the imaginary part y = Im(z). Note that Im(3 − 5i) is −5, not −5i.

## Calculate as always

Treat i like a letter, and replace i^2 by −1.

::: Multiply
? (3 + 2i)(4 − 5i)
12 − 15i + 8i − 10i^2
= 22 − 7i
:::

The powers of i go round in a circle: i, −1, −i, 1, i, … For i^2027 divide by 4: remainder 3, so −i.

**Conjugate**: z* = x − iy. Then zz* = x^2 + y^2 = |z|^2, always real and never negative. This is the trick for division.

::: Divide
? {7 + 4i//2 − i}
Multiply the top and the bottom by 2 + i: {14 + 7i + 8i − 4//4 + 1}
= 2 + 3i
:::

## Equal in both parts

x + iy = a + ib means x = a **and** y = b. One complex equation gives two real ones.

::: Square root without a calculator
? Find the square roots of 5 − 12i.
(x + iy)^2 = x^2 − y^2 + 2xyi
x^2 − y^2 = 5 and 2xy = −12, y = −{6//x}
x^4 − 5x^2 − 36 = 0, (x^2 − 9)(x^2 + 4) = 0
x is real, so x = ±3
= 3 − 2i and −3 + 2i
:::

::: Equation with z and z*
? Solve z + 2z* = 9 + 4i.
x + iy + 2x − 2iy = 3x − iy
3x = 9, −y = 4
= z = 3 − 4i
:::

Whenever z and z* (or |z|) appear together, put in x + iy.

## Quadratics always have solutions

::: Negative discriminant
? z^2 − 6z + 25 = 0
z = {6 ± √(36 − 100)//2} = {6 ± 8i//2}
= 3 + 4i and 3 − 4i
:::

The two are conjugates. This is no accident.

## The conjugate root theorem

::: Proof
? P(z) is a polynomial with **real** coefficients and P(w) = 0. Show that P(w*) = 0.
(u + v)* = u* + v* and (uv)* = u*v*, so (w^n)* = (w*)^n
For real a: a* = a
P(w*) = (P(w))* = 0*
= 0, so w* is a root as well.
:::

So non-real roots come in pairs, and a cubic with real coefficients has at least one real root.

::: Cubic
? 2z^3 − 9z^2 + 14z − 5 = 0 has the root 2 + i. Find the others.
Real coefficients, so 2 − i is a root, too.
(z − 2 − i)(z − 2 + i) = z^2 − 4z + 5
2z^3 − 9z^2 + 14z − 5 = (z^2 − 4z + 5)(2z − 1)
= 2 − i and {1/2}
:::

The quadratic factor is z^2 − (sum)z + (product), sum = 2Re(w), product = |w|^2. Always write "since all coefficients are real". Without the reason you lose the mark. If the equation is z^2 + (1 − i)z + …, the theorem does **not** hold.

## The Argand diagram

!draw 340 220 ; - 20,130 324,130 K 2 ; - 130,212 130,10 K 2 ; > 130,130 220,70 B ; > 130,130 220,190 G ; > 130,130 70,34 O ; ~ 220,70 220,190 K 1.5 ; t 268 68 "z = 3 + 2i" 15 B ; t 270 200 "z* = 3 − 2i" 15 G ; t 44 26 "iz" 16 O ; t 312 150 "Re" 14 ; t 152 18 "Im" 14 | z* is the mirror image of z. Multiplying by i turns z by 90°.

- Adding: tip to tail, as with vectors
- z*: reflection in the real axis
- iz = −y + ix: a quarter turn anticlockwise
- |z| = √(x^2 + y^2): distance from 0. |z − w|: distance between z and w

## Common mistakes

1. √(−4) × √(−9) = √36 = 6. Right: 2i × 3i = −6.
2. (3 + 2i)^2 = 9 + 4 instead of 5 + 12i
3. The conjugate root theorem with complex coefficients

## Check yourself

1. {5//1 + 2i}
2. Find real a and b: (a + i)(2 − bi) = 8 − 6i
3. 1 + 3i is a root of z^3 + pz + 20 = 0 with p real. Find p and the other roots.
4. For which z is z^2 = z*z?

*(1: 1 − 2i. 2: 2a + b = 8 and ab = 8, so a = 2, b = 4. 3: 1 − 3i and −2; p = 6. 4: for all real z)*

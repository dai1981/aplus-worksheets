## A number for an equation without one

x² = −1 has no real solution, since every real square is zero or more. For centuries the answer was “then there is none”. Mahavira wrote in his *Ganitasarasangraha* around 850 that a negative quantity is not a square and so has no square root. In 1637 Descartes still called such roots imaginary. Class 11 takes the bold step: let there be a symbol **i** with i² = −1, keep all the old rules of algebra, and see whether anything breaks. Nothing does.

## Two parts that never mix

In z = a + ib the real part is a and the imaginary part is b, **without** the i. For z = 2 − 7i, Im z = −7.

Because the parts never mix, one complex equation is worth two real ones.

::: Two for the price of one
? 4x + i(3x − y) = 3 + i(−6)
Real parts: 4x = 3, so x = 3/4
Imaginary parts: 3x − y = −6
y = 9/4 + 6
= x = 3/4 and y = 33/4
:::

What is lost? Order. We do not say that 3 + i is greater than 2 + 5i. Only the sizes |z| can be compared.

## Powers of i on a four-hour clock

i, −1, −i, 1, and then again i. Divide the exponent by 4 and look only at the remainder.

!cycle i ; −1 ; −i ; 1 | Each step multiplies by i

::: A long sum
? Find i^9 + i^19
9 leaves remainder 1: i^9 = i
19 leaves remainder 3: i^19 = −i
= 0
:::

For a negative exponent add 4 until it is positive: i^(−39) = i^(−39 + 40) = i.

## Multiply like brackets, divide with a mirror

(3 − 7i)(2 + i): multiply out as usual, 6 + 3i − 14i − 7i². The last term is −7 × (−1) = +7. The answer is 13 − 11i. Every sign mistake in this chapter lives in that i².

For division, multiply top and bottom by the **conjugate** of the bottom. It works because (c + id)(c − id) = c² + d², and that is real.

::: Division
? (5 + √2 i) ÷ (1 − √2 i)
Multiply by 1 + √2 i above and below
Top: 5 + 5√2 i + √2 i + 2i² = 3 + 6√2 i
Bottom: 1 + 2 = 3
= 1 + 2√2 i
:::

The same trick gives the multiplicative inverse: z^(−1) = z̄/|z|². For z = 2 − 3i that is (2 + 3i)/13.

## The trap with √

√a × √b = √(ab) holds when at least one of a, b is not negative. With both negative it fails.

| Path | Work | Result |
| wrong | √−4 × √−9 taken as √36 | 6 |
| right | 2i × 3i, that is 6i² | −6 |

So the first thing to do with √−a is always to write it as √a · i. Then calculate.

## The Argand plane

Put a on the horizontal axis and b on the vertical one. Each complex number becomes a point, and old rules become pictures.

!fn -5 5 -5 5 1 1 c:3*t;4*t@0:1 ~c:3*t;-4*t@0:1 z,3,4 3,-4 -3,-4 -4,3 | z = 3 + 4i and, below it, its conjugate; the other two points are −z (a half turn) and iz (a quarter turn)

- |z| is the distance from O, by Pythagoras. |3 + 4i| = 5, not 7.
- z̄ is the reflection in the real axis.
- −z is the point on the opposite side of O.
- z₁ + z₂ is the fourth corner of a parallelogram.
- Multiplying by i turns the point by 90° anticlockwise: i(3 + 4i) = −4 + 3i.

The last line explains the clock above. Four quarter turns bring you home, so i⁴ = 1.

::: Modulus saves work
? Find |(1 + 2i)(3 + 4i)/(2 − i)|
|zw| = |z||w| and |z/w| = |z|/|w|
√5 × 5 ÷ √5
= 5
:::

No multiplying out was needed.

## Back to the quadratic

When D = b² − 4ac is negative, the formula you know still works; only √D is now √(−D) · i.

::: x² + 3x + 9 = 0
? D = 9 − 36
D = −27, so √D = 3√3 i
x = (−3 ± 3√3 i)/2
= Two roots, conjugates of each other
:::

With real a, b, c the roots always come as a conjugate pair, since they differ only in the sign before √D. You can check without squaring anything: the sum must be −b/a = −3 and the product c/a = 9. Here the product is (9 + 27)/4 = 9.

The 2026–27 CBSE curriculum tests the algebra of complex numbers and the Argand plane in the summative paper. Polar form and quadratics with complex roots are marked for formative assessment. JEE Main wants all of it.

## Where is it used?

Ask an electrician why the mains current and voltage are out of step in a fan motor. Engineers describe that with a complex number, the *impedance*; they write j instead of i, because i is already the current. You will meet it in Class 12 physics in the chapter on alternating current.

**A paper game for two.** One player names a point such as 2 + 5i, the other has to say its conjugate, its modulus and where multiplying by i sends it. Mark all the points on squared paper and join each to O. Three right answers win the point.

## Another way to give an address

"Go 3 east and 4 north" or "turn to 53° and go 5 straight on". Both lead to the same point. The first is z = 3 + 4i, the second is the **polar form**: distance r = |z| and angle θ = arg z.

**First, about your syllabus.** In the 2024 edition of the H2 Mathematics syllabus (9758), polar and exponential form are no longer included. There, the modulus, the argument and the Argand diagram of x + iy are enough. This unit is for students of H2 **Further** Mathematics (9649), for engineering at university, and for all who want to know why multiplying by i is a rotation.

## Modulus and argument

r = √(x^2 + y^2) and −π < θ ≤ π (the principal argument).

The calculator’s tan⁻¹({y//x}) knows only the right half-plane. Draw the point first!

| Quadrant | With α = tan⁻¹ ∣{y//x}∣ |
| 1 | θ = α |
| 2 | θ = π − α |
| 3 | θ = −(π − α) |
| 4 | θ = −α |

::: Third quadrant
? z = −√3 − i
r = √(3 + 1) = 2, α = {π/6}
Third quadrant: θ = −{5π/6}
= z = 2(cos(−{5π/6}) + i sin(−{5π/6}))
:::

## Why e has anything to do with it

Put iθ into the series of e^x, which you know from JC 1:

e^(iθ) = 1 + iθ − {θ^2//2!} − i{θ^3//3!} + {θ^4//4!} + …

Sort it: the terms without i are 1 − {θ^2//2!} + {θ^4//4!} − …, which is cos θ. The terms with i are θ − {θ^3//3!} + …, which is sin θ. So

**e^(iθ) = cos θ + i sin θ**

This is Euler’s formula. For θ = π it says e^(iπ) + 1 = 0, five famous numbers in a single line. (That one may sort the terms in this way needs a proof you will meet at university.)

## Multiplying means turning

::: Proof
? z₁ = r₁e^(iα), z₂ = r₂e^(iβ). What is z₁z₂?
Multiply out: r₁r₂[(cos α cos β − sin α sin β) + i(sin α cos β + cos α sin β)]
The addition formulae!
= r₁r₂ e^(i(α + β))
:::

Lengths are multiplied, angles **added**. Dividing: lengths divided, angles subtracted. Multiplying by i = e^(iπ/2) therefore turns by 90° and changes no length.

::: Quotient
? z = 6e^(i3π/4), w = 2e^(−iπ/2). Find {z//w}.
3e^(i(3π/4 + π/2)) = 3e^(i5π/4)
5π/4 is greater than π: subtract 2π
= 3e^(−i3π/4)
:::

At the end always bring the angle back into (−π, π].

## Powers

z^n = r^n e^(inθ). High powers become child’s play.

::: Without brackets
? (√3 + i)^9
√3 + i = 2e^(iπ/6)
2^9 e^(i9π/6) = 512e^(i3π/2)
= −512i
:::

Would you have liked to multiply out nine brackets?

::: Real or imaginary?
? For which positive integers n is (√3 + i)^n real?
Angle {nπ/6} must be a multiple of π.
= n = 6, 12, 18, …
:::

Real: sin(nθ) = 0. Purely imaginary: cos(nθ) = 0.

## Conjugate and reciprocal

z* = re^(−iθ) and {1//z} = {1//r}e^(−iθ). So for |z| = 1 they are equal. A handy identity on the unit circle:

z + {1//z} = 2 cos θ and z − {1//z} = 2i sin θ

::: Half-angle trick
? Show that 1 + e^(iθ) = 2 cos {θ//2} e^(iθ/2).
Take out the "middle" factor e^(iθ/2):
e^(iθ/2)(e^(−iθ/2) + e^(iθ/2))
= 2 cos {θ//2} e^(iθ/2)
:::

## Sets of points

Read the modulus as a distance and the argument as a direction.

- |z − 3i| = 2: circle around 3i with radius 2
- |z − 1| = |z + 3|: perpendicular bisector between 1 and −3, so Re(z) = −1
- arg(z − 2) = {π/4}: **half**-line from 2 at 45°, without the point 2 itself

::: Greatest distance
? |z − 3 − 4i| = 2. Find the greatest and least value of |z|.
Centre at the distance 5 from 0, radius 2
= 7 and 3
:::

A drawing solves such questions faster than any algebra.

## Common mistakes

1. Argument from the calculator, without looking at the quadrant
2. Angles multiplied for a product
3. −2e^(iθ) taken as polar form. r must be positive: 2e^(i(θ ± π))

## Check yourself

1. Write −1 + i in exponential form.
2. (1 − i)^8
3. Find the argument of {1 + i//√3 − i}.
4. Which is the smallest n for which (−1 + i)^n is a positive real number?

*(1: √2e^(i3π/4). 2: 16. 3: {π/4} + {π/6} = {5π/12}. 4: 8)*

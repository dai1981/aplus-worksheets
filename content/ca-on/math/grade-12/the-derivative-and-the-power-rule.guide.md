## See the pattern

By first principles you get:

| f(x) | x | x² | x³ | x⁴ |
| f′(x) | 1 | 2x | 3x² | 4x³ |

The exponent jumps to the front, and one less stays on top. That's the **power rule**: (xⁿ)′ = n x^(n − 1).

## Why it's true

Expand (x + h)ⁿ. It begins xⁿ + n x^(n − 1) h + ..., and all the other terms have h² or more in them. Why n? Because you multiply n brackets, and the one h can come from any of the n.

Now subtract xⁿ, divide by h: n x^(n − 1) + (terms that still have an h). Let h go to 0. The rest disappears. Proved, for n = 1, 2, 3 ... And it stays true for negative and fractional exponents.

## First rewrite, then differentiate

| Given | Written as a power | Derivative |
| {1//x²} | x^(−2) | −2x^(−3) |
| √x | x^({1/2}) | {1/2}x^(−{1/2}) = {1//2√x} |
| {5//x} | 5x^(−1) | −5x^(−2) |
| 7 | 7x⁰ | 0 |

Numbers in front stay. Sums go term by term. A constant alone vanishes, since a horizontal line has slope 0.

::: Term by term
? f(x) = 4x³ − 5x² + 7x − 9
= f′(x) = 12x² − 10x + 7
:::

::: Not a product rule yet
? f(x) = (x + 3)(2x − 1)
First expand: 2x² + 5x − 3
= f′(x) = 4x + 5
:::

## What f′ tells you

f(x) is the *height* at x. f′(x) is the *slope* at x. Mixing them up is the number one mistake.

::: A tangent line
? f(x) = x² − 4x + 1 at x = 3
Height: 9 − 12 + 1 = −2. Slope: 2 × 3 − 4 = 2.
y − (−2) = 2(x − 3)
= y = 2x − 8
:::

The **normal** stands perpendicular to it: slope −{1/2}.

::: Where is it flat?
? f(x) = x³ − 6x² + 9x
3x² − 12x + 9 = 3(x − 1)(x − 3) = 0
= at (1, 4) and (3, 0)
:::

!fn -0.5 4.5 -3 8 0.5 1 x^3-6*x^2+9*x 3*x^2-12*x+9 .,1,4 .,3,0 | Green f, orange f′. Where the green one turns, the orange one crosses the axis. Where green goes down, orange is negative.

- f′ > 0: f is going up.
- f′ < 0: f is going down.
- f′ = 0: a stop. A hill, a valley or a landing (as in x³ at 0).

## From position to speed to acceleration

s(t) is where you are, v(t) = s′(t) how fast you're going, a(t) = v′(t) how fast *that* changes. You differentiate twice: s″.

::: On a dirt bike
? s(t) = 2t³ − 9t² + 12t. When does it stand still?
v = 6t² − 18t + 12 = 6(t − 1)(t − 2)
= at t = 1 s and t = 2 s (in between it rolls backward)
:::

## Where there's no derivative

|x| has a corner at 0: slope −1 from the left, 1 from the right. No tangent, no derivative. A vertical tangent or a jump: none either. Differentiable means *smooth*.

## Draw it blind

Take a wavy line, drawn by a friend, without any formula. Draw the graph of its slope under it: zero where it's flat, high where it's steep, negative where it falls. Then do it the other way: your friend draws f′, you draw f. (You'll find there are many right answers. Which part can't you know?) Whoever can do this has understood derivatives.

## For the course

MCV4U wants you to *verify* the power rule, by first principles or with technology, and then use it. You get faster with every exercise, so don't stop writing "f′(x) =" in front. If only the numbers are there, neither you nor your teacher will know which function it was.


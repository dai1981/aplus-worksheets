## When there’s no formula

x³ − 2x − 5 = 0. No nice factor, no formula you know. But "2.0946" would be good enough for any engineer. So you *creep up* on the root. At A level you also have to say **why** it works, and **when it doesn’t**.

## Change of sign

::: Is there a root?
? Show that f(x) = x³ − 2x − 5 has a root between 2 and 3.
f(2) = −1 and f(3) = 16
The sign changes, and f is **continuous** in this interval.
= So there’s a root between 2 and 3
:::

Without the word "continuous" there’s no full mark. Because {1//x} also changes its sign between −1 and 1, and it has no root. It jumps.

| Trap | What happens |
| a jump (asymptote) | the sign changes, but there’s no root |
| a double root: the curve only touches | there’s a root, but no change of sign |
| two roots close together | the sign is the same at both ends, and you miss both |

::: To 3 decimal places
? Show that the root is 2.095, correct to 3 decimal places.
What would be rounded to 2.095? Everything from 2.0945 to 2.0955.
f(2.0945) = −0.0006 and f(2.0955) = 0.011
= A change of sign, so the root lies in between ∎
:::

Not f(2.094) and f(2.096)! That would be too wide.

## Rearrange and repeat

Write f(x) = 0 as x = g(x), and feed each answer in again. But there are many ways to rearrange, and not all of them work.

| g(x) | Start with 2 | |
| ∛(2x + 5) | 2.080, 2.092, 2.094, … | goes to the root |
| {x³ − 5//2} | 1.5, −0.81, −2.77, … | runs away |

It depends on how steep g is *near the root*. If |g′| < 1, each error becomes smaller. If |g′| > 1, it grows. For the first g it’s about 0.15: each step makes the error nearly seven times smaller.

In the exam you draw it with y = x and y = g(x): up to the curve, across to the line. If g rises, you get a **staircase**. If g falls, a **cobweb**.

## Newton–Raphson: slide down the tangent

At x₀ the curve is nearly a straight line, its tangent. So go to where the *tangent* cuts the axis.

::: Where the formula comes from
? The tangent at (x₀, f(x₀)) meets the x-axis at x₁. Find x₁.
Its gradient: f′(x₀) = {f(x₀)//x₀ − x₁}
x₀ − x₁ = {f(x₀)//f′(x₀)}
= x₁ = x₀ − {f(x₀)//f′(x₀)} ∎
:::

!fn 1.6 3.1 -4 12 0.5 2 x^3-2*x-5 ~16.75*x-36.25 .A,2.5,5.625 | From A slide down the dashed tangent. You land at 2.2, much closer to the root.

::: With x₀ = 2
? f(x) = x³ − 2x − 5, f′(x) = 3x² − 2
x₁ = 2 − {−1//10} = 2.1
x₂ = 2.1 − {0.061//11.23} = 2.09457
x₃ = 2.0945515
= Seven correct decimals after three steps
:::

Roughly speaking, the number of correct digits *doubles* each time. That’s why your calculator uses something like it.

And when does it go wrong? If you start near a **stationary point**. There the tangent is nearly flat, and it throws you to the other end of the world. At f′(x₀) = 0 you’d divide by 0. A sketch with the tangent is a good answer to "Explain why it fails".

## Areas: the trapezium rule

∫ y dx ≈ {h/2}[first + last + 2 × (all the others)], with h = {b − a//n}.

It’s just a row of trapeziums. The ones in the middle count twice, since each is the wall of two neighbours. With 4 *strips* you need 5 *values*.

::: An integral that has no formula
? Estimate ∫ e^(−x²) dx from 0 to 1 with 4 strips.
h = 0.25. Values: 1, 0.9394, 0.7788, 0.5698, 0.3679
0.125 × [1.3679 + 2 × 2.2880]
= 0.743 (the true value is 0.747)
:::

**Too large or too small?** Look at how the curve bends:

- convex (a bowl): the chords lie above, so **too large**
- concave (a hill): the chords lie below, so **too small**

More strips, better result. Twice as many make the error about four times smaller.

With rectangles you can trap the area between two walls: take the lower corners and you’re certainly below, the upper ones and you’re above. And if the strips become thinner and thinner, both walls meet at the same number. *That* is what ∫ really means: the limit of a sum.

## Radians!

If there’s a sin or cos in the iteration, the calculator must be on radians. x = cos x: type any number, then press cos again and again. In radians you always land at 0.739085. Try it, it’s a nice little magic trick.

## The weaver from Leicestershire

Newton explained his method in 1669, with exactly the equation above, x³ − 2x − 5 = 0. But he did it in a clumsy way, writing out a new polynomial at every step. Joseph Raphson made it simpler in 1690. And the form with f′ that you’re learning was first published in 1740 by Thomas Simpson, a weaver’s son from Market Bosworth. He’d taught himself mathematics from a book that a travelling pedlar had lent him. His name isn’t on it. As a consolation, "Simpson’s rule" for areas is named after him, and that one had been known long before he was born.

## Can you draw it without lifting the pen?

A parking fee jumps from ₹20 to ₹40 the moment the second hour begins. The temperature of the day never jumps; it passes through every value in between. The first function has a break, the second is **continuous**.

The precise test at x = c has three parts, and all must agree:

left-hand limit = right-hand limit = f(c)

| What goes wrong | Picture |
| left and right limits differ | a jump |
| the limit exists, f(c) is different or missing | a hole |
| the values run to infinity | a pole, as 1/x at 0 |

::: Find k
? f(x) = kx² for x ≤ 2 and f(x) = 3 for x > 2, continuous at 2
Left limit and value: 4k
Right limit: 3
4k = 3
= k = 3/4
:::

Polynomials, sin, cos, eˣ are continuous everywhere, and sums, products and compositions of continuous functions remain so. Quotients do, except where the bottom is 0. So you need to test only the points where the formula **changes** or a denominator vanishes.

## Smooth is more than unbroken

At 0 the graph of |x| does not break, yet it has a corner. From the right the slope is 1, from the left −1. No single tangent, no derivative.

!fn -4 4 -1 4 1 1 abs(x) 0,0 | Continuous at 0, but not differentiable there

**Differentiable implies continuous**: f(x) − f(c) = [(f(x) − f(c))/(x − c)] · (x − c), and for x → c the right side goes to f′(c) · 0 = 0. The converse is false, and |x| is the witness you should name.

## The chain rule: peel the onion

For a function inside a function, differentiate from the outside in and multiply all the layers.

::: Three layers
? y = √(sin(x²))
Root: 1/(2√(sin x²))
Sine: cos(x²)
Square: 2x
= dy/dx = x cos(x²)/√(sin(x²))
:::

Ask at each step: *and what is inside?* Stop only when the inside is x. The derivative of sin 3x is 3 cos 3x, for the last layer is 3x.

## Implicit: y is a function in disguise

In x² + xy + y² = 100 you cannot easily separate y. Do not try. Differentiate every term with respect to x, and whenever you differentiate a y, a dy/dx comes with it.

::: Term by term
? 2x + (y + x dy/dx) + 2y dy/dx = 0
Collect: (x + 2y) dy/dx = −(2x + y)
= dy/dx = −(2x + y)/(x + 2y)
:::

The xy needs the product rule; that is where most marks disappear.

The same idea *proves* the inverse trigonometric derivatives.

::: d/dx of sin⁻¹ x
? y = sin⁻¹ x, so sin y = x
cos y · dy/dx = 1
On the principal branch cos y ≥ 0, so cos y = √(1 − sin² y) = √(1 − x²)
= dy/dx = 1/√(1 − x²), for −1 < x < 1
:::

In the same way tan⁻¹ x gives 1/(1 + x²), and for cos⁻¹ x a minus sign stands in front.

## When the exponent moves: take logarithms

xⁿ has a fixed exponent, aˣ a fixed base. In x^x both move, and neither rule applies.

::: y = x^x, x > 0
? Take the logarithm to base e
log y = x log x
(1/y) dy/dx = log x + x · 1/x = log x + 1
= dy/dx = x^x (1 + log x)
:::

Never take the log of a **sum**. For y = x^x + (sin x)^x write y = u + v, find du/dx and dv/dx separately, and add.

Logs also help with long products and quotients: √[(x − 3)(x² + 4)/(3x² + 4x + 5)] becomes a sum of three small logarithms.

## Parameters

A point on the rim of a bicycle wheel moves on a cycloid: x = a(θ − sin θ), y = a(1 − cos θ).

!fn 0 2*pi 0 2.5 pi/2 1 c:t-sin(t);1-cos(t)@0:2*pi | One turn of the wheel of radius 1

::: Its slope
? dx/dθ = a(1 − cos θ), dy/dθ = a sin θ
dy/dx = sin θ/(1 − cos θ)
Half angles: 2 sin(θ/2) cos(θ/2) ÷ 2 sin²(θ/2)
= dy/dx = cot(θ/2)
:::

At the top, θ = π, the slope is cot(π/2) = 0. The picture agrees.

## Twice

The second derivative d²y/dx² is the derivative of dy/dx. In parameters be careful: it is **not** (d²y/dθ²)/(d²x/dθ²). Differentiate dy/dx with respect to θ and divide by dx/dθ again.

::: Show that y″ + y = 0
? y = 3 cos x + 4 sin x
y′ = −3 sin x + 4 cos x
y″ = −3 cos x − 4 sin x, which is −y
= y″ + y = 0
:::

## Where the marks are

Calculus is Unit III, with 35 of the 80 marks, and every chapter of it stands on this one. In 2026–27 the list reads: continuity, differentiability, chain rule, inverse trigonometric, implicit, exponential and logarithmic functions, logarithmic differentiation, parametric form, second order.

**A sorting game.** Write 20 functions on slips: sin 5x, x⁵ sin x, x^(sin x), xy = 4, x = t², y = 2t, … Do not differentiate. Only say within five seconds which tool each one needs. Speed in *choosing* wins more time in the hall than speed in writing.

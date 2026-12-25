## The film played backwards

Differentiation takes a distance and gives a speed. Integration takes the speed and gives back the distance, except for one thing: where the journey began. That unknown start is **C**. sin x, sin x + 5 and sin x − 100 all have the derivative cos x, so ∫cos x dx is the whole family sin x + C.

The best news of the chapter: every answer can be checked. Differentiate it. If the integrand comes back, you are right, and no key is needed.

## Which tool?

| The integrand looks like | Try |
| a function and its derivative | substitution |
| a fraction of polynomials | partial fractions |
| a quadratic under 1/( ) or 1/√( ) | complete the square |
| a product of unlike functions | by parts |
| powers of sin and cos | identities first |

Tidying comes before all: (x³ + 3x + 4)/√x is just three powers of x. And if the top has a degree as high as the bottom, **divide first**.

## Substitution: the chain rule reversed

::: Look for the inside and its derivative
? ∫ 2x sin(x² + 1) dx
t = x² + 1, dt = 2x dx
∫ sin t dt = −cos t
= −cos(x² + 1) + C
:::

If t has been used, dx must go completely. A mixture of x and t is a sign that something is still missing.

## Partial fractions: undo the common denominator

::: ∫ x/((x + 1)(x + 2)) dx
? x = A(x + 2) + B(x + 1)
x = −1: −1 = A
x = −2: −2 = −B, so B = 2
∫ [−1/(x + 1) + 2/(x + 2)] dx
= −log|x + 1| + 2 log|x + 2| + C
:::

A repeated factor (x + 1)² needs two fractions, A/(x + 1) + B/(x + 1)². A factor such as x² + 1, which does not split, needs (Bx + C) on top.

## Completing the square

::: ∫ dx/(x² − 6x + 13)
? x² − 6x + 13 = (x − 3)² + 4
It has the form 1/(u² + a²) with u = x − 3, a = 2
= (1/2) tan⁻¹((x − 3)/2) + C
:::

If the top is px + q, write it as A · (derivative of the bottom) + B. The first part gives a logarithm, the second one of these standard forms.

## By parts: the product rule reversed

From (uv)′ = u′v + uv′, integrate and rearrange: ∫uv′ dx = uv − ∫u′v dx. Choose as u the function that becomes *simpler* when differentiated. The order **I L A T E** (inverse, logarithm, algebraic, trigonometric, exponential) mostly shows the right one.

::: ∫ log x dx
? There is only one function, so use 1 as the other
u = log x, v′ = 1, so v = x
x log x − ∫ x · (1/x) dx
= x log x − x + C
:::

A pattern worth recognising: ∫eˣ[f(x) + f′(x)] dx = eˣf(x) + C. In ∫eˣ(sin x + cos x) dx you can write the answer eˣ sin x + C at once.

## The definite integral is an area

Cut the region under y = f(x) into thin strips, add them, and let the strips become thinner. The Fundamental Theorem says you need not add at all: ∫ₐᵇ f(x) dx = F(b) − F(a).

!fn 0 4 0 9 1 1 x^2/2+1 <(x^2/2+1)@1:3 x=1 x=3 | The shaded area is F(3) − F(1) with F(x) = x³/6 + x

::: Its value
? ∫₁³ (x²/2 + 1) dx
F(3) = 27/6 + 3 = 7.5
F(1) = 1/6 + 1 = 7/6
7.5 − 7/6 = 45/6 − 7/6
= 38/6 = 19/3
:::

C cancels, so it is not written. When you substitute in a definite integral, change the **limits** as well and never return to x.

## Properties that save a page

The most powerful one: ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx. It is the same area, walked from the other end.

::: ∫ from 0 to π/2 of sin⁴x/(sin⁴x + cos⁴x)
? Call it I. Replace x by π/2 − x: sin and cos change places
I = ∫ cos⁴x/(sin⁴x + cos⁴x) dx as well
Add: 2I = ∫ 1 dx from 0 to π/2, that is π/2
= I = π/4
:::

You have found the value without finding any antiderivative.

::: ∫ from −1 to 2 of |x³ − x| dx
? Where is x³ − x = x(x − 1)(x + 1) negative? On (0, 1)
Three pieces: from −1 to 0, from 0 to 1 with changed sign, from 1 to 2
1/4 + 1/4 + 9/4
= 11/4
:::

And for an odd function from −a to a, write 0 and one sentence: “the integrand is odd”.

## Three mistakes to retire

- ∫ (1/x) dx = log|x| + C, with the bars, for x may be negative.
- ∫ cos 5x dx = (1/5) sin 5x + C. Differentiating multiplies by 5, integrating divides.
- There is **no** product rule for integrals. ∫ x eˣ dx is not (x²/2)eˣ.

The curriculum states the Fundamental Theorem without proof; the older “limit of a sum” calculation is no longer listed. What remains is much practice.

**A plan for two weeks.** Ten integrals every evening. On the first evening write only the *name* of the tool beside each. Solve them on the second, and differentiate the answers on the third. By the end you will recognise the types as you recognise faces.

## No recipe, but a routine

For differentiating there is a rule for everything. For integrating there is not. ∫ e^(−x^2) dx cannot even be written with the functions you know. So experienced students run through a fixed list of questions:

1. Is it in the standard form, or nearly (kx + b inside)?
2. Is there f′ next to f?
3. Can algebra help: divide, split, partial fractions, trig formula?
4. Is a substitution given?
5. Is it a product of two different kinds? By parts.

## Question 2: f and f′ side by side

| Form | Result |
| ∫ f′(x) f(x)^n dx | {f(x)^(n + 1)//n + 1} + c |
| ∫ {f′(x)//f(x)} dx | ln ∣f(x)∣ + c |
| ∫ f′(x) e^(f(x)) dx | e^(f(x)) + c |

It is the chain rule read from right to left.

::: Adjust the constant
? ∫ {x//x^2 + 9} dx
The derivative of x^2 + 9 is 2x. {1/2}∫ {2x//x^2 + 9} dx
= {1/2} ln(x^2 + 9) + c
:::

Only **numbers** may be corrected like this, never an x. For ∫ {1//x^2 + 9} dx there is no x at the top, so it is something else: {1/3}tan⁻¹ {x//3} + c.

Why the bars in ln |x|? For negative x the derivative of ln(−x) is also {1//x}.

## Question 3: algebra and trigonometry

::: Square of a sine
? ∫ sin^2 3x dx
{1 − cos 6x//2}
= {x//2} − {sin 6x//12} + c
:::

::: Two steps for one fraction
? ∫ {2x + 5//x^2 + 4x + 8} dx
2x + 5 = (2x + 4) + 1
First part: ln(x^2 + 4x + 8)
Second: {1//(x + 2)^2 + 2^2}: {1/2}tan⁻¹ {x + 2//2}
= ln(x^2 + 4x + 8) + {1/2} tan⁻¹ {x + 2//2} + c
:::

This "split the numerator, complete the square" combination has been a favourite for years. If the denominator can be factorised, use partial fractions instead. If the top degree is not smaller than the bottom one, divide first.

## Question 4: substitution

In H2 the substitution is given if it is not obvious. Replace **three** things: the function, dx, and the limits.

::: With limits
? Find the integral of √(4 − x^2) from 0 to 1 with x = 2 sin θ.
dx = 2 cos θ dθ. x = 0: θ = 0. x = 1: θ = {π/6}
√(4 − 4 sin^2 θ) = 2 cos θ
∫ 4cos^2 θ dθ = ∫ (2 + 2 cos 2θ) dθ = [2θ + sin 2θ]
= {π/3} + {√3//2}
:::

Does it make sense? The curve is a circle of radius 2. The area consists of a sector with the angle 30° ({1/2} × 4 × {π/6} = {π/3}) and a triangle ({1/2} × 1 × √3). Exactly these two terms.

If you change the limits, you do not go back to x. If you do not have limits, you must.

## Question 5: by parts

Integrate the product rule (uv)′ = u′v + uv′, and move one term:

**∫ u v′ dx = uv − ∫ u′v dx**

You exchange one integral for another, hopefully an easier one. For the choice of u: **L**ogarithm, **I**nverse trig, **A**lgebraic, **T**rig, **E**xponential. What comes first in LIATE becomes u.

::: ln alone
? ∫ ln x dx
u = ln x, v′ = 1, so u′ = {1//x}, v = x
x ln x − ∫ 1 dx
= x ln x − x + c
:::

::: Twice, and back again
? I = ∫ e^x sin x dx
I = e^x sin x − ∫ e^x cos x dx
= e^x sin x − (e^x cos x + ∫ e^x sin x dx)
I = e^x sin x − e^x cos x − I
2I = e^x(sin x − cos x)
= I = {1/2}e^x(sin x − cos x) + c
:::

Stay with the same choice in the second round, or you will undo the first one and get I = I.

## Which one?

- ∫ x e^(x^2) dx: f′ beside f, one line
- ∫ x e^x dx: by parts
- ∫ x^2 e^(x^3) dx: f′ beside f
- ∫ {ln x//x} dx: {(ln x)^2//2} + c, since {1//x} is the derivative of ln x

They look alike, but they are different animals. Practise deciding, not only calculating.

## Common mistakes

1. ∫ cos 2x dx = 2 sin 2x. Divide, do not multiply.
2. dx simply replaced by du
3. Old limits kept after a substitution

## Check yourself

1. ∫ {cos x//2 + sin x} dx
2. ∫ x sin 2x dx
3. ∫ {1//√(16 − x^2)} dx
4. ∫ tan^2 x dx

*(1: ln(2 + sin x) + c. 2: −{x cos 2x//2} + {sin 2x//4} + c. 3: sin⁻¹ {x//4} + c. 4: tan x − x + c)*

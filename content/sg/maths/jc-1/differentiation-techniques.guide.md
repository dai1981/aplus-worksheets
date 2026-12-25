## Peel the onion

What is the last thing you would do if you calculated e^(sin 3x) on a calculator? First 3x, then sin, last e. Differentiate from the **outside** in: e^(sin 3x) × cos 3x × 3. Each layer gives one factor. That is the chain rule.

{dy//dx} = {dy//du} × {du//dx}

If y changes 5 times as fast as u, and u 3 times as fast as x, then y changes 15 times as fast as x. There is nothing more behind it.

## The table you must own

| f(x) | f′(x) |
| e^x | e^x |
| ln x | {1//x} |
| a^x | a^x ln a |
| sin x | cos x |
| cos x | −sin x |
| tan x | sec^2 x |
| sec x | sec x tan x |
| sin⁻¹ x | {1//√(1 − x^2)} |
| tan⁻¹ x | {1//1 + x^2} |

Some are in the formula list MF27. x must be in radians, or the formulas for sin and cos are false.

Why has a^x the factor ln a? a^x = e^(x ln a), and the inner derivative of x ln a is ln a.

## Product and quotient

::: Product rule from first principles
? Differentiate uv.
u(x + h)v(x + h) − u(x)v(x)
= [u(x + h) − u(x)]v(x + h) + u(x)[v(x + h) − v(x)]
Divide by h, let h go to 0
= u′v + uv′
:::

Quotient: {u′v − uv′//v^2}. The minus sign makes the order important. Often it is easier to avoid it: {ln x//x^3} = x^(−3) ln x.

::: Logarithms save work
? Differentiate y = ln √({1 + x//1 − x}).
First split: {1/2}ln(1 + x) − {1/2}ln(1 − x)
{1/2} × {1//1 + x} + {1/2} × {1//1 − x}
= {1//1 − x^2}
:::

Whoever starts with the chain rule here needs half a page.

## Implicit differentiation

x^2 + xy + y^2 = 12 cannot be solved for y nicely. That is not necessary. Differentiate each term with respect to x, and remember that y is a hidden function of x: the chain rule gives an extra {dy//dx}.

::: Tangents parallel to the axis
? Find the points on x^2 + xy + y^2 = 12 with a horizontal tangent.
2x + y + x{dy//dx} + 2y{dy//dx} = 0
{dy//dx} = −{2x + y//x + 2y} = 0, so y = −2x
Put in: x^2 − 2x^2 + 4x^2 = 12, x^2 = 4
= (2, −4) and (−2, 4)
:::

xy needs the product rule. This is where it goes wrong most often. For **vertical** tangents set the denominator to 0.

::: Where the derivative of ln comes from
? y = ln x. Find {dy//dx} from the derivative of e^x.
e^y = x, e^y{dy//dx} = 1
{dy//dx} = {1//e^y}
= {1//x}
:::

In the same way sin y = x gives the derivative of sin⁻¹ x. Try it: cos y = √(1 − x^2), positive on the principal range.

::: Power with x at the top and bottom
? Differentiate y = x^x, x > 0.
ln y = x ln x
{1//y}{dy//dx} = ln x + 1
= x^x(ln x + 1)
:::

## Parametric differentiation

{dy//dx} = {dy//dt} ÷ {dx//dt}

::: Tangent to a parametric curve
? x = 2t^2, y = 4t. Find the tangent at the point with parameter p, and where it cuts the x-axis.
{dy//dx} = {4//4t} = {1//t}
y − 4p = {1//p}(x − 2p^2), so py = x + 2p^2
y = 0
= at (−2p^2, 0)
:::

The result with a general p tells you something for **all** points: the tangent cuts the axis as far to the left of the vertex as the point lies to the right. That is a property of every parabola.

Second derivatives of parametric curves are not in the H2 syllabus. Neither is it {d²y//dt²} ÷ {d²x//dt²}!

## Prove a differential relation

::: Without quotients
? y = e^x sin x. Show that y″ − 2y′ + 2y = 0.
y′ = e^x sin x + e^x cos x = y + e^x cos x
y″ = y′ + e^x cos x − e^x sin x = y′ + (y′ − y) − y
= y″ = 2y′ − 2y, as required
:::

Replace pieces by y and y′ as soon as they appear. This technique is the key to the Maclaurin series.

## Common mistakes

1. {d//dx}(sin^2 x) = 2 sin x. The factor cos x is missing.
2. {d//dx}(e^(3x)) = 3xe^(3x − 1). e^x is not a power of x.
3. {dy//dx} missing after y^2

## Check yourself

1. Differentiate tan⁻¹(2x).
2. Differentiate x^2e^(−x). Where is it stationary?
3. y^3 + 3xy = 8. Find {dy//dx} at (0, 2).
4. x = cos t, y = sin 2t. Find {dy//dx} at t = {π/6}.

*(1: {2//1 + 4x^2}. 2: xe^(−x)(2 − x), at 0 and 2. 3: −{1/2}. 4: 1 ÷ (−{1/2}) = −2)*

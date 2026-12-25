## A ladder slips

A 5 m ladder leans on a wall. The bottom slides away at 0.5 m/s, quite steadily. How fast does the top come down?

x² + y² = 25. Both x and y change with time. Differentiate the whole equation with respect to *t*: 2x {dx//dt} + 2y {dy//dt} = 0. With x = 3, y = 4: 6 × 0.5 + 8 × {dy//dt} = 0 → **−0.375 m/s**. With x = 4.9, y = 0.995: −2.46 m/s. The bottom moves evenly, the top shoots down at the end. Anyone who's seen it knows that.

One rule has made this possible: the **chain rule**.

## The rules on one page

| | |
| (uv)′ | u′v + uv′ |
| ({u/v})′ | {u′v − uv′//v²} |
| f(g(x))′ | f ′(g(x)) × g′(x) |
| e^x | e^x |
| ln x | {1/x} |
| sin x, cos x | cos x, −sin x |
| tan x | sec²x |

They're in the formulae booklet, too. What isn't in it: *when* you need which.

## Look at the last operation

If you put in a number and calculate, what do you do **last**?

- (x² + 1)⁵: last the power → chain
- x² sin x: last times → product
- {e^x//x}: last divided → quotient
- x² + sin x: last plus → simply one after the other

::: y = x² e^(3x)
? Last: times. u = x², v = e^(3x)
v′ = 3e^(3x) (chain)
2x × e^(3x) + x² × 3e^(3x)
= x e^(3x)(2 + 3x)
:::

Factorise at the end. You'll be setting it to 0 in a moment: e^(3x) is never 0, so x = 0 or x = −{2/3}.

## Chain, quickly

*Derivative of the outside, inside left alone, times the derivative of the inside.*

| y | y′ |
| (4 − x³)⁶ | 6(4 − x³)⁵ × (−3x²) = −18x²(4 − x³)⁵ |
| ln(x² + 5) | {2x//x² + 5} |
| sin²x = (sin x)² | 2 sin x cos x |
| e^(cos x) | −sin x e^(cos x) |

## Parametric

x = f(t), y = g(t). The gradient is {dy//dx} = {dy/dt//dx/dt}: how fast up ÷ how fast to the right.

::: x = t², y = t³ − 3t. Where's the tangent horizontal?
? dx/dt = 2t, dy/dt = 3t² − 3 = 0 → t = ±1
dx/dt isn't 0 there ✓
= (1, −2) and (1, 2)
:::

And {d²y//dx²} isn't y″(t) ÷ x″(t)! It's {d//dt}({dy//dx}) ÷ {dx//dt}. Here {dy//dx} = {3t² − 3//2t} = 1.5t − 1.5t⁻¹, derivative 1.5 + 1.5t⁻², divided by 2t. This is one of the most frequently missed marks.

## Chains of rates

::: An oil slick
? The radius grows by 2 m per minute. How fast does the area grow when r = 50 m?
dA/dt = dA/dr × dr/dt
= 2πr × 2 = 200π
= 628 m² per minute
:::

Write the chain with symbols first, like fractions that cancel. Then ask: which one do I know, which one am I looking for, and what connects them?

::: Water in a cone
? A cone standing on its tip, r = 3, h = 6 (m). 2 m³ a minute flow in. How fast does the water rise when it's 4 m deep?
Similar triangles: r = {h/2}, V = {1/3}π × {h²/4} × h = {πh³/12}
dV/dh = {πh²/4} = 4π
dh/dt = 2 ÷ 4π
= 0.159 m per minute
:::

## The shape of a curve

- f ′ > 0 rising, f ′ < 0 falling
- f ″ > 0 *concave up* (like a cup), f ″ < 0 *concave down* (like a cap)
- Point of inflection: concavity **changes**. f ″ = 0 alone isn't enough: x⁴ at 0.

Not differentiable: at a corner (|x| at 0), a jump, a gap or with a vertical tangent. *Limit exists, but function isn't defined*: an open circle. Questions with such a graph with all its corners are in almost every 91578 exam.

## A best angle

*A rectangle inside a semicircle with a radius of 6.* With the angle θ: width 12 cos θ, height 6 sin θ. A = 72 sin θ cos θ. A′ = 72(cos²θ − sin²θ) = 0 → θ = 45°. **A = 36**. With x and y you'd have had a root in it. Choosing the right variable is half of the work. And *prove* that it's a maximum.

## Try these

1. y = x ln x
2. y = {x//x² + 1}: where are the turning points?
3. y = tan(2x)
4. A balloon: dV/dt = 100 cm³/s. dr/dt at r = 10 cm?

*Answers: ln x + 1. x = ±1. 2 sec²(2x). 100 ÷ 400π = 0.080 cm/s.*

## For families

You don't have to understand the rules. Ask for the ladder instead: "Explain to me why it gets faster at the end." If your student can do it with a drawing and *without* a formula, the formula will be right as well. Explaining to somebody who doesn't know anything about it is the best revision there is.

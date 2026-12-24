## The function that is its own slope

Draw 2^x and measure the slope at (0, 1): about 0.693. For 3^x: about 1.099. Somewhere in between there must be a base whose slope there is *exactly* 1. It's 2.71828..., called **e**.

By first principles: {b^(x + h) − b^x//h} = b^x × {b^h − 1//h}. The last fraction doesn't depend on x. It's just the slope at 0. For e it's 1. So:

**(e^x)′ = e^x**

At every point, the slope is as big as the height. The only functions that can do that are e^x and its multiples.

!fn -3 3 0 12 1 2 2.71828^x ~x+1 .,0,1 | y = e^x with its tangent at (0, 1). Slope 1. At (1, e) the slope is e, at (2, e²) it's e².

And for other bases: b^x = e^(x ln b), so with the chain rule **(b^x)′ = b^x ln b**. ln 2 = 0.693, ln 3 = 1.099. There are our two numbers again!

## With the chain rule

::: Exponent with something in it
? y = e^(3x − 1)
e^(3x − 1) stays, times the inside
= 3e^(3x − 1)
:::

::: Product
? y = x²e^(−x)
2x e^(−x) + x² × (−e^(−x))
= x e^(−x)(2 − x)
:::

e^x is never 0. So for the critical points only x and 2 − x count: 0 and 2. *Not* the power rule! x e^(x − 1) is the classic mistake. The power rule is for x at the bottom, not at the top.

## Sine and cosine

Draw the slope of sin x: at 0 it's 1, at {π/2} it's 0, at π it's −1. What's that? Cosine!

| f | sin x | cos x | −sin x | −cos x |
| f′ | cos x | −sin x | −cos x | sin x |

Go round four times and you're back where you started. The minus belongs to the derivative of *cosine*.

**The proof** uses the compound angle formula: {sin(x + h) − sin x//h} = sin x × {cos h − 1//h} + cos x × {sin h//h}. For h → 0 the first fraction goes to 0 and the second to 1. What's left is cos x. (In radians only! In degrees you'd carry {π/180} around everywhere.)

::: Chain with trig
? y = 4 sin(5x) + cos²x
4 cos(5x) × 5 = 20 cos 5x
cos²x = (cos x)²: 2 cos x × (−sin x)
= 20 cos 5x − 2 sin x cos x
:::

tan x is {sin x//cos x}. Quotient rule: {cos²x + sin²x//cos²x} = {1//cos²x} = sec²x.

## What it's good for

**Growth:** P = 400e^(0.03t). P′ = 0.03 × P. The more there are, the faster it grows. That's how bacteria, money and rumours work.

**Swinging:** a weight on a spring, s = 6 cos 2t. Speed −12 sin 2t, acceleration −24 cos 2t, which is −4s. The farther away, the stronger it's pulled back.

::: The tide
? h = 3 sin(0.5t) + 5 (m, h). How fast does the water rise at t = 1?
h′ = 1.5 cos(0.5t)
1.5 × cos 0.5 is about 1.5 × 0.8776
= about 1.32 m per hour
:::

## If x and y are knotted together

x² + y² = 25. Differentiate both sides, and remember that y depends on x: 2x + 2y y′ = 0, so y′ = −{x/y}. At (3, 4): −{3/4}, just what you found in Grade 10 with the perpendicular radius. This **implicit** differentiation, like parametric, is beyond the MCV4U minimum. It's a gift for university.

## The guitar string

Record a plucked string. The curve looks like e^(−kt) sin(ωt): a sine wave dying away. Use the product rule on it. Where are the peaks: exactly at the peaks of the sine? (No, a little *before*.) Lay a sine wave with Desmos over it and look.

## For the course

MCV4U expects: e from a numerical investigation, (b^x)′, and sin and cos from graphs. If you've drawn the slope of a sine by hand once, you won't mix up the minus sign again.

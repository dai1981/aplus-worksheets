## The lifeguard's problem

A lifeguard stands at the edge of the water. A swimmer needs help: 40 m further along the beach and 30 m out. The lifeguard runs at 6 m/s but swims at only 1.5 m/s. Where should she go in?

- Straight towards the swimmer, all by water: 50 m, so {50//1.5} is about 33 s.
- Run the whole 40 m, then swim 30 m: about 26.7 s.

Is there anything better in between? In Year 11 you couldn't answer that, because a square root turns up. With the rules on this page you can.

## The chain rule: outside, then inside

(3x + 1)^4 is a function inside another one: outside "something to the 4th", inside 3x + 1.

**{dy//dx} = {dy//du} × {du//dx}**

Say it to yourself like this: *differentiate the outside, leave the inside alone, times the derivative of the inside.*

::: Three quick ones
? Differentiate a) (5 − 2x)^3, b) √(x^2 + 9), c) (x^2 + 1)^(−2).
a) 3(5 − 2x)^2 × (−2)
b) (x^2 + 9)^(1/2) → {1//2}(x^2 + 9)^(−1/2) × 2x
c) −2(x^2 + 1)^(−3) × 2x
= a) −6(5 − 2x)^2, b) {x//√(x^2 + 9)}, c) {−4x//(x^2 + 1)^3}
:::

In a) nearly everybody forgets the −2 at some time. It's the most common lost mark in this topic.

::: The lifeguard
? She runs 40 − x metres. Then she still has x m sideways and 30 m out to swim.
T = {40 − x//6} + {√(x^2 + 900)//1.5}
T′ = −{1//6} + {x//1.5√(x^2 + 900)}
T′ = 0 gives √(x^2 + 900) = 4x
x^2 + 900 = 16x^2, so x^2 = 60
x is about 7.7 m
= Run about 32.3 m, then swim: about 26.0 s
:::

!draw 440 210 ; r 0 0 440 130 #dcebf7+B ; r 0 130 440 60 #fbe7c8+O ; o 60 130 5 #1b6b43+G ; o 380 25 5 #c0392b+R ; - 60,130 318,130 G 3 ; - 318,130 380,25 B 3 ; - 60,130 380,25 #999999 1.5 ; t 60 152 "lifeguard" 13 #333333 ; t 340 18 "swimmer" 13 #333333 ; t 190 152 "run 32.3 m" 13 #333333 ; t 318 176 "in here" 13 #333333 | The direct line is the shortest way, but not the quickest one.

Light does the same when it goes from air into water. That's why a straw in a glass looks bent.

## Why e^x is its own derivative

Take y = a^x and go back to first principles: {a^(x+h) − a^x//h} = a^x × {a^h − 1//h}. The second part doesn't have an x in it. It's just a number that depends on a. For a = 2 it goes to 0.693…, for a = 3 to 1.098… Somewhere between them there's a base for which it's exactly **1**. That base is called **e** = 2.718… So:

**{d//dx} e^x = e^x**, and with the chain rule **{d//dx} e^(kx) = ke^(kx)**

On this curve the height and the gradient are the same number everywhere.

And ln x? If y = ln x then x = e^y, so {dx//dy} = e^y = x. Turn it over: **{dy//dx} = {1//x}**.

## Sine and cosine: walk round the circle

Walk round a circle with radius 1 at a speed of 1. After time t you're at (cos t, sin t). Your speed vector is a tangent, so it's at right angles to the radius, and its length is 1. Turn (cos t, sin t) by 90° and you get (−sin t, cos t).

!draw 300 290 ; o 150 160 110 #ffffff+K ; > 150,160 234,89 G ; > 234,89 176,20 O ; - 20,160 285,160 #999999 1 ; - 150,280 150,30 #999999 1 ; t 215 160 "(cos t, sin t)" 13 G ; t 100 24 "(−sin t, cos t)" 13 O | Position in green, velocity in orange: the same vector, turned by 90°.

But velocity is the derivative of position. So you can read off both rules at once:

**(sin t)′ = cos t** and **(cos t)′ = −sin t**

It only works in **radians**, because only then is the distance walked equal to the angle.

## Two functions multiplied

(uv)′ is **not** u′v′. Test it with x × x: that would give 1, but it's 2x. The right rule:

**(uv)′ = u′v + uv′**

::: Product
? Differentiate y = x^2 e^(3x) and find where the gradient's 0.
u = x^2, v = e^(3x), u′ = 2x, v′ = 3e^(3x)
y′ = 2xe^(3x) + 3x^2 e^(3x)
y′ = xe^(3x)(2 + 3x)
e^(3x) is never 0.
= x = 0 or x = −{2//3}
:::

Always take out the factor with e. Then you only have a simple equation left.

::: Where tan comes from
? Differentiate tan x = {sin x//cos x}.
Quotient rule: {u′v − uv′//v^2}
{cos x × cos x + sin x × sin x//cos^2 x}
The top is 1.
= {1//cos^2 x}, also written sec^2 x
:::

## When y isn't on its own

x^2 + y^2 = 25 is a circle. You don't need to make y the subject. Differentiate each term, and remember that y depends on x, so y^2 gives 2y × {dy//dx} (chain rule again).

2x + 2y{dy//dx} = 0, so {dy//dx} = −{x//y}. At (3, 4) that's −{3/4}. Does it make sense? The radius has gradient {4/3}, and the tangent is at right angles to it. The product is −1. Right!

If x and y both depend on t, divide: **{dy//dx} = {dy//dt} ÷ {dx//dt}**. For x = 3t + 1, y = 3t^2 − 1: 6t ÷ 3 = 2t.

## Which rule?

| You see | You need |
| something in brackets, under a root, in an exponent | chain |
| two factors, both with x | product |
| a fraction with x below | quotient (or product with a power of −1) |
| only a sum | nothing special, one term at a time |

First look for an easier way: {x^2 + 3x//x} only needs dividing.

## For parents and carers

You don't need to know any of the rules to help. Ask your child to say aloud *which* rule and *why* before starting. And next time you're at the beach, try the lifeguard's question: draw a line in the sand and time the different routes.

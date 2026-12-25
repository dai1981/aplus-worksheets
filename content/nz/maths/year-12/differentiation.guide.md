## The speedo and the average speed camera

A driver covers a 10 km stretch in 5 minutes. Average speed: 120 km/h. "But I never looked at the speedo!" It doesn't matter: at some *moment* he must have been going at exactly 120. On average speed cameras that's enough for a fine.

The average is a **chord**. The moment is a **tangent**. Calculus is the art of getting from one to the other.

## Zoom in

Take y = x² at x = 3, and a point a bit further on.

| Step h | Gradient of the chord |
| 1 | 7 |
| 0.1 | 6.1 |
| 0.01 | 6.01 |
| 0.001 | 6.001 |

It wants to be **6**. In general: {(x + h)² − x²//h} = {2xh + h²//h} = 2x + h. Let h get smaller and smaller, and **2x** remains. For x = 3 that's 6.

If you zoom in on a smooth curve, it looks more and more like a straight line. The derivative is the gradient of that line.

## The rule, and getting ready for it

f(x) = axⁿ → f ′(x) = naxⁿ⁻¹. In New Zealand exams you write f ′(x) or {dy//dx}. Both mean the same.

But first you have to *tidy up*:

| Given | First | Then |
| (x + 3)(x − 1) | x² + 2x − 3 | 2x + 2 |
| {x³ + 4x//x} | x² + 4 | 2x |
| 5 | 5x⁰ | 0 |

You may **not** differentiate the brackets one by one and multiply. (x)(x) would give 1 × 1 = 1 instead of 2x.

## Three questions, one tool

::: 1. The equation of a tangent
? y = x³ − 4x at x = 2. Point: y = 0.
f ′(x) = 3x² − 4, at x = 2 that's 8
y − 0 = 8(x − 2)
= y = 8x − 16
:::

::: 2. Where is the gradient 5?
? f(x) = x² − 3x + 1. f ′(x) = 2x − 3 = 5
= x = 4, at the point (4, 5)
:::

::: 3. Turning points
? f(x) = x³ − 6x² + 9x + 2
f ′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0
x = 1: y = 6. x = 3: y = 2
f ″(x) = 6x − 12: at x = 1 that's −6 (max), at x = 3 it's 6 (min)
= maximum (1, 6), minimum (3, 2)
:::

!fn 0 4 0 8 1 1 x^3-6*x^2+9*x+2 A,1,6 B,3,2 | Up to A, down to B, then up again

Read the question carefully: is it giving you x, or the gradient? If you're given **x**, put it into f ′. If you're given the **gradient**, set f ′ equal to it.

## Justify it

The Level 2 exam wants you to *justify* that something is a maximum. Three ways are fine: f ″ < 0; the sign of f ′ on the left (+) and on the right (−); or a sketch with a sentence. "Because that's the answer" isn't enough.

## The best tin box

A sheet of roofing iron, 60 cm wide, is bent up on both sides to make a gutter. How high should the sides be so that as much water as possible fits in?

Area of the cross-section: A = x(60 − 2x) = 60x − 2x². A ′ = 60 − 4x = 0 → **x = 15**. So 15 high and 30 wide: 450 cm². A ″ = −4 < 0, a maximum ✓.

The recipe: *draw, name the thing that should be best, get rid of all letters but one, differentiate, = 0, justify, answer in a sentence.*

## Increasing and decreasing

f ′(x) > 0: the graph goes up. For x³ − 6x² + 9x + 2 that's (x − 1)(x − 3) > 0: x < 1 or x > 3. Between them it falls. Say it with x values, not with y values.

## Rate of change

V = 200 − 12t + 0.1t² litres in a tank. V ′(10) = −12 + 2 = **−10 L per minute**. The minus means that it's emptying. Units: litres *per* minute. Units and sign together make half a sentence of the answer.

## Try these

1. f(x) = 4x³ − 7x + 2: f ′(x) and f ′(1)?
2. The tangent to y = x² + 1 at x = −1
3. Where does y = x² − 8x + 3 have its turning point?
4. For which x is y = x³ − 12x decreasing?

*Answers: 12x² − 7, 5. y = −2x. (4, −13). −2 < x < 2.*

## For families

On your next drive a passenger can do some calculus: note the kilometres every minute, for five minutes. Work out the average for each minute and compare it with what the speedo said. Then for the whole stretch. The shorter the time, the better they agree. That's exactly the idea Newton and Leibniz had.

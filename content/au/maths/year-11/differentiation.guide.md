## How fast are you *right now*?

On some highways cameras measure your average speed. You pass the first one at 2:00 and the second one, 50 km further on, at 2:25. 50 km in 25 minutes: 120 km/h. That's an **average rate**. But your speedometer shows the speed at *this* moment. How can you calculate that? In a single moment you don't travel any distance, and it doesn't take any time. {0//0}?

Newton and Leibniz found the way out in the 1600s: take a *very short* time, then an even shorter one, and watch what the result's heading for.

## From the chord to the tangent

The gradient of a curve at a point P is the gradient of its **tangent** there. But for a gradient you need two points. So take a second one, Q, a little further along, at a distance of h. Work out the gradient of the chord PQ, and let Q move towards P.

!fn -1 4 -2 10 1 2 x^2 ~2*x-1 o,3,9 .P,1,1 | y = x² with its tangent at P(1, 1). Q moves from (3, 9) down towards P.

For y = x^2 at x = 1:

| Q at | Gradient of PQ |
| x = 3 | {9 − 1//2} = 4 |
| x = 2 | {4 − 1//1} = 3 |
| x = 1.1 | {0.21//0.1} = 2.1 |
| x = 1.01 | 2.01 |

It's heading for **2**. The same with letters, for any x:

::: First principles
? Find the derivative of f(x) = x^2.
{(x + h)^2 − x^2//h}
{2xh + h^2//h}
2x + h
Now let h go to 0.
= f′(x) = 2x
:::

The trick is that the h underneath cancels *before* you let it become zero. So you never divide by zero. **f′(x) = lim {f(x + h) − f(x)//h}** is the definition of the derivative. You need to be able to do this for x^2 and x^3 and similar ones in the exam.

## The rule

x^2 → 2x, x^3 → 3x^2, x^4 → 4x^3. In general:

**If y = x^n, then {dy//dx} = nx^(n−1)**

Why? If you expand (x + h)^n, you get x^n + nx^(n−1)h + (terms with h^2 or more). Take away x^n, divide by h, let h go to 0: only nx^(n−1) is left. (Here Pascal's triangle is of use again!)

Numbers in front stay. Sums are done one term at a time. A constant becomes 0, because it doesn't change.

::: Prepare first
? Differentiate y = {x^4 − 6x//2x}.
Divide first: y = {1/2}x^3 − 3
= {dy//dx} = {3/2}x^2
:::

Brackets, fractions and roots must be turned into powers of x *before* you differentiate. You can't do the top and the bottom separately.

## Tangents and normals

::: Tangent
? Find the tangent to y = x^3 − 4x + 1 at x = 2.
Point: 8 − 8 + 1 = 1, so (2, 1)
Gradient: 3x^2 − 4 = 12 − 4 = 8
y − 1 = 8(x − 2)
= y = 8x − 15
:::

Three ingredients: the y-value from y, the gradient from {dy//dx}, and then the line. The **normal** is perpendicular to it, so its gradient is −{1/8}.

## The derivative tells a story

| f′(x) is … | The curve … |
| positive | rises |
| negative | falls |
| zero | is flat for a moment |

Where f′(x) = 0 there's a **stationary point**. What kind? Look at the sign of f′ just before and just after.

::: Stationary points
? y = x^3 − 6x^2 + 9x + 1
{dy//dx} = 3x^2 − 12x + 9 = 3(x − 1)(x − 3)
Zero at x = 1 and x = 3
x = 0: + , x = 2: − , x = 4: +
= maximum (1, 5), minimum (3, 1)
:::

!fn -1 5 -3 8 1 1 x^3-6*x^2+9*x+1 ^A,1,5 .B,3,1 | Rises to A, falls to B, and then rises again

Careful with y = x^3: f′(0) = 0, but it rises before *and* after. That's a stationary point of inflection. So "f′ = 0" alone doesn't prove that there's a maximum.

## The best possible

::: A drink can
? A can should hold 330 cm^3. Which radius needs the least metal?
Height: h = {330//πr^2}
Surface: S = 2πr^2 + 2πr × {330//πr^2} = 2πr^2 + {660//r}
{dS//dr} = 4πr − {660//r^2} = 0
r^3 = 660 ÷ 4π = 52.5…
= r is about 3.7 cm, h about 7.5 cm
:::

So h = 2r: as high as it's wide! Real cans are taller and thinner. Why? They're easier to hold, the lid's thicker than the sides (and costs more), and they look bigger. Measure one. The mathematics only answers the question you've *asked* it.

The recipe: draw it, write down what's to be the largest or smallest, use the condition to get rid of one letter, differentiate, set it to zero, check that it's really a minimum (S gets huge both for tiny and for large r), and answer in words. If there's a limited range, look at the ends too.

## Position, velocity, acceleration

If x(t) tells you where something is, then x′(t) is its **velocity**, and the derivative of that's the **acceleration**.

::: A ball going up
? h = 1.5 + 14t − 5t^2 (metres, seconds). When's it at the top, and how high is that? How fast does it start?
v = 14 − 10t = 0, so t = 1.4
h = 1.5 + 19.6 − 9.8 = 11.3
v(0) = 14
= after 1.4 s, 11.3 m, 14 m/s
:::

Film a throw from the side, with a metre ruler in the picture. Go through it frame by frame and note down the height. The differences between neighbouring values, divided by the time between the frames, give you the velocity. That's differentiating, just with a "small h" instead of "h to zero".

## For parents and carers

You use derivatives every day without calling them that. "Petrol prices are still rising, but not as fast as last month." The price goes up (first derivative positive), but the rise is slowing down (second derivative negative). Collect sentences like that from the news, and let your child sketch the curve for each.

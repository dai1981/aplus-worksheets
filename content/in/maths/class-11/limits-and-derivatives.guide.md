## The speedometer’s secret

A stone drops from a cliff and after t seconds it has fallen 4.9t² metres. How fast is it at t = 2? Speed is distance divided by time, but at one instant no time passes, and 0/0 says nothing.

So ask a cleverer question: how fast on the average between t = 2 and a moment a little later?

| From 2 to | Distance fallen | Average speed |
| 3 s | 24.5 m | 24.5 m/s |
| 2.5 s | 11.025 m | 22.05 m/s |
| 2.1 s | 2.009 m | 20.09 m/s |
| 2.01 s | 0.19649 m | 19.649 m/s |

The numbers settle down to 19.6. That number they are heading for is a **limit**, and this limit is the **derivative** of the distance at t = 2. The whole chapter is in this table.

## A limit does not care about the point itself

lim (x→a) f(x) asks: *what does f(x) come near to when x comes near to a?* What happens **at** a is not asked. f may have another value there, or none.

!fn -1 5 0 7 1 1 x+2@-1:2 x+2@2:5 o,2,4 | y = (x² − 4)/(x − 2): a line with one hole. The limit at 2 is 4, though f(2) does not exist

You must come from both sides. If the left-hand and the right-hand limit differ, there is no limit. For f(x) = |x|/x at 0: from the right 1, from the left −1. No limit.

## What to do when you see 0/0

0/0 is not an answer and not “does not exist”. It is a sign: *work to be done*. Three tools are enough in Class 11.

| Expression | Tool |
| polynomials above and below | factorise and cancel |
| square roots | multiply by the conjugate surd |
| sin, tan, 1 − cos, eˣ − 1, log | bring it to a standard limit |

::: With a root
? lim (x→0) (√(1 + x) − 1)/x
Multiply above and below by √(1 + x) + 1
Top: (1 + x) − 1 = x, which cancels with x below
1/(√(1 + x) + 1), and now put x = 0
= 1/2
:::

::: With sines
? lim (x→0) sin 4x / sin 2x
sin 4x = 4x × (sin 4x)/4x and sin 2x = 2x × (sin 2x)/2x
Both fractions go to 1
4x ÷ 2x
= 2
:::

Standard limits to know by heart: (xⁿ − aⁿ)/(x − a) → naⁿ⁻¹ for x → a; and for x → 0: sin x/x → 1, (1 − cos x)/x → 0, (eˣ − 1)/x → 1, log(1 + x)/x → 1.

## Why sin x/x goes to 1

Draw a unit circle and a small angle x in radians. Three areas lie inside one another: the triangle with height sin x, the sector, and the triangle with height tan x.

::: The sandwich
? (1/2) sin x < (1/2)x < (1/2) tan x for 0 < x < π/2
Divide by (1/2) sin x: 1 < x/sin x < 1/cos x
Turn the fractions over: cos x < sin x/x < 1
cos x goes to 1 as x goes to 0, so sin x/x is squeezed
= sin x/x → 1
:::

It works only in radians, because the sector has the area x/2 only when x is in radians. In degrees the limit would be π/180.

## The derivative by first principles

f′(x) = lim (h→0) [f(x + h) − f(x)]/h. On the graph the fraction is the slope of a chord. As h shrinks, the chord turns into the **tangent**.

!fn -1 4 -2 9 1 1 x^2 ~3*x-2@-0.05:3.6 ~2*x-1@-0.5:4 1,1 2,4 | y = x²: the chord through (1, 1) and (2, 4) has slope 3, the tangent at (1, 1) has slope 2

::: d/dx of 1/x
? f(x + h) − f(x) = 1/(x + h) − 1/x
Common denominator: [x − (x + h)]/[x(x + h)] = −h/[x(x + h)]
Divide by h: −1/[x(x + h)]
Let h go to 0
= −1/x²
:::

::: d/dx of sin x
? sin(x + h) − sin x = 2 cos(x + h/2) sin(h/2)
Divide by h: cos(x + h/2) × sin(h/2)/(h/2)
The second factor goes to 1
= cos x
:::

A question that says “from first principles” gives no marks for the rule. Write lim in every line until h has really been put to 0; forgetting it is a small but regular loss.

## The rules, and a warning

| Function | Derivative |
| u + v | u′ + v′ |
| uv | u′v + uv′ |
| u/v | (u′v − uv′)/v² |

Test the product rule on x² · x³ = x⁵. Rule: 2x · x³ + x² · 3x² = 5x⁴. Right. Multiplying the derivatives would give 6x³, which is not even the correct power.

::: A quotient
? f(x) = x/(1 + tan x)
u = x, v = 1 + tan x, u′ = 1, v′ = sec² x
= f′(x) = (1 + tan x − x sec² x)/(1 + tan x)²
:::

Often a little tidying saves the rule altogether: (x³ + 2x)/x is x² + 2, with derivative 2x.

## Where the idea was at home

The Kerala school of Madhava, in the fourteenth century, already added endless series for sine, cosine and π. Two centuries before that, Bhaskara II used the small change of a sine for a planet’s motion at an instant. In Europe Newton and Leibniz made a complete method of it in the seventeenth century.

For the summative paper 2026–27 you need limits of polynomial, rational, trigonometric, exponential and logarithmic functions, the derivative by definition, and these rules. The chain rule is formative now and unavoidable in Class 12, where calculus carries 35 of the 80 marks.

**Measure a derivative.** On the metro or in a bus, note the kilometre reading of a phone map every 10 seconds between two stops. The differences, divided by 10 seconds, are average speeds. Compare them with the speed shown on the screen. Where does it change fastest?

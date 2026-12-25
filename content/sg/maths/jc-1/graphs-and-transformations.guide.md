## GC and brain

A graphing calculator is allowed in both papers, and it draws faster than you do. What it does not do: find exact asymptotes, tell you why, or think about a curve with letters in it, like y = x + {a//x}. The questions are made so that you need exactly this.

A complete sketch at A-Level shows **S-A-I**: stationary points, asymptotes (with equations), intercepts. And the behaviour of the curve near each asymptote.

## Rational functions

::: Divide first
? Sketch y = {x^2 − x − 5//x − 3}.
Division: y = x + 2 + {1//x − 3}
Asymptotes: x = 3 and y = x + 2
{dy//dx} = 1 − {1//(x − 3)^2} = 0: x = 4 or x = 2
= Stationary points (4, 7) and (2, 3); y-intercept {5/3}
:::

Why is y = x + 2 an asymptote? For large x the last term dies, and the curve nestles against the line. The numerator x^2 − x − 5 has the zeros 2.79 and −1.79, there the curve cuts the x-axis.

Which values can y not take? Between the maximum 3 and the minimum 7 there is a gap: no point has 3 < y < 7. You can show it without calculus: write the equation as a quadratic in x and demand discriminant ≥ 0. It leads to (y − 3)(y − 7) ≥ 0.

## The conics

| Equation | Curve | Give |
| {x^2//a^2} + {y^2//b^2} = 1 | ellipse | centre, half axes |
| (x − h)^2 + (y − k)^2 = r^2 | circle | centre, radius |
| {x^2//a^2} − {y^2//b^2} = 1 | hyperbola | vertices, asymptotes y = ±{b//a}x |
| y^2 = 4ax | parabola | vertex, axis |

For most of them you have to complete the square first. On the GC you must enter two halves (+√ and −√), and the calculator leaves holes at the ends. Do not copy these holes!

## Transformations in one table

| New | What happens to (x, y) |
| y = f(x) + a | (x, y + a) |
| y = f(x + a) | (x − a, y) |
| y = af(x) | (x, ay) |
| y = f(ax) | ({x//a}, y) |

Outside the bracket everything goes as you expect. Inside, the opposite. Why? For y = f(x + 3), to get the old value f(5) you now need only x = 2. So the point arrives 3 earlier.

::: The order counts
? How do you get from y = f(x) to y = f(2x − 6)?
Way 1: x → x − 6 (6 to the right), then x → 2x (scale parallel to the x-axis, factor {1/2})
Way 2: x → 2x first, then x → x − 3, because 2(x − 3) = 2x − 6
= Both are right. "Scale by {1/2}, then 6 to the right" is wrong.
:::

At each step replace only the letter **x**, and nothing else. Then the order takes care of itself.

::: Backwards
? A curve was translated by 2 units in the positive x-direction, then scaled parallel to the y-axis by factor 3. The result is y = 3x^2 − 12x + 15. Find the original.
Undo in reverse: divide by 3: y = x^2 − 4x + 5
2 to the left: (x + 2)^2 − 4(x + 2) + 5
= y = x^2 + 1
:::

Write "translation by 2 units in the direction of the positive x-axis" and "scaling parallel to the y-axis by a factor of 3". "Shift", "stretch" and "move" are not the words the examiners want.

## y = 1/f(x) from the graph of f

- zeros of f become vertical asymptotes, and vertical asymptotes become zeros
- a maximum (a, b) becomes a minimum (a, {1//b}), if b is not 0
- where f = 1 or f = −1, the point stays
- f grows, then {1//f} falls. The sign never changes.

## Parametric curves

x = t^2, y = 2t. The parameter t is like a time that tells the point where to be. For t = −2: (4, −4), for t = 0: (0, 0), for t = 2: (4, 4). Eliminating t gives y^2 = 4x. Mind the range of t: with t ≥ 0 only the upper half is drawn, and the GC has its own window for t.

## Common mistakes

1. Asymptote drawn but not labelled with its equation
2. Oblique asymptote read off the GC as "about y = x"
3. f(|x|) and |f(x)| mixed up

## Check yourself

1. Find the asymptotes of y = {2x + 1//x − 4}.
2. (6, −2) is a minimum of y = f(x). Which point is it on y = {1//f(x)}, on y = f(3x) + 5?
3. Describe the steps from y = e^x to y = e^(2x + 1).
4. Which curve is x = 3 cos t, y = 2 sin t?

*(1: x = 4, y = 2. 2: maximum (6, −{1/2}); (2, 3). 3: translate 1 unit in the negative x-direction, then scale parallel to the x-axis by {1/2}. 4: an ellipse with half axes 3 and 2)*

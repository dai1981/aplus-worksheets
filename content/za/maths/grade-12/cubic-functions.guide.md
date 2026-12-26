## The highest mountain in Paper 1

Sketching a cubic graph is worth 10 to 14 marks, and it can be prepared like a recipe.

1. y-intercept: x = 0.
2. x-intercepts: factor theorem.
3. Stationary points: f′(x) = 0, and then the y-values from **f**.
4. Shape: a > 0 comes from below left and leaves above right.

::: f(x) = x³ − 6x² + 9x
? Common factor first.
x(x − 3)² = 0: x = 0 or x = 3 (double, so it touches)
f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3)
f(1) = 4, f(3) = 0
= maximum (1; 4), minimum (3; 0)
:::

!fn -1 5 -4 6 1 1 x^3-6*x^2+9*x A,1,4 B,3,0 C,2,2 | A maximum, B minimum, C point of inflection, exactly in the middle.

## Reading f′

| f′(x) | f |
| > 0 | increasing |
| < 0 | decreasing |
| = 0 | stationary |

Therefore "for which x is f decreasing" is a *quadratic inequality*: 3(x − 1)(x − 3) < 0 → 1 < x < 3.

## Concavity and inflection

f″(x) = 6x − 12. f″ = 0 at x = 2: point of inflection. f″ > 0: concave **up** (holds water), f″ < 0: concave **down**. f″ also decides about maximum (−) and minimum (+).

The inflection of a cubic lies halfway between the two stationary points. A quick test.

## The graph of f′ is given

A favourite: they draw a *parabola* and call it f′. Its x-intercepts are the stationary points of f. Where it lies below the axis, f falls. Its turning point belongs to the inflection of f. Do not read it as if it were f.

## How often does y = k cut the graph?

"For which k has f(x) = k three different real roots?" Push a level ruler over the picture: between the minimum and the maximum, 0 < k < 4.

## Finding the equation

x-intercepts −1, 2, 5: y = a(x + 1)(x − 2)(x − 5), then a from another point. If it touches at 3: (x − 3)².

## A hiking profile

Take the height profile of a trail in the Drakensberg or on Table Mountain from a hiking app, or draw one from a contour map. Mark: where does the path climb (f′ > 0)? Where is it steepest (inflection)? Summit, saddle, valley? Choose a section with one top and one valley and fit a cubic function through them: put the top at x = 0, then f(x) = ax³ + bx² + d with f′ = 0 at the valley. Draw it over the real profile. How far apart are the two at the worst place? Write a description of the route for a blind hiker which uses only the words increasing, decreasing, concave up and concave down.

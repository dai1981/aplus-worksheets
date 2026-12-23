## One question, many answers

When does a Ferris wheel seat pass the height of 10 m? On the way up, and again on the way down. And one turn later, once more, and so on forever. That is the difference from ordinary equations: here there are almost always **several** solutions, and your calculator tells you only one.

!fn 0 4*pi -1.5 1.5 pi 0.5 sin(x) ~0.5 pi/6,0.5 5*pi/6,0.5 13*pi/6,0.5 17*pi/6,0.5 | sin x = 0.5 has two solutions on every turn.

## The circle finds the second one

::: Basic equation
? Solve 2 cos x + √3 = 0 for 0° ≤ x < 360°.
Isolate: cos x = −{√3//2}.
Reference angle: 30° (from the positive value).
Cosine is right-left, negative means left: Quadrants II and III.
180° − 30° and 180° + 30°.
= 150° and 210°
:::

Three steps, always in this order: isolate, reference angle, quadrants.

| You know | Partner of x |
| sin x | 180° − x |
| cos x | 360° − x |
| tan x | x + 180° |

The reason is symmetry. Two points at the same **height** are mirrored left and right. Two points equally far to the **right** are mirrored up and down. And the same slope appears again on the opposite side.

## With a calculator

::: Two decimals
? Solve sin x = −0.35 for 0° ≤ x < 360°.
The calculator says −20.49°. This is not in the range.
Add 360°: 339.51°.
The partner: 180° − (−20.49°) = 200.49°.
= 200.5° and 339.5°
:::

Both lie below the axis, as they should for a negative sine. A quick look at the quadrants is the best check.

## Do not throw away solutions

::: Factor, do not divide
? Solve sin x cos x = {1/2} sin x for 0° ≤ x < 360°.
sin x cos x − {1/2} sin x = 0.
sin x (cos x − {1/2}) = 0.
sin x = 0: 0° and 180°. cos x = {1/2}: 60° and 300°.
= 0°, 60°, 180°, 300°
:::

If you divide by sin x at the beginning, you get only 60° and 300°. The other two are lost, because for them you would have divided by zero. The equation will not warn you.

## A quadratic in a costume

::: Give it a simple name
? Solve 2 sin^2 x + 5 sin x − 3 = 0 for 0 ≤ x < 2π.
With s = sin x: 2s^2 + 5s − 3 = (2s − 1)(s + 3).
s = {1/2}, or s = −3.
sin x = −3 is impossible.
= {π/6} and {5π/6}
:::

"Impossible" is a normal result for one of the factors. Write it down, so that your teacher sees that you have not forgotten it.

If both sine and cosine appear, make one of them disappear first.

::: One kind only
? Solve 2 sin^2 x + 3 cos x = 3 for 0° ≤ x < 360°.
sin^2 x = 1 − cos^2 x: 2 − 2 cos^2 x + 3 cos x = 3.
2 cos^2 x − 3 cos x + 1 = 0.
(2 cos x − 1)(cos x − 1) = 0.
= 0°, 60°, and 300°
:::

Replace the function that is **squared**, never the single one.

## Faster waves: 2x and 3x

sin 2x runs through its values twice as fast. So on one turn, there are twice as many solutions. The safe way: solve for the whole 2x first, in a range that is twice as large, and divide at the very end.

::: Divide last
? Solve sin 2x = {√3//2} for 0° ≤ x < 360°.
2x goes from 0° to 720°.
2x = 60°, 120°, 420°, 480°.
= x = 30°, 60°, 210°, 240°
:::

Whoever divides too early, finds 30° and 60° and stops there.

## All solutions at once

Without a limit, there are infinitely many. You describe them with a whole number k.

- sin x = {1/2}: x = {π/6} + 2πk or x = {5π/6} + 2πk
- tan x = 1: x = {π/4} + πk

For the tangent, half a turn is enough, because it repeats after π. That is why it needs only one line.

## When may the ship enter?

::: A real one
? The water in a harbor is D(t) = 6 + 2.5 cos({π/6}t) meters deep, t hours after high tide. A ship needs 7 m. How long after high tide must it leave at the latest?
2.5 cos({π/6}t) = 1, so cos({π/6}t) = 0.4.
Calculator in **radians**: {π/6}t = 1.159.
t = 1.159 × {6/π} = 2.21.
= about 2 hours and 13 minutes
:::

When is the next chance? The partner is 2π − 1.159 = 5.124, and that gives t = 9.79. So between 2.2 and 9.8 hours after high tide the ship cannot move. Here you see why the second solution matters. The first one tells you when the door closes, and the second one when it opens again.

If π stands in the equation, the calculator must be set to radians. With degrees you would get 66.4, and a captain who waits 127 hours.

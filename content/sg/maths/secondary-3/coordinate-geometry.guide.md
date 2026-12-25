## Geometry without a drawing

Around 1637 René Descartes had an idea that changed mathematics: describe points by numbers, and you can **calculate** whether a figure is a square. No ruler, no protractor. Your phone does nothing else when it finds your way.

## Three tools

For A(x₁, y₁) and B(x₂, y₂):

| Tool | Formula |
| gradient | {y₂ − y₁//x₂ − x₁} |
| length | √((x₂ − x₁)^2 + (y₂ − y₁)^2) |
| line | y = mx + c |

The length formula is only Pythagoras. The squares make negative differences harmless, so the order of the points does not matter. In the gradient you must keep the **same** order at the top and at the bottom.

::: Line through two points
? A(−3, 8), B(5, 2)
m = {2 − 8//5 + 3} = −{3/4}
Put in B: 2 = −{3/4} × 5 + c, c = 5.75
= y = −{3/4}x + 5.75
:::

Test with A: 2.25 + 5.75 = 8. Correct.

## Lines without a gradient

A vertical line has the equation x = 4. All points on it have the x-coordinate 4. It cannot be written as y = mx + c, because run = 0. A horizontal line is y = 7, gradient 0. Many people mix these two up. Think: "x = 4 says what x is."

## Parallel, collinear

Parallel lines have the same gradient. And if the gradients of AB and BC are equal, the three points lie on **one** line, because B belongs to both.

::: On one line?
? P(−2, −1), Q(1, 5), R(4, 11)
PQ: {6/3} = 2. QR: {6/3} = 2
= Yes, they are collinear.
:::

::: Parallel through a point
? Find the line through (6, −1) parallel to 2x + 3y = 12.
y = −{2/3}x + 4, so m = −{2/3}
−1 = −{2/3} × 6 + c, c = 3
= y = −{2/3}x + 3
:::

## Prove what a figure is

::: Which quadrilateral?
? A(1, 1), B(5, 3), C(7, 7), D(3, 5)
AB: {2/4} = {1/2}, DC: {2/4} = {1/2}: parallel
BC: {4/2} = 2, AD: {4/2} = 2: parallel
AB = √20, BC = √20: neighbouring sides are equal
= a rhombus
:::

Is it a square? AC = √72 and BD = √8. The diagonals are not equal, so no.

::: Right angle by Pythagoras
? A(0, 2), B(3, 1), C(5, 7). Is there a right angle at B?
AB^2 = 9 + 1 = 10, BC^2 = 4 + 36 = 40
AC^2 = 25 + 25 = 50
= Yes, 10 + 40 = 50
:::

## Areas

::: With a box
? Find the area of the triangle A(1, 1), B(7, 3), C(3, 6).
Box from (1, 1) to (7, 6): 6 × 5 = 30
Minus three right-angled triangles:
{1/2} × 6 × 2 = 6, {1/2} × 4 × 3 = 6, {1/2} × 2 × 5 = 5
= 13 units²
:::

If one side is horizontal or vertical, use it as the base and the job is done in one line.

## Find a missing point

::: Fourth corner
? ABCD is a parallelogram with A(−1, 2), B(4, 3), C(6, 8). Find D.
From B to A: 5 left, 1 down. The same from C to D.
= D(1, 7)
:::

::: A point on an axis
? P lies on the x-axis at equal distances from A(1, 3) and B(5, 5). Find P.
P(p, 0): (p − 1)^2 + 9 = (p − 5)^2 + 25
p^2 − 2p + 10 = p^2 − 10p + 50
8p = 40
= P(5, 0)
:::

::: Length given
? The distance between (2, k) and (8, 1) is 10. Find k.
36 + (1 − k)^2 = 100
1 − k = 8 or 1 − k = −8
= k = −7 or k = 9
:::

Two answers! A circle around (8, 1) meets the line x = 2 twice.

## Common mistakes

1. {x₂ − x₁//y₂ − y₁}
2. 5 − (−3) calculated as 2
3. √(6^2 + 8^2) = 6 + 8 <!--wrong-->
4. Reading m from 2x + 3y = 12 as 2

## Check yourself

1. Find the equation of the line through (−4, 3) and (2, −6).
2. Where does this line cut the axes?
3. The line y = 2x + k passes through (3, 1). Find the area of the triangle it makes with the axes.
4. Is the triangle (0, 0), (6, 2), (2, 6) isosceles?

*(1: y = −1.5x − 3. 2: (−2, 0) and (0, −3). 3: k = −5, area 6.25. 4: yes, two sides are √40)*

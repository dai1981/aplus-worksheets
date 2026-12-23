## Shapes without a ruler

In 1637 René Descartes had a great idea: give every point two numbers, and geometry turns into algebra. You can *prove* that a shape is a square without ever measuring it.

You need just three tools.

| For (x₁, y₁) and (x₂, y₂) | |
| midpoint | the mean of the xs, the mean of the ys |
| gradient | change in y ÷ change in x |
| distance | √(change in x² + change in y²) |

The third one is Pythagoras, with a different hat on.

::: All three
? A (−3, 1) and B (5, 7).
Midpoint: ({−3 + 5//2}, {1 + 7//2}) = (1, 4)
Changes: 8 and 6. Gradient: {6/8} = {3/4}
Distance: √(64 + 36) = 10
= (1, 4), {3/4} and 10
:::

::: Midpoint backwards
? The midpoint of PQ is (2, −1), and P is (−4, 5). Where is Q?
From P to the middle: 6 right, 6 down. Do the same again.
= (8, −7)
:::

## Perpendicular lines

Take a line with gradient 2: 1 along, 2 up. Turn it by 90°. Now it goes 2 along and 1 *down*. Gradient −{1/2}.

!fn -5 5 -4 6 1 1 2*x+1 -0.5*x+1 | y = 2x + 1 and y = −0.5x + 1 meet at a right angle.

So: **turn the fraction over and change the sign**. Multiplied together, the two gradients make −1.

| Gradient | Perpendicular |
| 3 | −{1/3} |
| −{2/5} | {5/2} |
| {3/4} | −{4/3} |
| 0 (horizontal) | none (vertical) |

::: Which two are perpendicular?
? A: y = 4x − 3. B: 4y = x + 8. C: x + 4y = 12.
Gradients: 4, {1/4}, −{1/4}
4 × (−{1/4}) = −1
= A and C
:::

::: The perpendicular bisector
? Find it for A (−3, 1) and B (5, 7).
Middle: (1, 4). Gradient of AB: {3/4}. Perpendicular: −{4/3}
4 = −{4/3} × 1 + c, so c = {16/3}
= y = −{4/3}x + {16/3}, or 4x + 3y = 16
:::

Every point on that line is equally far from A and from B. Test (4, 0): 49 + 1 = 50 and 1 + 49 = 50 ✓.

## What shape is it?

| To prove | Show |
| parallelogram | both pairs of sides have equal gradients |
| rectangle | also one right angle |
| rhombus | four equal lengths |
| right-angled triangle | two gradients with the product −1 |
| three points on one line | two equal gradients with one point in common |

::: Is it a rectangle?
? P (0, 0), Q (4, 2), R (3, 4), S (−1, 2).
PQ: {2/4} = {1/2}. SR: {2/4} = {1/2}. Parallel.
QR: {2//−1} = −2. PS: {2//−1} = −2. Parallel.
{1/2} × (−2) = −1. A right angle.
= Yes
:::

## Where do they meet?

At a crossing point both equations are true. So solve them together.

::: Shortest distance
? How far is the point (0, 5) from the line y = 2x?
The shortest way is perpendicular: gradient −{1/2}. So y = −{1/2}x + 5.
2x = −{1/2}x + 5 gives x = 2 and y = 4.
From (0, 5) to (2, 4): √(4 + 1)
= √5, about 2.24
:::

## Areas

::: Put it in a box
? What’s the area of the triangle (1, 1), (6, 3), (3, 7)?
A box from (1, 1) to (6, 7): 5 × 6 = 30
Cut off three right-angled triangles: 5, 6 and 6
30 − 17
= 13 square units
:::

Check the three: {1/2} × 5 × 2 = 5, {1/2} × 3 × 4 = 6, {1/2} × 2 × 6 = 6 ✓. It’s much faster than looking for a base and a height that both slope.

## Dividing in a ratio

::: Not the middle
? A (2, 1), B (12, 6). P divides AB in the ratio 2 : 3. Where is P?
2 of 5 parts. Changes: 10 and 5. {2/5} of them: 4 and 2.
= (6, 3)
:::

## Sketch it!

Even if they give you a grid, make a quick sketch. Then you see at once if a gradient of −3 is possible, or if (8, −7) really lies on the other side. Four out of five mistakes here are signs, and your eyes find them more quickly than your algebra.

## Little race

In 1637 it was a philosopher’s idea. Today every letter on this screen is drawn with it. The edge of an "a" consists of points with coordinates and curves between them. When you make the text larger, a computer multiplies all the coordinates by the same number, many thousands of times a second. An enlargement with centre (0, 0)!
